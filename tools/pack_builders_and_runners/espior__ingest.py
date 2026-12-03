#!/usr/bin/env python3
"""Espior step 1: ingest a book file into a work folder.

  python3 ingest.py BOOK.pdf|BOOK.epub  --out work/NAME
  python3 ingest.py --everand ../everand --out work/everand   (stand-in from Everand OCR)

Output (all plain text / JSON, human-readable):
  pages/p0001.txt      body text of each page (EPUB: each spine section = one "page")
  images/              extracted images (PDF: pdfimages; EPUB: the files inside)
  figures.json         one entry per picture: page, file, ocr text, is_cover, include
  figures_review.txt   same, readable; plus 'vector candidates' (charts drawn as lines, not images)
  sommaire.txt         the table of contents page(s)
  chapters.json        number, title, page, epigraph, first sentence, first paragraph
"""
import os, re, sys, json, glob, shutil, hashlib, argparse, subprocess, zipfile, html
from common import save_json, nfc

TESS = shutil.which("tesseract") or "/home/box/tess/bin/tesseract"
TESSDATA = os.environ.get("TESSDATA_PREFIX") or "/home/box/tess/share/tessdata"

def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw).stdout

def ocr(path):
    env = dict(os.environ, TESSDATA_PREFIX=TESSDATA, OMP_THREAD_LIMIT="1")
    out = []
    for psm in ("6", "11"):        # 6 = block of text, 11 = sparse text (charts/diagrams)
        try:
            r = subprocess.run(["nice", "-n", "15", TESS, path, "-", "-l", "fra+eng", "--psm", psm],
                               capture_output=True, text=True, env=env, timeout=180)
            out.append(r.stdout.strip())
        except Exception as e:
            out.append(f"[ocr failed: {e}]")
    return "\n---psm11---\n".join(out)

# ---------------------------------------------------------------- PDF
def ingest_pdf(pdf, out):
    info = sh(["pdfinfo", pdf])
    n = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    txt = sh(["pdftotext", "-enc", "UTF-8", pdf, "-"])
    pages = txt.split("\f")
    for i in range(n):
        open(f"{out}/pages/p{i+1:04d}.txt", "w").write(pages[i] if i < len(pages) else "")
    # raster images, with page numbers
    sh(["nice", "-n", "15", "pdfimages", "-png", "-p", pdf, f"{out}/images/img"])
    # skip masks (smask/stencil): only real 'image' entries count
    kinds = {}
    for l in sh(["pdfimages", "-list", pdf]).splitlines()[2:]:
        c = l.split()
        if len(c) > 3: kinds[int(c[1])] = c[2]
    figs, seen = [], {}
    for f in sorted(glob.glob(f"{out}/images/img-*.png")):
        if kinds.get(int(re.match(r".*img-\d+-(\d+)\.png", f).group(1)), "image") != "image":
            continue
        m = re.match(r".*img-(\d+)-(\d+)\.png", f)
        page = int(m.group(1))
        hdr = open(f, "rb").read(24)                       # PNG IHDR: width/height
        w, h = int.from_bytes(hdr[16:20], "big"), int.from_bytes(hdr[20:24], "big")
        if w < 80 or h < 80:
            continue                                     # glyphs, bullets, masks
        digest = hashlib.sha1(open(f, "rb").read()).hexdigest()
        if digest in seen:                               # same picture repeated (logo etc.)
            seen[digest]["repeats"].append(page); continue
        fig = {"page": page, "file": os.path.relpath(f, out), "w": w, "h": h, "source": "raster",
               "ocr": ocr(f), "repeats": [], "is_cover": False, "include": True}
        seen[digest] = fig; figs.append(fig)
    p1 = [g for g in figs if g["page"] == 1]
    if p1: max(p1, key=lambda g: g["w"] * g["h"])["is_cover"] = True      # largest picture on page 1
    # vector charts: pages whose text layer has many very short lines (axis labels, legends)
    vec = []
    for i in range(n):
        lines = [l.strip() for l in (pages[i] if i < len(pages) else "").splitlines() if l.strip()]
        short = [l for l in lines if len(l) <= 25]
        if len(lines) >= 6 and len(short) / len(lines) > 0.6:
            vec.append({"page": i + 1, "source": "vector-candidate", "ocr": "\n".join(short),
                        "is_cover": False, "include": False})
    if not any(f["is_cover"] for f in figs):
        print("WARNING: no cover image found on page 1 (cover words 13-14 will use cover_text.txt)")
    return n, figs, vec

