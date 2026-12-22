# Rotating pipe: <u_r u_z> and <u_theta u_z> from a second set of direct simulations (digitised)

**Use in this project: diagnosis only.** Not a benchmark row; nothing is fitted to it.

Source: Ashton, N., Davis, J. & Brehm, C. (2019). *Assessment of the elliptic blending Reynolds stress model for a
rotating turbulent pipe flow using new DNS data.* AIAA Paper 2019-2966, doi:10.2514/6.2019-2966. Read from the free
copy at <https://par.nsf.gov/servlets/purl/10317510> (NSF Public Access Repository), 2026-12-22. The PDF is copyrighted
and is not committed ("Copyright (c) 2019 by the authors, published by AIAA with permission"; the copy states neither a
reuse licence nor a prohibition). Only values read from its figures are here. The simulations are described in the paper's reference 21 (Davis et al.), not read.

Simulations: fully developed rotating pipe, length 12.5 D, Re = U_b D / nu = 5300, 11700, 19000, N = 0, 0.5, 1, 3.
Stated statistical or numerical uncertainty: none found.

## Files
`shear.csv`: `Re_b, quantity, N, r_R, value_over_Ub2`, from the black markers of figures 3 (Re 19000) and 9 (Re 5300).
`uv` is the paper's <u'v'>/U_b^2 (axial-radial) and `uw` its <u'w'>/U_b^2 (axial-azimuthal). The figures are vector
drawings, so marker centres are read from the file's paths (`digitize.py`), with legend markers removed.

**Signs.** `uv` is positive in the same sense as the Rome simulations' <u_z u_r>. The sense of the azimuthal
coordinate is not stated, so **the sign of `uw` against our convention is not established**.

## Checks (`digitize.log`)
- `uv` against the Rome simulations (`rotating_pipe_dns`) at the same Re_b 5300, N 0, 0.5, 1: within 3% at r/R 0.3,
  0.5, 0.7. At Re_b 19000 against Rome's 17000: within 4%. So the reading and these simulations agree with Rome's.
- `uw` at N = 0 is zero by symmetry: digitised values stay below 1.1e-4 (the reading's and the statistics' noise).
- Rome's files have no <u_theta u_z>, so `uw` has no independent check.
