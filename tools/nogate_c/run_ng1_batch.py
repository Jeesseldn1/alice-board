#!/usr/bin/env python3
"""Resume NG1 with batched q1inv, then Q1, then slip1 held."""
import os, sys, json, time, struct, subprocess, glob
ROOT = "/workspace/noizat-hunt"
sys.path.insert(0, ROOT)
sys.path.insert(0, ROOT + "/nogate_c")
import hunt as H
from nogate_c_lib import pack_blocks, count_total, prepare_blocks, WORDS, H160, WIN

FOUND = os.path.join(ROOT, "FOUND_SECRET.txt")
LOG = os.path.join(ROOT, "searches.log")
PROG = os.path.join(ROOT, "nogate_c", "ng1_progress.txt")
BATCH_BIN = os.path.join(ROOT, "nogate_c", "nogate_batch")
PACK_DIR = os.path.join(ROOT, "nogate_c", "q1inv_bins")
os.makedirs(PACK_DIR, exist_ok=True)

def log_prog(msg):
    line = "%s %s" % (time.strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line, flush=True)
    open(PROG, "a").write(line + "\n")

def log_search(label, total, secs, matched, gap=1):
    rate = total / secs if secs > 0 else 0
    rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "label": label,
           "combinations": total, "tested": total, "checksum_required": False,
           "engine": "nogate_c", "seconds": round(secs, 3), "rate": round(rate, 1),
           "gap": gap, "address_match": bool(matched)}
    open(LOG, "a").write(json.dumps(rec) + "\n")

done = set()
if os.path.exists(ROOT + "/nogate_c/q1inv_done_labels.txt"):
    done |= set(x.strip() for x in open(ROOT + "/nogate_c/q1inv_done_labels.txt") if x.strip())
for line in open(LOG):
    try:
        r = json.loads(line)
        if r.get("engine") == "nogate_c":
            done.add(r["label"])
    except Exception:
        pass
# also from progress lines
for line in open(PROG):
    if "NG1_q1inv_" in line and "tested=" in line:
        lab = line.split("NG1_q1inv_", 1)[1]
        lab = "NG1_q1inv_" + lab.split(" tested=")[0]
        done.add(lab)

L = H.Lists()
man = []
with open(ROOT + "/packs/q1inv/manifest.tsv") as fh:
    for line in fh:
        name, exp = line.rstrip("\n").split("\t")
        label = "NG1_q1inv_" + name
        if label in done:
            continue
        path = ROOT + "/packs/q1inv/tpl/%s.txt" % name
        blocks, final = H.parse_template(L, path, None)
        # Archived q1inv expected totals are raw (pre no-repeat). Pack with allow_repeats
        # so resume manifests stay valid; new hunts use prepare_blocks default (no repeats).
        blocks, total = prepare_blocks(blocks, L, allow_repeats=True)
        if total != int(exp):
            log_prog("ERROR total mismatch %s %s vs %s" % (name, total, exp))
            raise SystemExit(1)
        blob, _ = pack_blocks(blocks)
        binf = os.path.join(PACK_DIR, name + ".bin")
        open(binf, "wb").write(blob)
        man.append((label, binf, total, name))

listfile = os.path.join(ROOT, "nogate_c", "q1inv_batch.list")
with open(listfile, "w") as f:
    for label, binf, total, name in man:
        f.write("%s %d\n" % (binf, total))
log_prog("q1inv batch packing done remaining=%d already_done=%d" % (len(man), 900 - len(man)))

t0 = time.time()
p = subprocess.Popen([BATCH_BIN, "--batch", listfile, WORDS, H160, str(WIN), "1", FOUND],
                     stdout=subprocess.PIPE, stderr=open(ROOT+"/nogate_c/batch.err","w"), text=True)
job_i = 0
hits = 0
for line in p.stdout:
    line = line.rstrip("\n")
    if line.startswith("JOB "):
        parts = line.split()
        status = parts[3]
        matched = status == "HIT"
        label, binf, total, name = man[job_i]
        job_i += 1
        log_search(label, total, 0.0, matched)
        if matched:
            hits += 1
            log_prog("HIT %s" % label)
        if job_i % 50 == 0 or job_i == len(man):
            log_prog("q1inv batch progress %d/%d hits=%d" % (job_i, len(man), hits))
    elif line.startswith("JOBFAIL"):
        log_prog("ERROR " + line)
        p.kill()
        raise SystemExit(1)
    elif line.startswith("BATCHDONE"):
        log_prog(line)
rc = p.wait()
err = open(ROOT+"/nogate_c/batch.err").read()
secs = time.time() - t0
log_prog("q1inv batch wall=%.1fs jobs=%d rc=%d" % (secs, job_i, rc))
if rc != 0 or job_i != len(man):
    log_prog("ERROR batch incomplete rc=%d job_i=%d expected=%d stderr=%r" % (rc, job_i, len(man), err[-500:]))
    raise SystemExit(1)
tot_ph = sum(t for _, _, t, _ in man)
log_prog("q1inv remaining cleared phrases=%d avg_rate=%.0f/s" % (tot_ph, tot_ph / secs if secs else 0))

for f in sorted(glob.glob(ROOT + "/q1204/q1/*.txt")):
    label = "NG1_q1_" + os.path.splitext(os.path.basename(f))[0]
    if label in done:
        log_prog("SKIP %s" % label)
        continue
    blocks, _ = H.parse_template(L, f, None)
    blocks, total = prepare_blocks(blocks, L)
    blob, _ = pack_blocks(blocks)
    binf = os.path.join(ROOT, "nogate_c", "tmp_q1.bin")
    open(binf, "wb").write(blob)
    t1 = time.time()
    r = subprocess.run([ROOT + "/nogate_c/nogate_c", binf, WORDS, H160, str(WIN), "1", FOUND],
                       capture_output=True, text=True)
    s = time.time() - t1
    matched = "HIT" in r.stdout
    done_ok = any(x.startswith("DONE ") and x.split()[1] == x.split()[2] for x in r.stdout.splitlines())
    if r.returncode != 0 or not done_ok:
        log_prog("ERROR %s %r %r" % (label, r.returncode, r.stderr[-300:]))
        raise SystemExit(1)
    log_search(label, total, s, matched)
    log_prog("%s tested=%d secs=%.1f rate=%.0f/s hit=%s" % (label, total, s, total / s if s else 0, matched))

blocks, _ = H.parse_template(L, ROOT + "/w2021/tpl/energie_physique.txt", None)
SH = lambda p: (23 - p) * 11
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
    binf = os.path.join(ROOT, "nogate_c", "tmp_slip.bin")
    open(binf, "wb").write(b"".join(parts))
    t1 = time.time()
    r = subprocess.run([ROOT + "/nogate_c/nogate_c", binf, WORDS, H160, str(WIN), "1", FOUND],
                       capture_output=True, text=True)
    sec = time.time() - t1
    matched = "HIT" in r.stdout
    done_ok = any(x.startswith("DONE ") and x.split()[1] == x.split()[2] for x in r.stdout.splitlines())
    if r.returncode != 0 or not done_ok:
        log_prog("ERROR %s stderr=%r" % (label, r.stderr[-300:]))
        raise SystemExit(1)
    log_search(label, total, sec, matched)
    log_prog("%s tested=%d secs=%.1f rate=%.0f/s hit=%s" % (label, total, sec, total / sec if sec else 0, matched))

log_prog("NG1 ALLDONE")
