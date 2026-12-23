# Scripts for the "stir the spin" card, second version (UNFINISHED, screen-grade)

Working scripts as they stood; not cleaned, not part of CI. Run from this folder with OMP_NUM_THREADS=1 and OPENBLAS_NUM_THREADS=1.
Paths to the repository are written for /home/user/transition-research. Every solve goes through tools/b1d_row_guard.py.

- Data loading: `load.py`. First-version forms F1 to F3: `fit.py`, `solve.py`, `s3.py`, `s4.py`; offset: `delta.py`.
- F5 a priori, controls, ablations: `v2.py` (library), `r1.py` to `r5.py`, `r8.py`, `r9.py`, `q2.py`; second code `chk5.py`; `c1.py` (x1.5, capped mixing length).
- Dissipation damping: `ae.py`. Integral-constraint law: `c2.py`. Turning frame: `rot.py`, `blind.py`, `blind2.py`. Offset for F5: `delta5.py`.
- Channel solver: `s6.py` (grid, ball), `s7.py` (iteration; F5b), `s7c.py` (F5c). F5 without repair: set REPAIR = False in `s7.py`.
- Ripple tests: `s8.py` (soft ball, needs `wend.py`), `s9.py`, `s10.py`, `s11.py`. Pipe: `pipe.py` (F5), `pipec.py`, `pipec2.py` (F5c).

Some scripts read small files that `r1.py` writes: `ball_tied.npy` = [a, factor on d, c_t, A] = [0.2833, 0.9031, 1.1013, 54.47].
`rot_f.py` is the first 24 lines of `rot.py`.
