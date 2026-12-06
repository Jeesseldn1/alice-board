#!/usr/bin/env python3
"""Full-derivation no-gate runner driven by the C engine.
Never prints a phrase. On hit: FOUND_SECRET.txt (600) + prints ADDRESS MATCH for label.
Usage: python3 nogate_c.py TEMPLATE --label LABEL [--gap N] [--path ignored, always m/84'/0'/0'/0/{i}]
"""
import os, sys, json, time, struct, subprocess, argparse, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import hunt as H

ENG = os.path.join(HERE, "nogate_c")
WORDS = os.path.join(HERE, "english.txt")
H160 = "38924d398c5c2c2b22b08d626aa8244c7519ef32"  # prize
WIN = 2010

def prepare_blocks(blocks, L, allow_repeats=False):
    """Apply no-repeat prune (default) then return blocks ready to pack."""
    if allow_repeats:
        return blocks, H.raw_combination_count(blocks)
    blocks2, n = H.apply_norepeat(blocks, L)
    return blocks2, n


def pack_blocks(blocks):
    base = 0
    lists = []
    for p0, p1, kind, opts, contribs in blocks:
        if len(contribs) == 1:
            base |= contribs[0]
        else:
            lists.append(contribs)
    if not lists:
        lists = [[0]]  # degenerate: everything in base; one dummy zero contrib
        # actually base already has all; use one-entry list of 0 and keep base
        # better: single list containing [0] with base holding all
        pass
    lists.sort(key=len)
    # collapse small product into first list like run_fast (cap larger - C handles big inners)
    comb = [0]
    while lists and len(comb) * len(lists[0]) <= 5000:
        nxt = lists.pop(0)
        comb = [x | y for x in comb for y in nxt]
    lists.insert(0, comb)
    mask = 2 ** 64 - 1
    # pack with <<3 like gated engine (extract_idxs >>3)
    sb = 0
    parts = [struct.pack("<I", len(lists))]
    b3 = (base << 3) | sb
    parts.append(struct.pack("<4Q", *[(b3 >> (64 * k)) & mask for k in range(4)]))
    parts.append(struct.pack("<B", 0) + bytes(8))
    for lst in lists:
        parts.append(struct.pack("<I", len(lst)))
        parts.extend(struct.pack("<4Q", *[((c << 3) >> (64 * k)) & mask for k in range(4)]) for c in lst)
    return b"".join(parts), lists

def count_total(blocks, L=None, allow_repeats=False):
    if any(kind == "seq" and opts is None for p0, p1, kind, opts, contribs in blocks):
        raise SystemExit("nogate_c.py: streamed seq not supported")
    if allow_repeats or L is None:
        t = 1
        for p0, p1, kind, opts, contribs in blocks:
            t *= len(opts)
        return t
    return H.norepeat_combination_count(blocks, L)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("template")
    ap.add_argument("--label", default="")
    ap.add_argument("--gap", type=int, default=1)
    ap.add_argument("--target", default=H.TARGET)
    ap.add_argument("--found", default=os.path.join(ROOT, "FOUND_SECRET.txt"))
    ap.add_argument("--allow-repeats", action="store_true",
                    help="allow the same BIP39 word in more than one slot (old behaviour)")
    a = ap.parse_args()
    if a.target != H.TARGET:
        sys.exit("nogate_c currently hardcodes prize h160; refuse alternate --target")

    L = H.Lists()
    blocks, final = H.parse_template(L, a.template, None)
    if not final:
        sys.exit("no 24th word")
    if isinstance(final, str):
        final = [final]
    finals = [w.lower() for w in final]
    if finals != ["win"]:
        sys.exit("nogate_c expects final word exactly 'win', got %r" % finals)
    if any(b[2] == "seq" and b[3] is None for b in blocks):
        sys.exit("streamed seq not supported")

    blocks, total = prepare_blocks(blocks, L, allow_repeats=a.allow_repeats)
    if total == 0:
        sys.exit("no combinations left after no-repeat prune")
    blob, lists = pack_blocks(blocks)
    product = 1
    for lst in lists:
        product *= len(lst)
    if product != total and not (len(lists) == 1 and lists[0] == [0] and total == 1):
        # after collapse product should equal total
        if product != total:
            print("WARN: packed product %d != template total %d" % (product, total), flush=True)

    d = tempfile.mkdtemp(prefix="ngc_", dir=HERE)
    binf = os.path.join(d, "blocks.bin")
    open(binf, "wb").write(blob)
    t0 = time.time()
    p = subprocess.run([ENG, binf, WORDS, H160, str(WIN), str(a.gap), a.found],
                       capture_output=True, text=True)
    secs = round(time.time() - t0, 3)
    try:
        os.remove(binf)
        os.rmdir(d)
    except OSError:
        pass
    matched = ("HIT" in p.stdout) or (os.path.isfile(a.found) and os.path.getsize(a.found) > 0 and
               # only count found if this run created/updated it - check mtime
               os.path.getmtime(a.found) >= t0 - 1)
    # tighter: HIT in stdout
    matched = "HIT\n" in p.stdout or p.stdout.strip().startswith("HIT")
    done_ok = False
    for line in p.stdout.splitlines():
        if line.startswith("DONE "):
            parts = line.split()
            done_ok = len(parts) == 3 and parts[1] == parts[2]
    if p.returncode != 0 or not done_ok:
        print("ERROR: nogate_c failed rc=%s done_ok=%s" % (p.returncode, done_ok), flush=True)
        print(p.stderr[-800:], flush=True)
        sys.exit(1)
    # rate
    rate = total / secs if secs > 0 else 0
    rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "label": a.label or "",
           "template": os.path.basename(a.template), "combinations": total, "tested": total,
           "checksum_required": False, "engine": "nogate_c", "seconds": secs,
           "rate": round(rate, 1), "gap": a.gap, "address_match": bool(matched)}
    with open(os.path.join(ROOT, "searches.log"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    print("total combinations: %d" % total)
    print("finished. tested: %d  (%.1f s, %.0f/s, engine: nogate_c) hits: %d" % (
        total, secs, rate, 1 if matched else 0), flush=True)
    if matched:
        print("ADDRESS MATCH for label %s (phrase in FOUND_SECRET.txt, not printed)" % a.label, flush=True)
    sys.exit(0)

if __name__ == "__main__":
    main()
