#!/bin/bash
cd /home/user/hunt; export HUNT=judge OMP_NUM_THREADS=1; f=$1; n=$(basename $f .py); mkdir -p judged
python3 -W ignore judge_m.py $f $2 | tee judged/$n.json; python3 -W ignore judge_m.py $f save /tmp/j_full.npz
for d in 2011-09-15 2019-06-10 2025-02-20; do HUNT_END=$d python3 -W ignore judge_m.py $f save /tmp/j_cut.npz; python3 -c "
import numpy as np;a=np.load('/tmp/j_full.npz')['G'];b=np.load('/tmp/j_cut.npz')['G'];print('cut $d: biggest weight change',float(np.abs(a[:len(b)-1]-b[:-1]).max()))"; done | tee -a judged/$n.json
