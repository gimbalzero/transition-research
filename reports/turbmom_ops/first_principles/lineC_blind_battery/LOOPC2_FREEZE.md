# LOOPC2 freeze: the common model for the blind battery, and flow 1, irrotational transverse plane strain (HOM05)

Line C sandbox, 2026-12-13. Screen-grade: nothing here is a law, a result or scoreboard evidence. Written and pushed
before any solver for these flows exists and before any measured stress of these flows has been seen.
LOOPC3 to LOOPC7 (the other flows) use sections 1 to 5 of this file unchanged.

## 0. What has been seen (applies to LOOPC2 to LOOPC7)
- The AGARD AR-345 report text (pdftotext of the open copy on the database site): chapter-3 data sheets for HOM04 to
  HOM07, HOM10, HOM12, HOM14, HOM20, HOM21 (geometry paragraph), HOM22, HOM24, HOM25, HOM26. Text only; no figure.
  Qualitative statements read there: HOM05 "the growth of the transverse correlation coefficient is close to that
  in the transverse-shear flow"; HOM12 "rotation noticeably reduces the anisotropy produced by the strain"; HOM14
  "undulating variations of the anisotropy parameters"; HOM20 "the growth of the shear-stress correlation
  coefficient is very similar to that in flows with longitudinal shear"; HOM25 "streaky structures develop".
  Nominal inflow values (energy, anisotropy, dissipation) from the sheets, quoted below where used.
- The data files of HOM05, HOM12 (a, d), HOM14, HOM20, HOM24, HOM25, HOM26 with every digit replaced by `#` and every
  sign by `~` (`mask.py`, reproduced in `c_inputs.py`): headers, column layout, number of rows, and where a sign
  character is present (the shear stress `vw` carries a sign at every station of HOM05 and HOM14 and at all but one
  of HOM20). No numerical value of any stress.
- From memory, not from these files: homogeneous shear at long time has `b11` near 0.2 and `-uv/q^2` near 0.15;
  high-shear DNS is streakier than that; plane strain and contractions were classic failures and successes of
  rapid-distortion theory. No number of the ONERA flows (HOM05, 12, 14, 20) or of HOM26 is remembered.
- Expectation written down before computing: in the ONERA flows the eddy turnover is roughly ten times faster than
  the mean strain (`2 eps/q^2` about 50 to 60 per second against `D` of 16 to 48), so the eddy-tied rate below will
  keep the turbulence close to isotropic; if the measured anisotropy is of shear-flow size, that rule fails by
  returning to isotropy too fast. This is an expectation, not a result.

## 1. Model (exact part; unchanged from LOOP4/LOOP11/LOOP12, written for a general mean gradient)
Mean velocity gradient `A_ij = dU_i/dx_j(t)`, uniform in space, in the laboratory (inertial) frame. Exact, from the
linearised inviscid equations for one Fourier mode:

    dk/dt = -A^T k ,      du/dt = B u ,   B_ij = -A_ij + 2 k_i k_l A_lj / k^2

(the second term of `B` is the pressure, fixed by `k.u = 0`). The mode's covariance obeys `dC/dt = B C + C B^T`.
Only the direction of `k` enters. For `A_xy = S` this is the operator of `fp9_curved_predict.operator` with
`omega = 0`. Mean rotation is part of `A`; no Coriolis term is needed in the inertial frame.

## 2. Closure (unchanged): replacement
A mode with direction `n = k/|k|` is replaced by an isotropic one at the rate

    h(n) = 3 sigma0(t) (n.R.n)/q^2 ,

`R` the model's own stress tensor; the replaced energy is re-injected isotropically. Viscous dissipation is assumed
to remove energy from every mode at the same relative rate, so it does not change stress ratios (inherited from
LOOP2); the model therefore predicts ratios `R_ij/q^2` only, not the energy.

## 3. The absolute rate `sigma0` (this is where the flows differ, and where the extra assumption is)
- **Rule S (LOOP12 as it stands; defined only when the mean flow is a shear `S`):** `sigma0 = s S`, `s = 0.45`.
  In LOOP12 `S` was constant and the eddies had been in that shear for a long time.
- **Rule E (extra assumption, stated plainly):** the rate belongs to the eddies (the LOOP11 reading), so for
  turbulence that has not been formed by the shear it must be set by the turbulence's own time scale:
  `sigma0 = a 2 eps/q^2`. The number `a` is not derived. It is fixed once by requiring Rule E to equal Rule S in the
  long-time straight-shear state: `a = s / (2 eps/(S q^2)) = 0.45 / (2 x 0.0886) = 2.540`, with
  `eps/(S q^2) = 0.0886` the measured value already borrowed in LOOP5 and LOOP7 (Rogers & Moin). `eps(t)` and
  `q^2(t)` along each flow are **measured inputs** (the model has no dissipation equation); they are read from the
  data files by `c_inputs.py`, which exports times, `q^2`, `eps` and mean-flow columns only, never a stress
  component. So under Rule E the prediction is: the stress ratios, given the mean-gradient history and the
  eddy-turnover history.
