# Our own simulation of homogeneous shear turbulence: code and validation

Code `src/turbmom/hst_dns.py`; tests `tests/test_turbmom_hst_dns.py`. No production run, no rotating statistics beyond
check 1, and no comparison with any model before the run plan is judged. Data from this code are named as ours.

## Method and why

Rogallo's sheared coordinates with remeshing, not Sekimoto et al.'s shear-periodic finite differences in y:
- every operator is diagonal in Fourier space, so the incompressibility projection and the **separate slow and rapid
  pressure solves are exact algebra**, and the rapid-distortion solution is reproduced mode by mode (check 1);
- it needs only `scipy.fft` (threaded); no y solver and no new package;
- its price: at each remeshing (every S t = Lx/Ly) the modes leaving the kept band are dropped. The solver books that
  loss per stress component, so the budgets still close and its size is a printed number.

Equations, frame and sign rules: the module's header. Pseudo-spectral u x omega, 2/3 rule, third-order Runge-Kutta, the
viscous term integrated exactly.

## Limits, written before any solver run

| check | quantity | limit |
|---|---|---|
| 1a rapid distortion, the solver against the independent theory on the same wavevectors (S t 0.5, 1, 2; Omega/S 0, 0.25, 0.5, -0.25) | every component of b and of rapid pressure-strain / k | 1e-6 |
| 1b the same against the continuum theory | b; rapid pressure-strain / k | 1e-3; 5e-3 (the lattice alone: up to 3.3e-4 and 2.2e-3, measured without the solver by `turbmom_hst_dns_rdt_theory.py`) |
| 1c nothing dropped at remeshing in these runs | dropped / k0 | 1e-12 |
| 2a the nonlinear term does no work (inviscid, no shear) | abs(sum N.u) / sum abs(N.u) | 1e-12 |
| 2b order in time of the field / of the energy error | three time steps | 3.0 +- 0.2 / at least 2.8 |
| 3 decaying isotropic turbulence, k_max eta >= 1.5 | energy balance k(0) - k(T) - int eps dt, over k(0) - k(T); largest abs(b) | 1e-3; 0.02 |
| 4a every stress budget at every sample (shear, with and without rotation, remeshing included) | residual over the largest of production and dissipation | 1e-10 |
| 4b every stress budget integrated in time | change of R_ij - int(terms) + dropped, over int abs(P_11) | 1e-3 |
| 5 one published stationary run (box A_xz 3, A_yz 2, Re_z 2000; database run 98), k_max eta >= 1.5, S t < 40 discarded, at least 400 shear times averaged | b11, b22, b33, b12, S k/eps, P/eps against the database record | within 2 sqrt(s_ours^2 + s_theirs^2); s_ours from blocks of 25 shear times; s_theirs = s_ours sqrt(T_ours / 450), 450 being that record's averaging time (the source gives no error) |

A missed limit is reported as missed; a limit is not changed after its run.

## Results of checks 1 to 4 (4 cores; the logs replay)

| check | result | limit |
|---|---|---|
| 1a against the theory on the same wavevectors, four rotation rates, two remeshings each | 1e-9 to 2e-9 | 1e-6 |
| 1b against the continuum: b; rapid pressure-strain / k | 2.1e-4 to 3.3e-4; 1.2e-3 to 2.2e-3 | 1e-3; 5e-3 |
| 1c dropped at remeshing | at most 2e-16 of k0 | 1e-12 |
| 2a nonlinear work | under 1e-12 | 1e-12 |
| 2b order: field; energy error | 2.98; 2.99 | 3.0 +- 0.2; >= 2.8 |
| 3 decay: energy balance; largest abs(b); k_max eta | 1.3e-4; 0.0115; 1.55 | 1e-3; 0.02; >= 1.5 |
| 4a budget residual at every sample | under 1e-10 | 1e-10 |
| 4b integrated closure | 5e-6 to 1.8e-4 | 1e-3 |

Logs: `validation/turbmom_hst_dns_rdt.log`, `turbmom_hst_dns_checks.log`. Check 5: below.

**Missed, first attempt at check 3** (not a valid trial, the check requiring k_max eta >= 1.5; replayed by
`validation/turbmom_hst_dns_decay_first.py` and its log): on 64^3, k_peak 4, energy 1.5 to t = 1, k_max eta was 1.06
(required 1.5) and abs(b) reached 0.042 (limit 0.02); the random initial field alone had 0.024, sampling of a few large
modes (six seeds: 0.014 to 0.026). The limits are unchanged; the second setup has more energy-containing modes
(k_peak 8) and is resolved.

The residual of 4a tests production, Coriolis and both pressure-strains against the solver's own right-hand side; the
dissipation tensor cancels there, and it is check 4b and check 3 that test it.

## Formulation, for a second code to compare with

- x stream, y gradient, z span; U = S y; fluctuation u. Frame rotation Omega about z; **the plan's R enters only through
  `omega_from_R`: Omega = -R S / 2** (R = 2 Omega / S in the sense Omega_3 = -R S / 2; R = -1: zero absolute vorticity).
  Checked: linear growth is faster at R = -0.5 than at 0, slower at R = +0.1 (test), and check 1 includes Omega / S =
  +0.5, the plan's R = -1.
