#!/usr/bin/env python3
import os, sys, json, time, struct, subprocess, glob
ROOT="/workspace/noizat-hunt"
sys.path.insert(0, ROOT)
sys.path.insert(0, ROOT+"/nogate_c")
import hunt as H
from nogate_c_lib import pack_blocks, count_total, prepare_blocks, WORDS, H160, WIN
FOUND=os.path.join(ROOT,"FOUND_SECRET.txt")
LOG=os.path.join(ROOT,"searches.log")
PROG=os.path.join(ROOT,"nogate_c/ng1_progress.txt")

def log_prog(msg):
    line="%s %s"%(time.strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line, flush=True)
    open(PROG,"a").write(line+"\n")

def log_search(**kw):
    open(LOG,"a").write(json.dumps(kw)+"\n")

# 1) gated reserve credits-OUT
log_prog("resout_gated start")
for f in sorted(glob.glob(ROOT+"/q1204/res_out/*.txt")):
    lab="GATE_resout_"+os.path.splitext(os.path.basename(f))[0]
    t0=time.time()
    r=subprocess.run(["python3",ROOT+"/hunt.py","solvefile",f,"--fast","--path","m/84'/0'/0'/0/0","--gap","1","--label",lab],
                     capture_output=True, text=True)
    secs=round(time.time()-t0,3)
    if r.returncode!=0 or "finished. hits:" not in r.stdout:
        log_prog("ERROR %s rc=%s"%(lab,r.returncode))
        open(ROOT+"/nogate_c/last_resout.log","w").write(r.stdout+"\n"+r.stderr)
        raise SystemExit(1)
    hits=0
    for line in r.stdout.splitlines():
        if line.startswith("finished. hits:"):
            hits=int(line.split(":")[1].split()[0])
        if line.startswith("total combinations:"):
            tot=int(line.split(":")[1].strip())
    matched="ADDRESS MATCH" in r.stdout
    log_prog("%s tot=%s hits=%s matched=%s secs=%.1f"%(lab,tot,hits,matched,secs))
    if matched: log_prog("HIT %s"%lab)
log_prog("resout_gated ALLDONE")

# 2) no-gate forka classic reserve (credits-IN held frame) — may overlap Q2; still run under nogate_c for engine consistency if not already
# Q2 already covered reserve91 x held+ext. Skip if labeled.
# no-gate: classic noreserve pool16 held frame (291200) — high value not in NG1
# no-gate: resout_held (credits-OUT reserve x held 160)
# no-gate: resout widened 8 templates

def run_ng(path, label, gap=1):
    L=H.Lists()
    blocks,_=H.parse_template(L,path,None)
    blocks, total = prepare_blocks(blocks, L)
    blob,_=pack_blocks(blocks)
    binf=os.path.join(ROOT,"nogate_c","tmp_post.bin")
    open(binf,"wb").write(blob)
    t0=time.time()
    r=subprocess.run([ROOT+"/nogate_c/nogate_c",binf,WORDS,H160,str(WIN),str(gap),FOUND],capture_output=True,text=True)
    secs=time.time()-t0
    matched="HIT" in r.stdout
    done_ok=any(x.startswith("DONE ") and x.split()[1]==x.split()[2] for x in r.stdout.splitlines())
    if r.returncode!=0 or not done_ok:
        log_prog("ERROR %s rc=%s %r"%(label,r.returncode,r.stderr[-300:])); raise SystemExit(1)
    log_search(time=time.strftime("%Y-%m-%d %H:%M:%S"), label=label, combinations=total, tested=total,
               checksum_required=False, engine="nogate_c", seconds=round(secs,3),
               rate=round(total/secs if secs else 0,1), gap=gap, address_match=bool(matched))
    log_prog("%s tested=%d secs=%.1f rate=%.0f/s hit=%s"%(label,total,secs,total/secs if secs else 0,matched))
    if matched: log_prog("HIT %s"%label)
    return matched

# skip already done
done=set()
for line in open(LOG):
    try:
        r=json.loads(line)
        if r.get("engine")=="nogate_c": done.add(r["label"])
    except: pass

jobs=[
    (ROOT+"/forka/a0_classic_noreserve/pool16.txt","NG2_forka_noreserve_held"),
    (ROOT+"/q1204/res_out/resout_held.txt","NG2_resout_held"),
]
for a,b in [("energie","physique"),("physique","energie"),("physique","source"),("source","physique"),
            ("monnaie","piece"),("piece","monnaie"),("piece","metal"),("metal","piece")]:
    jobs.append((ROOT+"/q1204/res_out/resout_%s_%s.txt"%(a,b), "NG2_resout_%s_%s"%(a,b)))

# gap=5 cheap insurance on tiny sets
for f in sorted(glob.glob(ROOT+"/w2021/tpl/*.txt")):
    jobs.append((f, "NG2_gap5_w2021_"+os.path.splitext(os.path.basename(f))[0]+"__GAP5"))

log_prog("NG2 start jobs=%d"%len(jobs))
for path,label in jobs:
    if label in done or label.replace("__GAP5","") in done and "GAP5" in label:
        # handle gap5 specially
        pass
    if label in done:
        log_prog("SKIP %s"%label); continue
    gap=5 if "__GAP5" in label else 1
    lab=label.replace("__GAP5","") if gap==5 else label
    if gap==5:
        lab="NG2_gap5_"+lab.split("NG2_gap5_")[-1] if lab.startswith("NG2_gap5_") else label
        # rebuild clean label
        lab=label.replace("__GAP5","")
    if lab in done:
        log_prog("SKIP %s"%lab); continue
    run_ng(path, lab, gap=gap)

# also Q5 gap5
if "NG2_gap5_q5" not in done:
    run_ng(ROOT+"/q1204/q5/q5_res.txt","NG2_gap5_q5",gap=5)

log_prog("NG2 ALLDONE")