# ---------------------------------------------------------------- EPUB
def strip_html(s):
    s = re.sub(r"(?is)<(script|style).*?</\1>", "", s)
    s = re.sub(r"(?i)<br\s*/?>|</p>|</h\d>|</div>|</li>|</tr>", "\n", s)
    s = re.sub(r"(?i)<img[^>]*src=\"([^\"]+)\"[^>]*>", r"\n[[IMG \1]]\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s)

def ingest_epub(epub, out):
    z = zipfile.ZipFile(epub)
    if any("encryption.xml" in n for n in z.namelist()):
        print("NOTE: META-INF/encryption.xml present - if text is garbled the file is DRM-protected; "
              "export a PDF from your reading app instead (no DRM stripping).")
    cont = z.read("META-INF/container.xml").decode()
    opf = re.search(r'full-path="([^"]+)"', cont).group(1)
    base = os.path.dirname(opf)
    o = z.read(opf).decode("utf-8", "replace")
    man = {m.group(1): m.group(2) for m in re.finditer(r'<item[^>]*id="([^"]+)"[^>]*href="([^"]+)"', o)}
    man.update({m.group(2): m.group(1) for m in re.finditer(r'<item[^>]*href="([^"]+)"[^>]*id="([^"]+)"', o)})
    spine = re.findall(r'<itemref[^>]*idref="([^"]+)"', o)
    cover_id = (re.search(r'<meta[^>]*name="cover"[^>]*content="([^"]+)"', o) or [None, None])[1]
    figs, n, seen = [], 0, set()
    if cover_id and cover_id in man:
        p = os.path.normpath(os.path.join(base, man[cover_id]))
        dst = f"{out}/images/cover{os.path.splitext(p)[1]}"
        open(dst, "wb").write(z.read(p)); seen.add(p)
        figs.append({"page": 0, "file": os.path.relpath(dst, out), "source": "epub", "ocr": ocr(dst),
                     "is_cover": True, "include": True, "repeats": []})
    for idref in spine:
        href = man.get(idref)
        if not href: continue
        n += 1
        p = os.path.normpath(os.path.join(base, href))
        text = strip_html(z.read(p).decode("utf-8", "replace"))
        for src in re.findall(r"\[\[IMG ([^\]]+)\]\]", text):
            ip = os.path.normpath(os.path.join(os.path.dirname(p), src))
            if ip in seen or ip not in z.namelist(): continue
            seen.add(ip)
            dst = f"{out}/images/s{n:04d}-{os.path.basename(ip)}"
            open(dst, "wb").write(z.read(ip))
            if dst.lower().endswith(".svg"):
                o2 = re.sub(r"<[^>]+>", " ", open(dst, errors="replace").read())
            else:
                o2 = ocr(dst)
            figs.append({"page": n, "file": os.path.relpath(dst, out), "source": "epub", "ocr": o2,
                         "is_cover": not any(f["is_cover"] for f in figs) and n <= 2,
                         "include": True, "repeats": []})
        open(f"{out}/pages/p{n:04d}.txt", "w").write(re.sub(r"\[\[IMG [^\]]+\]\]", "", text))
    return n, figs, []

# ---------------------------------------------------------------- Everand stand-in
def ingest_everand(d, out):
    """Stand-in: Everand OCR pages + the hand-checked figure list. Text inside figures is cut out
    of the body text, so 'body' and 'picture' are kept apart like in a real file."""
    n = 0
    for f in sorted(glob.glob(f"{d}/text/p*.txt")):
        pg = int(re.search(r"p(\d+)\.txt", f).group(1)); n = max(n, pg)
        t = open(f, encoding="utf-8").read()
        t = re.split(r"\n===== FIGURE", t)[0]
        t = re.sub(r"(?m)^(# Everand.*|----- (LEFT|RIGHT) COLUMN -----)$", "", t)
        open(f"{out}/pages/p{pg:04d}.txt", "w").write(t)
    figs = []
    for f in json.load(open(f"{d}/figures/figures.json", encoding="utf-8")):
        inside = f.get("inside", "")
        inside = re.sub(r"\((no text|graphic|star logo)[^)]*\)", " ", inside)
        inside = re.sub(r"graphic:.*", " ", inside)
        figs.append({"page": int(f["page"]), "file": None, "source": "everand-figures.json",
                     "kind": f.get("kind", ""), "ocr": inside, "caption": f.get("caption", ""),
                     "is_cover": "cover" in f.get("kind", ""), "include": True, "repeats": []})
    return n, figs, []

# ---------------------------------------------------------------- sommaire + chapters
CH = re.compile(r"^\s*(\d{1,2})\s*[.)]\s+([A-ZÀ-ÖØ-Þ][^\n]{1,40}?)\s*$")

def find_structure(out, n):
    pages = {}
    for i in range(0, n + 1):
        p = f"{out}/pages/p{i:04d}.txt"
        if os.path.exists(p): pages[i] = nfc(open(p, encoding="utf-8").read())
    # sommaire = page(s) with >= 8 numbered short headings
    som_pages = [i for i, t in pages.items()
                 if sum(1 for l in t.splitlines() if CH.match(l)) >= 8 or re.search(r"(?im)^\s*sommaire\s*$", t)]
    som_pages = som_pages[:3]
    sommaire = "\n\n".join(f"### page {i}\n{pages[i]}" for i in som_pages)
    titles = {}
    for i in som_pages:
        for l in pages[i].splitlines():
            m = CH.match(l)
            if m: titles.setdefault(int(m.group(1)), m.group(2).strip())
    chapters = []
    after = max(som_pages) if som_pages else 0
    for num in sorted(titles):
        title = titles[num]
        pat = re.compile(rf"(?m)^\s*{num}\s*[.)]\s+{re.escape(title)}\s*$")
        hit = next((i for i in sorted(pages) if i > after and pat.search(pages[i])), None)
        if hit is None:
            chapters.append({"num": num, "title": title, "page": None}); continue
        body = pages[hit][pat.search(pages[hit]).end():]
        nxt = hit + 1
        while len(body) < 1500 and nxt in pages:
            body += "\n" + pages[nxt]; nxt += 1
        body = body.strip()
        epigraph = ""
        m = re.match(r"(?s)^([«\"“].{5,600}?[»\"”][^\n]*\n(?:[^\n]{0,80}\n)?)", body)
        if m:
            epigraph, body = m.group(1).strip(), body[m.end():].strip()
        flat = re.sub(r"-\n(\S)", r"\1", body)
        flat_one = re.sub(r"\s*\n\s*", " ", flat)
        sent = re.match(r"(?s)^(.+?[.?!…])(\s|$)", flat_one)
        two = re.match(r"(?s)^(.+?[.?!…]\s+.+?[.?!…])(\s|$)", flat_one)
        para = flat.split("\n\n")[0] if "\n\n" in flat[:3000] else flat[:800]
        if len(para) < 300: para = flat[:800]      # OCR blank lines can cut a paragraph short
        chapters.append({"num": num, "title": title, "page": hit, "epigraph": re.sub(r"\s+", " ", epigraph),
                         "first_sentence": sent.group(1) if sent else flat_one[:300],
                         "first_two_sentences": two.group(1) if two else flat_one[:500],
                         "first_paragraph": re.sub(r"\s+", " ", para)[:1500]})
    return sommaire, chapters

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book", nargs="?")
    ap.add_argument("--everand", help="build a stand-in from an Everand folder (text/ + figures/)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = a.out
    for sub in ("pages", "images"):
        shutil.rmtree(f"{out}/{sub}", ignore_errors=True); os.makedirs(f"{out}/{sub}")
    if a.everand:
        n, figs, vec = ingest_everand(a.everand, out); kind = "everand-standin"
    elif a.book.lower().endswith(".pdf"):
        n, figs, vec = ingest_pdf(a.book, out); kind = "pdf"
    elif a.book.lower().endswith(".epub"):
        n, figs, vec = ingest_epub(a.book, out); kind = "epub"
    else:
        sys.exit("give a .pdf or .epub (or --everand DIR)")
    figs.sort(key=lambda f: (not f["is_cover"], f["page"]))
    save_json(figs + vec, f"{out}/figures.json")
    sommaire, chapters = find_structure(out, n)
    open(f"{out}/sommaire.txt", "w").write(sommaire)
    save_json(chapters, f"{out}/chapters.json")
    with open(f"{out}/figures_review.txt", "w") as fh:
        for f in figs + vec:
            fh.write(f"=== page {f['page']}  {f['source']}  cover={f['is_cover']}  include={f['include']}  "
                     f"{f.get('file') or ''} {f.get('kind','')}\n{f['ocr']}\n\n")
    save_json({"kind": kind, "source": a.book or a.everand, "pages": n, "figures": len(figs),
               "vector_candidates": len(vec), "chapters_found": sum(1 for c in chapters if c.get("page"))},
              f"{out}/meta.json")
    print(f"ingest: {kind}, {n} pages, {len(figs)} pictures ({sum(f['is_cover'] for f in figs)} cover), "
          f"{len(vec)} vector-chart candidates, {len(chapters)} chapters in sommaire, "
          f"{sum(1 for c in chapters if c.get('page'))} located")

if __name__ == "__main__":
    main()
