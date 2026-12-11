# State of the I11 audition (`line/sheartime`)

Newest entry first. Numbers are screen-grade.

## Now

- **Audition closed: DEAD at kill item 1 (channel test).** Stopped as instructed. Nothing for the scoreboard.
- Plan, kill rule and the one decisive test: [AUDITION.md](AUDITION.md), written 2026-12-11 before any run.

## Log

### 2026-12-11: kill item 1, channel test (screen-grade; `sketches/channel_optimal.py`, `t1_*.log`)

Optimal transient growth of streamwise-uniform disturbances on the measured channel profile (Hoyas & Jimenez,
Re_tau 550), no wall distance anywhere; best spanwise wavenumber per horizon T; response envelope centre y_c and
half-power width w. Gains converged N = 100 vs 140 (to 1%); y_c and w to about 10% (envelope read on the grid).
- **Molecular viscosity only:** w grows with y_c and is roughly self-similar in the log region (w/y_c 1.3-1.6 for
  y_c+ 27-98), slope about 1.4-1.5. **Outside the declared band 0.30-0.50: fails by the letter.** The optimum sits
  where the local shear time is T/27 (T/t_s 25-33 from T+ 80 to 1280): the self-similar optimum is a horizon of about
  27 local shear times, the Butler & Farrell (1993) / del Alamo & Jimenez (2006) picture, already published.
- **Molecular plus a uniform eddy viscosity (0.02 h u_tau):** the near-wall optima vanish; the optimum is an outer
  mode, w roughly constant (250-275 wall units) while y_c moves from 150 to 285. No log-layer length at all.
- **Why this kills I11, beyond the band:** the free-shear pass of the seed needed a horizon of about 1.7 peak-shear
  times (T = 0.25/S half-width times at S = 0.1, peak shear 0.68 per half-width time) and the similarity eddy
  viscosity on the disturbance. The wall needs no eddy viscosity on the disturbance and a horizon of about 27 local
  shear times to produce a self-similar length. One horizon constant and one operator cannot serve both, so the
  short-horizon statement is free-shear-only. That fails the charter goal (one law for wall and free flows).
- Kill item 2 (prior art; report `prior_art_reports/sheartime_rapid_distortion.md`) did not fire. My paper call:
  not Prandtl 1942 in substance. Prandtl's nu_T = chi b dU with one chi gives wake/jet 1.386/3.107 = 0.45 (below
  the 0.55-1.05 band), whereas the gain-threshold condition gave 0.85, so the two are different statements. The
  nearest published shear-time rule is realizable k-epsilon (Shih et al. 1994), per the report.
- Kill item 3 not run (item 1 fired).


- 2026-12-11: audition assigned; branch from origin/main 525d3cf; AUDITION.md written.
