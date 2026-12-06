#!/usr/bin/env python3
"""NG5: no-gate gap=5 on Q1INV then SLIP1 held. Resume-safe. Loud failures."""
import os, sys, json, time, struct, subprocess
ROOT = "/workspace/noizat-hunt"
sys.path.insert(0, ROOT)
sys.path.insert(0, ROOT + "/nogate_c")
import hunt as H
from nogate_c_lib import pack_blocks, count_total, prepare_blocks, WORDS, H160, WIN

FOUND = os.path.join(ROOT, "FOUND_SECRET.txt")
LOG = os.path.join(ROOT, "searches.log")
PROG = os.path.join(ROOT, "nogate_c", "ng1_progress.txt")
BATCH_BIN = os.path.join(ROOT, "nogate_c", "nogate_batch")
PACK_DIR = os.path.join(ROOT, "nogate_c", "ng5_q1inv_bins")
GAP = 5
os.makedirs(PACK_DIR, exist_ok=True)

def log_prog(msg):
    line = "%s %s" % (time.strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line, flush=True)
    open(PROG, "a").write(line + "\n")

def log_search(label, total, secs, matched, gap=GAP):
    rate = total / secs if secs > 0 else 0
    rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "label": label,
           "combinations": total, "tested": total, "checksum_required": False,
           "engine": "nogate_c", "seconds": round(secs, 3), "rate": round(rate, 1),
           "gap": gap, "address_match": bool(matched)}
    open(LOG, "a").write(json.dumps(rec) + "\n")

def done_labels():
    done = set()
    if os.path.exists(LOG):
        for line in open(LOG):
            try:
                r = json.loads(line)
                if r.get("engine") == "nogate_c" and r.get("label"):
                    done.add(r["label"])
            except Exception:
                pass
    if os.path.exists(PROG):
        for line in open(PROG):
            if " tested=" in line and ("NG5_gap5_q1inv_" in line or "NG5_gap5_slip1_held_" in line):
                lab = line.split(" ", 2)[-1]
                lab = lab.split(" tested=")[0]
                done.add(lab)
    return done

def run_packed(label, blob, total, binf):
    open(binf, "wb").write(blob)
    t0 = time.time()
    r = subprocess.run([ROOT + "/nogate_c/nogate_c", binf, WORDS, H160, str(WIN), str(GAP), FOUND],
                       capture_output=True, text=True)
    secs = time.time() - t0
    matched = "HIT" in r.stdout
    done_ok = any(x.startswith("DONE ") and x.split()[1] == x.split()[2] for x in r.stdout.splitlines())
    if r.returncode != 0 or not done_ok:
        log_prog("ERROR %s rc=%s stderr=%r stdout=%r" % (label, r.returncode, r.stderr[-300:], r.stdout[-300:]))
        raise SystemExit(1)
    log_search(label, total, secs, matched)
    log_prog("%s tested=%d secs=%.1f rate=%.0f/s hit=%s" % (label, total, secs, total / secs if secs else 0, matched))
    if matched:
        log_prog("HIT %s" % label)
    return matched

def run_q1inv(done):
    L = H.Lists()
    man = []
    with open(ROOT + "/packs/q1inv/manifest.tsv") as fh:
        rows = [line.rstrip("\n").split("\t") for line in fh]
    skipped = 0
    for name, exp in rows:
        label = "NG5_gap5_q1inv_" + name
        if label in done:
            skipped += 1
            continue
        path = ROOT + "/packs/q1inv/tpl/%s.txt" % name
        blocks, _ = H.parse_template(L, path, None)
        # Archived q1inv expected totals are raw (pre no-repeat).
        blocks, total = prepare_blocks(blocks, L, allow_repeats=True)
        if total != int(exp):
            log_prog("ERROR total mismatch %s %s vs %s" % (name, total, exp))
            raise SystemExit(1)
        blob, _ = pack_blocks(blocks)
        binf = os.path.join(PACK_DIR, name + ".bin")
        open(binf, "wb").write(blob)
        man.append((label, binf, total, name))
    log_prog("NG5 q1inv packing remaining=%d already_done=%d" % (len(man), skipped))
    if not man:
        return
    if not os.path.isfile(BATCH_BIN):
        binf = os.path.join(ROOT, "nogate_c", "tmp_ng5.bin")
        for label, src, total, name in man:
            run_packed(label, open(src, "rb").read(), total, binf)
        return
    listfile = os.path.join(ROOT, "nogate_c", "ng5_q1inv_batch.list")
    with open(listfile, "w") as f:
        for label, binf, total, name in man:
            f.write("%s %d\n" % (binf, total))
    t0 = time.time()
    p = subprocess.Popen([BATCH_BIN, "--batch", listfile, WORDS, H160, str(WIN), str(GAP), FOUND],
                         stdout=subprocess.PIPE, stderr=open(ROOT + "/nogate_c/ng5_batch.err", "w"), text=True)
    job_i = 0
    hits = 0
    last = t0
    for line in p.stdout:
        line = line.rstrip("\n")
        if line.startswith("JOB "):
            status = line.split()[3]
            matched = status == "HIT"
            now = time.time()
            label, binf, total, name = man[job_i]
            job_i += 1
            log_search(label, total, now - last, matched)
            last = now
            if matched:
                hits += 1
                log_prog("HIT %s" % label)
            if job_i % 50 == 0 or job_i == len(man):
                log_prog("NG5 q1inv batch progress %d/%d hits=%d" % (job_i, len(man), hits))
        elif line.startswith("JOBFAIL"):
            log_prog("ERROR " + line)
            p.kill()
            raise SystemExit(1)
        elif line.startswith("BATCHDONE"):
            log_prog("NG5 " + line)
    rc = p.wait()
    err = open(ROOT + "/nogate_c/ng5_batch.err").read()
    secs = time.time() - t0
    log_prog("NG5 q1inv batch wall=%.1fs jobs=%d rc=%d" % (secs, job_i, rc))
    if rc != 0 or job_i != len(man):
        log_prog("ERROR batch incomplete rc=%d job_i=%d expected=%d stderr=%r" % (rc, job_i, len(man), err[-500:]))
        raise SystemExit(1)
    tot_ph = sum(t for _, _, t, _ in man)
    log_prog("NG5 q1inv cleared phrases=%d avg_rate=%.0f/s hits=%d" % (tot_ph, tot_ph / secs if secs else 0, hits))

def run_slip1_held(done):
    L = H.Lists()
    blocks, _ = H.parse_template(L, os.path.join(ROOT, "w2021/tpl/energie_physique.txt"), None)
    SH = lambda p: (23 - p) * 11
    binf = os.path.join(ROOT, "nogate_c", "tmp_ng5_slip.bin")
    for s in range(1, 24):
        label = "NG5_gap5_slip1_held_s%02d" % s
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
        mask64 = 2 ** 64 - 1
        parts = [struct.pack("<I", len(var))]
        b3 = (base << 3)
        parts.append(struct.pack("<4Q", *[(b3 >> (64 * k)) & mask64 for k in range(4)]))
        parts.append(struct.pack("<B", 0) + bytes(8))
        for lst in var:
            parts.append(struct.pack("<I", len(lst)))
            parts.extend(struct.pack("<4Q", *[((c << 3) >> (64 * k)) & mask64 for k in range(4)]) for c in lst)
        run_packed(label, b"".join(parts), total, binf)

def main():
    done = done_labels()
    log_prog("NG5 start done_already=%d" % len([x for x in done if x.startswith("NG5_")]))
    run_q1inv(done)
    run_slip1_held(done)
    log_prog("NG5 ALLDONE")

if __name__ == "__main__":
    main()
