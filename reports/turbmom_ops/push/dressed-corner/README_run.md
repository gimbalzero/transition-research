# To run again
Copy the `.txt` files without the ending into an empty folder, with `mw.py`, `pairs.py`, `num.py`, `pk.c` (`../many-waves/run/`), `build.py` (`../many-waves/programs/`),
`base.py`, `resp.py` (`../rivals/judge_programs/`), `two_time.py`, `open.c` (`../budget-first/`).
`pk.c`, `open.c`, `ring.c` -> `libpk.so`, `libopen.so`, `libring.so`; `tk.c` with `-DN=6` and `-DN=2` -> `libtk6.so`, `libtk2.so` (gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC).
Bare ring: `nk.py S 4 6`, then `nk.py S 2 6 nk_S0_4_6.npz`. Corners: `solve_c.py S 0 48 20 1 nk_S0_4_6.npz`. Both save every step and resume.
Checks: `t_nets.py` (also wants `../three-swirl-answer/programs/` in `tsw/`), `t_bare.py S 0 48 20`, `check1.py`, `diag_ex.py`.
