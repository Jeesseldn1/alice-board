#!/bin/bash
# SLIP1 checksum-only single-slot sweep. Stops on first error.
set -e
M=/workspace/noizat-hunt
cd $M/slip1
g(){ name=$1; shift; echo "== group $name start $(TZ=Asia/Singapore date '+%F %T SGT')"; python3 slip1.py "$name" "$@"; echo "== group $name end $(TZ=Asia/Singapore date '+%F %T SGT')"; }
g held  $M/w2021/tpl/energie_physique.txt
g w1    $(ls $M/w1/core/*.txt $M/w1/hedged/*.txt)
g forka $M/forka/w1_gap/*.txt $M/forka/a0_classic_reserve/pool14.txt $M/forka/a0_classic_noreserve/pool16.txt
g g25t1 $(ls $M/g25/t1/*.txt)
g recon30 $(ls $M/recon30/*.txt)
g recon31 $(ls $M/recon31/*.txt)
g recon32 $(ls $M/recon32/*.txt)
g recon15 $(ls $M/recon15/*.txt)
g i1    $(ls $M/i1/*.txt)
g m1    $(ls $M/m1/*.txt)
g g25t7 $(ls $M/g25/t7/*.txt)
g g25t6 $(ls $M/g25/t6/*.txt)
g g25t2 $(ls $M/g25/t2/*.txt)
g g25t4 $(ls $M/g25/t4/*.txt)
echo ALLDONE