- Pressure: rapid `lap p_r = -2 S dv/dx + 2 Omega (dv/dx - du/dy)` (the Coriolis force's pressure is rapid), slow
  `lap p_s = -d_i d_j (u_i u_j)`. Pi_ij = < p (d_j u_i + d_i u_j) >. eps_ij = 2 nu < d_k u_i d_k u_j >. k = < u_i u_i >/2,
  eps = eps_ii / 2, Re_lambda = 2k sqrt(5 / (3 nu eps)).
- **Ratios of means** everywhere: raw stresses and terms are sampled and averaged first (`hst_dns_run.means`).
- Sheared modes k(t) = (2 pi m / Lx, 2 pi (n - m tau) / Ly, 2 pi l / Lz), tau in [-1/2, 1/2), remeshed at tau = 1/2
  (every S t = Lx / Ly). Kept: abs(index) <= (M - 1) // 3 in each direction, in the moving frame.
- Time: Runge-Kutta of Spalart, Moser & Rogers, viscosity by exact integrating factor; dt from
  max(abs(u - (tau Lx/Ly) v)/dx + abs(v)/dy + abs(w)/dz) dt = 0.8, at most S dt = 0.05, clipped to hit a remeshing.
  The mean shear is not in the CFL number.

## Output per sample

Stresses, production, Coriolis term, rapid and slow pressure-strain, dissipation tensor, each budget's residual, what
remeshing has dropped (cumulative, **apart from dissipation**), k, eps, S k/eps, P/eps, Re_lambda, and the stress and
energy share of the modes with no x or y dependence (`R_line_*`, `line_share`), with their own dissipation tensor
(`eps_line_*`): u(z), v(z), w = 0 solve the full equations
exactly and grow at S sqrt(-R(1+R)) - nu (2 pi / Lz)^2 (Lz the full width) with no pressure-strain; the test reproduces
that rate to 1e-8 at R = -0.5.

**Pilot drift test** (plan section 5, commit `7003e27c`): printed as p and pass/fail only, for a record of exactly 300
shear times from the discard (to one shear time at the end); run a pilot with `--discard 100 --t-end 400`. Any other length
prints "not applicable".

**Sealed output.** The run driver (`tools/hst_dns_run.py`) prints only fluctuation levels, decorrelation times, the
largest budget residual, the remeshing loss rate over S k, the line modes' share and the run's size. Means of b and of
the pressure parts go to `*.means.sealed.json`, every sample to `*.sealed.csv`; checkpoints hold the series too. None of
these is opened before the plan allows it.

## Speed (4 cores of the development container; measured, not replayable: `tools/hst_dns_speed.py`)

Box 3 : 2 : 1, developed flow. (Until 2026-12-23 the last two column heads also gave Re_lambda, 31-36 and about 50, from
my R = 0 spin-ups: with k_max eta it gives b12, so it was taken out. Earlier commits still hold it.) k_max is the smallest of the three directions; the box is longest in x, so a grid with more
points in x than a cube resolves evenly. Machine-hours include a sample every 0.25 shear times (about 7 %). S dt at
Re_z 1000 was measured only on 96x96x48 (0.017); the others are scaled from the Re_z 2000 timings by the same factor.

| grid (dealiasing) | modes kept | s/step | S dt, Re_z 1000 / 2000 | machine-h per 100 S t, 1000 / 2000 | k_max eta, 1000 | 2000 |
|---|---|---|---|---|---|---|
| 96x96x48 | 63x63x31 | 0.12 | 0.017 / 0.013 | 0.22 / 0.29 | 1.2 | 0.60 |
| **144x96x48** | 95x63x31 | 0.18 | 0.015 / 0.011 | 0.36 / 0.47 | 1.7 | 0.87 |
| 128x128x64 | 85x85x43 | 0.29 | 0.013 / 0.010 | 0.68 / 0.88 | 1.6 | 0.81 |
| 144x144x72 | 95x95x47 | 0.39 | 0.011 / 0.009 | 1.0 / 1.3 | 1.8 | 0.90 |
| 160x160x80 | 107x107x53 | 0.46 | 0.010 / 0.008 | 1.3 / 1.7 | 2.0 | 1.0 |
| 240x160x80 | 159x107x53 | 0.69 | 0.009 / 0.007 | 2.3 / 3.0 | 3.0 | 1.5 |
| 384x192x96 | 255x127x63 | 2.1 | 0.0065 / 0.005 | 9.7 / 12.6 | 3.6 | 1.8 |

For 1500 shear times at Re_z 1000 on 144x96x48: about 5.5 machine-hours. The plan's "96x96x48" read as a dealiasing grid
gives k_max eta 1.2 (x is the coarse direction); if it means kept modes, that is the 144x144x72 row. Remeshing loss on
96x96x48 at Re_z 1000 (S t 10 to 32): at most 9e-6 S k per component (limit of the plan 0.002).

## Not done

The Brethouwer check of the split (limits to be committed first); no run at R = -1 beyond linear theory and the
line-mode test; a resume check on a long run (the test covers 60 steps with remeshing, state and samples bit-identical).


## Result of check 5 (2026-12-24): passed

S t 40 to 450 (410 shear times, 1618 samples, 16 blocks of 25), k_max eta 1.62, Re_lambda 45.3, against database run 98.

| quantity | ours | published | difference | limit |
|---|---|---|---|---|
| b11 | +0.1233 | +0.1214 | 0.0019 | 0.0095 |
| b22 | -0.0710 | -0.0697 | 0.0013 | 0.0074 |
| b33 | -0.0523 | -0.0517 | 0.0006 | 0.0066 |
| b12 | -0.1443 | -0.1456 | 0.0013 | 0.0025 |
| S k/eps | 3.4493 | 3.4310 | 0.0183 | 0.1036 |
| P/eps | 0.9957 | 0.9992 | 0.0035 | 0.0421 |

Script and log: `validation/turbmom_hst_dns_published.py`, `.log` (the script was in `tools/` when it was committed before the
run, and is unchanged). What this does not show: one grid and one box only, so grid convergence is not shown; the rapid and
slow pressure split has no published value here and is not checked by it; the run was at R = 0 only.

**The run.** Code `86599132`. Stopped and resumed from whole checkpoints many times (planned segments of 110 minutes, and one
stop at a usage limit); a first start with a wrong initial energy was dropped (`hst_run5_notes.md`). Run output:
`hst_run5_run.log`.

**Sealed.** `validation/turbmom_hst_dns_published.csv.gz` holds only the columns this check reads (t, four stresses, three
dissipation components). Every sample with the pressure parts is in `turbmom_hst_dns_published.sealed.csv.gz`, saved
unopened: do not open it before a plan allows it. The evaluation read the full sample file; it used and printed only the
columns above.

## Check 5: grid and cost, stated before the run

Grid 240x160x80 (3.07 M points; kept 159x107x53): the smallest tried that gives k_max eta >= 1.5 for a dissipation up to
0.0176 (S Lz)^2 S, which is 0.070 in the code's units (S = 1, Lz = 2); the published record has 0.0138 (0.055). Measured: 0.69 s per step,
S dt about 0.0068. Run to S t 450 (40 discarded, 410 averaged): about 66,000 steps, **13 to 15 machine-hours** on 4 cores.
Case: box (6, 4, 2), Re_z 2000, R = 0, initial random field (seed 1, k_peak 8, k = 0.19 in code units = 0.0475 (S Lz)^2), a sample every 0.25. A first start with four times that energy (a
units mistake) was dropped at S t 10.9 and is not compared (`hst_run5_notes.md`).
Evaluation: `validation/turbmom_hst_dns_published.py` (committed before the run; it implements the limit of the table above, against
database run 98).

## Check of the pressure split against Brethouwer (2005): limits, written before any run

A **weak check of the code** (rapidly sheared transients read from figures; no uncertainty stated by the author). No model
is compared; nothing is set from it. Data: `data/rotating_homogeneous_shear_brethouwer2005`, `shear.csv`, **series B**,
R = 0 and R = -1.

**Axes and sign.** His 1, 2, 3 are stream, **span, gradient**; ours x, y, z are stream, **gradient, span**: his 1 = our x,
his 2 = our z, his 3 = our y. So his b11, b33, b13 are our b11, b22, b12; his b22 is our b33; rapid and slow 11, 33, 13 are
our Pi_11, Pi_22, Pi_12 over S k. His R = 2 Omega / S is negative when anticyclonic, the plan's sense: the code's input is
`--R 0` and `--R -1` (Omega_3 = -R S / 2), R = -1 being zero absolute vorticity. Swapping two axes changes handedness; it
enters only through the rotation vector, which R's definition fixes. Start: rapid Pi_12 / (S k) = 0.4 exactly (isotropy).

**Times** S t = 2, 4, 6, 8. **Limit** for each quantity and rate: abs(ours - his B) <= the largest abs(A - B) of that
quantity and rate over all his times, plus 0.010 reading error. Our one realisation gets no allowance.

| quantity (his name) | b11 | b22 | b13 | rapid11 | rapid33 | rapid13 | slow11 | slow33 | slow13 |
|---|---|---|---|---|---|---|---|---|---|
| limit, R = 0 | 0.020 | 0.014 | 0.013 | 0.018 | 0.014 | 0.015 | 0.020 | 0.018 | 0.021 |
| limit, R = -1 | 0.013 | 0.016 | 0.011 | 0.014 | 0.012 | 0.013 | 0.012 | 0.017 | 0.010 |

His b33 has one series; it follows from the trace and is not tested by itself. **Not yet fixed:** the initial field
(spectrum, energy, viscosity, box, grid). It is to be taken from the paper (initial Re_lambda 32, S k/eps 18) and committed
before the run. A miss is reported as a miss.