- Borrowed constants in total: `s = 0.45` (LOOP4, maximum growth on straight shear), `0.0886` (measured). Nothing is
  fitted to any flow of the battery, and nothing will be changed after a data file is opened.
- Which rule is scored: for flows that start from grid or isotropic turbulence (LOOPC2 to LOOPC6) **Rule E is the
  primary verdict**. Where the mean flow is a shear (LOOPC3, LOOPC6) Rule S is also frozen, scored by the same
  criterion and reported as a second verdict. LOOPC7 (shear with a long shear history, then strained) uses the
  carried rate of LOOP11/LOOP12.

## 4. Numerical method and self-checks (frozen)
Population of modes as in `fp15` but for general `A`, written anew in `c_model.py`: 17 x 34 directions
(Gauss-Legendre by uniform), a cohort born each step with the energy removed in that step, cohorts dropped below
1e-6 of the newest, fourth-order Runge-Kutta, wave vectors renormalised each step. Step: `dt` with
`dt max(|A|, 3 sigma0) <= 0.05`. Refined run: 24 x 48 directions and half the step.
Self-checks, each must pass:
- K4a. Straight shear, Rule S, total shear 40 from isotropy: (0.511, 0.182, 0.306, 0.127) within 2%.
- K4b. No replacement, isotropic start, small total strain 0.01: `d b_ij / dt = -(4/15) S_ij` (the exact
  rapid-distortion limit) within 1% for plane strain, axisymmetric strain and shear.
- K4c. Total shear 2 from isotropy under Rule S agrees with `fp15_curved_transient.Population` (imported, same
  directions and step) to 1e-6.

## 5. Scoring (common to LOOPC2 to LOOPC7)
For a quantity `Q` (a stress ratio) at a station, the error is `|Q_model - Q_meas| / max(|Q_meas|, 0.133)`
(so 15% corresponds to 0.02 absolute for small quantities, as in LOOP6).
- K1. For every scored quantity the mean error over the scored stations is at most 15% (the LOOP12 tolerance).
- K2. For every response quantity named for the flow, the measured change from the first to the last station is
  reproduced in sign and within a factor between 0.5 and 2. If the measured change is below 0.01 in absolute value,
  the model's change must be below 0.02.
- K3. The refined run changes every scored model value by less than 2% (same error measure).
- K4. The self-checks pass.
PASS only if K1 to K4 all hold. Printed and not scored: the "no response" reference (the initial state held fixed),
so that a pass on quantities that barely move can be recognised as empty.

## 6. Flow 1: HOM05, grid turbulence with transverse plane strain (Leuchter & Benoit 1991; Leuchter 1993)
Irrotational. `dU2/dx3 = dU3/dx2 = D`, `D = 15.8 /s`, all other gradients zero (laboratory axes; principal axes at
45 degrees; principal rates `+D`, `-D`; aspect ratio 8 at `Dt = 1.04` confirms that `D` is the principal rate).
`U = 10 m/s`, 13 stations, `t = x/U` with `U` from the file.
- Initial state (assumption I1, used for all ONERA flows): axisymmetric about the duct axis with the nominal
  anisotropy from the data sheet, here `(u^2 - (v^2 + w^2)/2)/q^2 = 0.155`, built by applying an exact rapid
  axisymmetric strain to the isotropic population until that value is reached. Printed, not scored: isotropic start.
- Rate: Rule E with the file's `eps` and `q^2 = u^2 + v^2 + w^2` (the script adds the three columns). The data
  sheet says the file's `eps` was evaluated as `-D vw - (U/2) dq^2/dx`, but the production of this flow is
  `-2 D vw`. Frozen rule: `c_inputs.py` recomputes both forms by finite differences; if the file's `eps` is closer
  (root mean square over stations) to the form with `-D vw`, the input is `eps_file - D vw`; otherwise `eps_file`.
  The script reports only which branch was taken. Nominal sheet values: `q^2/2 = 0.283`, `eps = 17.5`, so
  `sigma0` is about `2.54 x 62 = 157 /s`, ten times `D`.
- Scored (stations 2 to 13): `u^2/q^2`, `v^2/q^2`, `w^2/q^2`, `vw/q^2` in laboratory axes.
- Response quantities (K2): `vw/q^2` and `u^2/q^2`.
- Rule S: not defined (no shear).
