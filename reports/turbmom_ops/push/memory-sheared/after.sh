#!/usr/bin/env bash
# after.sh DIR OUT : makes the two extra theory files behind after.log and after_step.log (set A, clock 1). Looks made after the reading was opened. About 7 and 45 minutes on 4 cores.
set -eu
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=4; mkdir -p "$2/th72" "$2/th3"
python predict.py 72 0.0169 0.48 10 0.5 "$1/A/w_*.npz" "$2/th72/A_1_1.0.npz" 1 1.0   # waves to 24
python predict.py 96 0.0169 0.48 10 0.5 "$1/A/w_*.npz" "$2/th3/A_3_1.0.npz" 3 1.0    # age step 0.016
# then: python after.py DIR TH OUT/th72 > after.log ; python after_step.py TH OUT/th3 > after_step.log   (TH: files of theory.sh; all are kept in theory/)
