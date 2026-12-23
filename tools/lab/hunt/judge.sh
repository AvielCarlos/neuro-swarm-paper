#!/bin/bash
# judge.sh ideas/x.py LOOKS : exam once, plus the look-ahead test at three cut dates
cd /home/user/hunt; export HUNT=judge OMP_NUM_THREADS=1; f=$1; n=$(basename $f .py); mkdir -p judged
python3 -W ignore judge.py $f $2 | tee judged/$n.json; python3 -W ignore judge.py $f save /tmp/j_full.npz
for d in 2022-09-15 2024-06-10 2026-02-20; do HUNT_END=$d python3 -W ignore judge.py $f save /tmp/j_cut.npz; python3 -c "
import numpy as np;a=np.load('/tmp/j_full.npz')['G'];b=np.load('/tmp/j_cut.npz')['G'];print('cut $d: biggest weight change',float(np.abs(a[:len(b)]-b).max()))"; done | tee -a judged/$n.json
