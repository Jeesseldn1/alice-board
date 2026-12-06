#!/usr/bin/env python3
import os, sys, json, time, subprocess, glob
ROOT="/workspace/noizat-hunt"
sys.path.insert(0, ROOT); sys.path.insert(0, ROOT+"/nogate_c")
import hunt as H
from nogate_c_lib import pack_blocks, count_total, prepare_blocks, WORDS, H160, WIN
FOUND=os.path.join(ROOT,"FOUND_SECRET.txt"); LOG=os.path.join(ROOT,"searches.log")
PROG=os.path.join(ROOT,"nogate_c/ng1_progress.txt")

def log_prog(msg):
    line="%s %s"%(time.strftime("%Y-%m-%d %H:%M:%S"), msg)
    print(line, flush=True); open(PROG,"a").write(line+"\n")

def run_ng(path, label, gap=1):
    L=H.Lists(); blocks,_=H.parse_template(L,path,None)
    blocks, total = prepare_blocks(blocks, L); blob,_=pack_blocks(blocks)
    binf=os.path.join(ROOT,"nogate_c","tmp_ng4.bin"); open(binf,"wb").write(blob)
    t0=time.time()
    r=subprocess.run([ROOT+"/nogate_c/nogate_c",binf,WORDS,H160,str(WIN),str(gap),FOUND],capture_output=True,text=True)
    secs=time.time()-t0
    matched="HIT" in r.stdout
    done_ok=any(x.startswith("DONE ") and x.split()[1]==x.split()[2] for x in r.stdout.splitlines())
    if r.returncode!=0 or not done_ok:
        log_prog("ERROR %s rc=%s stderr=%r"%(label,r.returncode,r.stderr[-300:])); raise SystemExit(1)
    open(LOG,"a").write(json.dumps({"time":time.strftime("%Y-%m-%d %H:%M:%S"),"label":label,"combinations":total,"tested":total,
        "checksum_required":False,"engine":"nogate_c","seconds":round(secs,3),"rate":round(total/secs if secs else 0,1),
        "gap":gap,"address_match":bool(matched)})+"\n")
    log_prog("%s tested=%d secs=%.1f rate=%.0f/s hit=%s"%(label,total,secs,total/secs if secs else 0,matched))
    if matched: log_prog("HIT %s"%label)

log_prog("NG4 start")
run_ng(ROOT+"/forka/a0_classic_noreserve/pool16.txt","NG4_gap5_noreserve_in_held",5)
run_ng(ROOT+"/q1204/ng2_noreserve_out_held.txt","NG4_gap5_noreserve_out_held",5)
for f in sorted(glob.glob(ROOT+"/q1204/q1/*.txt")):
    lab="NG4_gap5_q1_"+os.path.splitext(os.path.basename(f))[0]
    run_ng(f, lab, 5)
log_prog("NG4 ALLDONE")
