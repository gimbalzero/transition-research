# Plane Couette flow, DNS profiles

- `coue171.dat`, `coue260.dat`, `coue507.dat`, `coue986.dat`: Pirozzoli, S., Bernardini, M. & Orlandi, P. (2014),
  Turbulence statistics in Couette flow at high Reynolds number, J. Fluid Mech. 758, 327-343,
  doi:10.1017/jfm.2014.529. Data: https://newton.dma.uniroma1.it/couette/ (see `README_source.txt`). PDF in the
  owner's Drive. Register key `Pirozzoli2014`.
- `Cou1000.16pi.avg.txt`, `Cou2000.16pi.avg.txt`: Hoyas, S. & Oberlack, M. (2024), J. Fluid Mech. 987 R9. Register
  key `Hoyas2024`.

Read by `src/turbmom/data.py` (`_couette`): columns y/h, y+, U+, u', v', w', u'v'+; Re_τ = y+/(y/h) of the last row;
the scorecard's drag target is U+ of the last row.

## Target-definition check against the paper (2026-12-11)
The paper's Table 1 gives Re_c = h u_c/ν = 3000, 4800, 10133, 21333 and Re_τ = 171, 260, 507, 986, with u_c the
centreline velocity (half the wall-speed difference). Linear extrapolation of the last four rows of each file to
y/h = 1 (U − u_c is odd about the centreline) gives u_c+ = 17.601, 18.574, 19.890, 21.562, and Re_c/u_c+ = 170.4,
258.4, 509.5, 989.4: exactly the files' own Re_τ. The files are self-consistent; the paper's Re_τ values are rounded
(u_c+ = Re_c/Re_τ from Table 1 is off by up to 0.5%, so it is not used). Using the last row (y/h 0.991-0.996) rather
than y/h = 1 makes the drag target low by 0.31, 0.27, 0.11 and 0.07 points (drag error % shifts up by that much).
No benchmark change: the shift is below the ±3% band's resolution and changes no pass/fail result of any scored model
(e.g. the principle's −3.5/−3.9 at Re_τ 170/258 would read −3.2/−3.6, still failing). It is recorded as part of the
target's definition uncertainty. The paper's classical log-law constants for these data are κ ≈ 0.41, C ≈ 5.
