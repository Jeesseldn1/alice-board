#!/usr/bin/env python3
"""NG1: no-gate re-derive of already-built gated packs, smallest first. Never prints phrases."""
import os, sys, json, time, struct, subprocess, tempfile, glob
ROOT = "/workspace/noizat-hunt"
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "nogate_c"))
import hunt as H
from nogate_c_lib import pack_blocks, count_total, prepare_blocks, ENG, WORDS, H160, WIN

LOG = os.path.join(ROOT, "searches.log")
FOUND = os.path.join(ROOT, "FOUND_SECRET.txt")
PROGRESS = os.path.join(ROOT, "nogate_c", "ng1_progress.txt")
GAP = 1

def done_labels():
    s = set()
    if os.path.exists(LOG):
        for line in open(LOG):
            try:
                r = json.loads(line)
                if r.get("engine") == "nogate_c" and r.get("address_match") is not None:
                    s.add(r["label"])
            except Exception:
                pass
    return s

def log_prog(msg):
    line = "%s %s" % (time.strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line, flush=True)
    with open(PROGRESS, "a") as f:
        f.write(line + "\n")

def run_packed(label, blob, total, gap=GAP):
    d = tempfile.mkdtemp(prefix="ngc_", dir=os.path.join(ROOT, "nogate_c"))
    binf = os.path.join(d, "blocks.bin")
    open(binf, "wb").write(blob)
    t0 = time.time()
    # clear stale FOUND mtime check via HIT line only
    p = subprocess.run([ENG, binf, WORDS, H160, str(WIN), str(gap), FOUND],
                       capture_output=True, text=True)
    secs = round(time.time() - t0, 3)
    try:
        os.remove(binf); os.rmdir(d)
    except OSError:
        pass
    matched = "HIT" in p.stdout
    done_ok = any(line.startswith("DONE ") and line.split()[1] == line.split()[2]
                  for line in p.stdout.splitlines() if line.startswith("DONE "))
    if p.returncode != 0 or not done_ok:
        log_prog("ERROR %s rc=%s done_ok=%s stderr=%r" % (label, p.returncode, done_ok, p.stderr[-400:]))
        raise SystemExit(1)
    rate = total / secs if secs > 0 else 0
    rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "label": label,
           "combinations": total, "tested": total, "checksum_required": False,
           "engine": "nogate_c", "seconds": secs, "rate": round(rate, 1),
           "gap": gap, "address_match": bool(matched)}
    with open(LOG, "a") as f:
        f.write(json.dumps(rec) + "\n")
    log_prog("%s tested=%d secs=%.1f rate=%.0f/s hit=%s" % (label, total, secs, rate, matched))
    if matched:
        log_prog("HIT %s" % label)
    return matched

def run_template(path, label, done):
    if label in done:
        log_prog("SKIP %s" % label)
        return False
    L = H.Lists()
    blocks, final = H.parse_template(L, path, None)
    if isinstance(final, str):
        final = [final]
    if [w.lower() for w in final] != ["win"]:
        raise SystemExit("bad final in %s" % path)
    if any(b[2] == "seq" and b[3] is None for b in blocks):
        raise SystemExit("seq in %s" % path)
    blocks, total = prepare_blocks(blocks, L)
    blob, _ = pack_blocks(blocks)
    return run_packed(label, blob, total)

def run_slip1_held(done):
    """No-gate full derive of SLIP1 held base (each slot 1..23 opened to 2048)."""
    L = H.Lists()
    blocks, _ = H.parse_template(L, os.path.join(ROOT, "w2021/tpl/energie_physique.txt"), None)
    SH = lambda p: (23 - p) * 11
    any_hit = False
    for s in range(1, 24):
        label = "NG1_slip1_held_s%02d" % s
        if label in done:
            log_prog("SKIP %s" % label)
            continue
        lists = []
        for p0, p1, kind, opts, contribs in blocks:
            if p0 <= s <= p1:
                mask = ~(2047 << SH(s))
                lists.append(sorted({c & mask for c in contribs}))
                lists.append([i << SH(s) for i in range(2048)])
            else:
                lists.append(sorted(set(contribs)))
        # pack like pack_blocks but from raw contrib lists
        base = 0
        var = []
        for lst in lists:
            if len(lst) == 1:
                base |= lst[0]
            else:
                var.append(lst)
        var.sort(key=len)
        comb = [0]
        while var and len(comb) * len(var[0]) <= 5000:
            nxt = var.pop(0)
            comb = [x | y for x in comb for y in nxt]
        var.insert(0, comb)
        total = 1
        for lst in var:
            total *= len(lst)
        mask = 2 ** 64 - 1
        parts = [struct.pack("<I", len(var))]
        b3 = (base << 3)
        parts.append(struct.pack("<4Q", *[(b3 >> (64 * k)) & mask for k in range(4)]))
        parts.append(struct.pack("<B", 0) + bytes(8))
        for lst in var:
            parts.append(struct.pack("<I", len(lst)))
            parts.extend(struct.pack("<4Q", *[((c << 3) >> (64 * k)) & mask for k in range(4)]) for c in lst)
        if run_packed(label, b"".join(parts), total):
            any_hit = True
    return any_hit

def main():
    done = done_labels()
    log_prog("NG1 start done_already=%d" % len(done))
    # 1. w2021
    for f in sorted(glob.glob(ROOT + "/w2021/tpl/*.txt")):
        run_template(f, "NG1_w2021_" + os.path.splitext(os.path.basename(f))[0], done)
    # 2. Q5 (may already be logged as bench_q5 — also run under canonical label)
    run_template(ROOT + "/q1204/q5/q5_res.txt", "NG1_q5_adopter", done)
    # 3. Q4
    run_template(ROOT + "/q1204/q4/q4_in.txt", "NG1_q4_backcover", done)
    # 4. Q1INV
    man = ROOT + "/packs/q1inv/manifest.tsv"
    with open(man) as fh:
        rows = [line.rstrip("\n").split("\t") for line in fh]
    for i, (name, exp) in enumerate(rows, 1):
        label = "NG1_q1inv_" + name
        if label in done:
            if i % 50 == 0 or i == len(rows):
                log_prog("SKIP progress q1inv %d/%d" % (i, len(rows)))
            continue
        path = ROOT + "/packs/q1inv/tpl/%s.txt" % name
        hit = run_template(path, label, done)
        if i % 25 == 0 or i == len(rows):
            log_prog("q1inv progress %d/%d" % (i, len(rows)))
    # 5. Q1
    for f in sorted(glob.glob(ROOT + "/q1204/q1/*.txt")):
        run_template(f, "NG1_q1_" + os.path.splitext(os.path.basename(f))[0], done)
    # 6. SLIP1 held
    run_slip1_held(done)
    log_prog("NG1 ALLDONE")

if __name__ == "__main__":
    main()
