export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
#            name  N  yn  yf   u0  nth nr nl nout
python t3h.py ref  64 10 0.9  -16  20 7 7 10
python t3h.py N48  48 10 0.9  -16  20 7 7 10
python t3h.py th   64 10 0.9  -16  14 7 7 10
python t3h.py y    64 13 0.7  -18  20 7 7 10
python t3h.py rad  64 10 0.9  -16  20 5 5 8
