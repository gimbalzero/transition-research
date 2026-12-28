Run from one folder with `.txt` stripped, next to `push/many-waves/programs/build.py.txt` and `run/{mw.py,pairs.py,pk.c}.txt` (unchanged).
`gcc -O3 -march=native -ffast-math cp.c -o cp -lm; gcc -O3 -march=native -ffast-math -shared -fPIC pk.c -o libpk.so`; OMP_NUM_THREADS=1.
`form.py cell slow course copies variant time seed [step]` (slow: 0 no wave, 1 wave, 2 unstirred wave, 3 four times stirred);
`pr.py cell slow` pairs; `stat.py` means over sign draws; `full.py` the copy check. `cp.c` also holds the shared-tensor copies first tried.
`chk.py`, `chk2.py` energy conservation (chk2 with AMP=.4). `copies_check.log.txt`: the shared-tensor and independent-sign checks.
