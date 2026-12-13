# Line B (wall): the hand-over model above a solid wall. Report (owner sandbox, 2026-12-13)

Screen-grade; not a law, a result or scoreboard evidence. Details: `NOTES_B.md`, the freezes, `fpB*.py/.log`.
Eight frozen tests: **two PASS (LOOPB3 at the edge, LOOPB6), six FAIL.** Nothing was fitted or changed after the
fact. **No Karman constant is quoted:** the only route found (LOOPB1) needs a spectrum-shape choice of order one.

## What was derived
1. **Exact (inviscid, uniform shear above an impermeable wall).** A Kelvin mode gets an image term
   `-vhat(t) exp(-K y)` in `v`, which forces wall-normal vorticity; closed form, checked to 6.5e-6. Known in parts
   (Hunt & Graham 1978). Eddies larger than the wall distance add `uu`, `ww` and no `vv`, `-uv` (inactive motion).
2. **The wall forces a statement about eddy size**: blocked stresses depend on `c` = wavenumber times height, and
   the direction-only model has no size.
3. **One rate per eddy (LOOPB7).** The renewal identity behind the linear-operator form needs one scalar rate per
   eddy: a replacement removes the whole eddy, foot included. Below an eddy `v ~ K y` and the shear `~ 1/y` lift it
   into `u` at a rate independent of `y`, so with the home rate the `u` foot is flat (a log footprint) and `w` gets
   nothing from lift-up.
4. **The log layer is local (LOOPB6).** The local operator is the same in Couette, channel, pipe and boundary layer,
   so flows can differ only through eddies of size `delta`, whose share falls toward the wall.

## The tests
| Test | What | Blind? | Verdict | Key numbers |
|---|---|---|---|---|
| B1 | one eddy size per height | no | FAIL | `ww/q^2` +40%; kappa 0.23 (outside 0.30-0.50) |
| B2 | all sizes, plane-wave foot, home rate | slopes yes | FAIL | slopes 5x (`uu`) and 11x (`ww`); ratio 1.03 vs 0.465 |
| B3 | wall-free `-uv/vv` = 0.698 in 16 DNS sets | yes | PASS, edge | worst 9.9% (limit 10%); 15 of 16 above |
| B4 | localised eddy, real profile, local rate | no | FAIL | ratio 1.07; `uu` slope -0.29 vs -0.91 |
| B5 | births from the quasi-normal nonlinear term | no | FAIL | straight shear `-uv/q^2` 0.039 vs 0.139; foot ratio 0.78 |
| B6 | flow differences vanish toward the wall | yes | PASS | inner spread 2.5% (limit 3%), outer 7.1% |
| B7 | one rate per eddy (home rate), real profile | c yes | FAIL | refinement 9% (limit 2%); ratio 0.52-0.58; slopes 2x |
| B8 | B3 bias from stress-free transported energy | c yes | FAIL | BL 1989 +4.5%, blind pipe -4.1% (limit 4%) |

**LOOPB1-B2** (one size; all sizes as plane waves). Blocking only moves energy from `v` to `w`; the log layer has
less `ww` and more `uu` than homogeneous shear. The plane-wave foot does not decay toward the wall and has `u = w`.
Broke: one size of order the wall distance; the inviscid plane-wave foot.

**LOOPB3** (blind). `-uv/vv` = 0.698 predicted from the committed LOOP4 state: pipe +2.3%, boundary layer +1.4%,
channel +6.9%, Couette +9.0%; Reynolds-number trend within limit. A pass at the edge with a one-sided bias; 0.70 is
near the classical value, so it shows the wall-free state is not contradicted, not that it is needed.

**LOOPB4** (localised eddy, Orr-Sommerfeld/Squire on the measured 5200 profile, local rate). The foot decays as `y`
(no log footprint) and has `ww = uu`. Broke: a damping that varies inside one eddy (see LOOPB7).

**LOOPB5** (births derived as the quasi-normal covariance of the nonlinear term). Births inherit the parents'
covariance; the foot ratio falls (1.01 to 0.78) but the straight-shear state loses its shear stress (-72%), and T4
(refinement picks `s*` 1.1, not 1.2) fails. The replay's independent evaluation on an anisotropic population agrees
with the code to 3.8e-4, so this is not a coding error. Broke: Q1-Q3 as combined here (quasi-normal births,
equal-sided triangles, the LOOP4 removal rate kept); not separated.

**LOOPB6** (blind). Inner sub-window (`y+ >= 100`, `y/delta <= 0.06`): 0.733 to 0.752 in all five flows; outer
(`0.10-0.15`): pipe 0.699, boundary layer 0.703, channel and open channel 0.734, Couette 0.751. The bias of LOOPB3 is
mostly the local state's own error (+6.6%, common to all flows), plus an outer effect that lowers pipes and
boundary layers.

**LOOPB7** (home rate). With the same isotropic births the ratio falls from 1.07 to 0.575 (refined 0.524) against
0.465, and the `uu` foot becomes nearly flat, as derived. But S3 fails (9% on refinement), so the verdict is FAIL in
every part. The diagnostic after the verdict shows `N` is not the cause; with more directions the ratio converges
to 0.486 (28x32; 1.4% from 20x24), 4.5% above the measured 0.465. A reading, not a pass. The slopes are now 2-2.4x too large (converged -2.14 and -1.04 vs -0.91 and -0.42), the opposite of LOOPB4. Blind
(B7-c): measured ratios pipe 6000 0.454, pipe 12000 0.376, channel 4200 0.661, open channel 6000 0.458; the model
is within 30% of three. Broke: the frozen direction grid; the strength of the foot (family normalisation `Z` and
the sharp top at `y_h = 0.5 delta`, unchanged here). Supported, not proven: the rate, not the birth shape, sets most
of the ratio.

**LOOPB8** (bias). Derived: the inner offset equals LOOP4's offset against measured homogeneous shear
(Tavoularis & Corrsin `-uv/vv` = 0.742), so it is a wall-free error. Closure Z2: energy brought by transport
(`P/eps < 1`) carries `vv` but no `-uv`, so `-uv/vv = 0.742 min(1, P/eps)`. Mean error halves against the constant
(1.9% vs 3.7%, B8-b PASS), but Sillero 1989 is +4.5% and the blind El Khoury pipe -4.1% (limit 4%). The
sub-windows contradict Z2: in the 1989 boundary layer the ratio is 0.733 where `P/eps` = 0.95 and 0.703 where it is
1.005. **Broke: Z2.** The outer drop is not set by local `P/eps`; still unexplained.

## Replays (independent subagents, reports verbatim)
- `REPLAY_REPORT.md` (B1, B2) and `REPLAY_REPORT_B3_B4.md`: logs byte-identical, freezes precede scripts and were
  not edited, coded criteria match. Remarks applied: LOOPB2 `c* = 3` ratio is 0.986; LOOPB3's `Re_tau` came from the
  rows, not the headers; "neither rate works" in LOOPB4 compared two different eddy models (LOOPB7 now compares
  them in one).
- `REPLAY_REPORT_B3_B6.md`: B3-B6 at 8b3f83c: all four logs byte-identical, freezes first and unedited, criteria
  match; remarks (T4 scanned `s` only near `s*`; Sillero 6500 was committed earlier by another line) are in the
  notes. B7, B8 not replayed.

## Limits
- One mean profile (channel 5200) for every eddy computation; isotropic births in B4 and B7; `c*` = 1.648 and
  `y_h = 0.5 delta` are order-one choices carried from the failed LOOPB1 chain; the rate numbers are LOOP2's.
- Measured slope ratios vary between flows and Reynolds numbers (0.38 to 0.66): a single model ratio may not exist.
- `I` carries an untraced factor of two (LOOP9). Prior art not checked for B5-B8.

## What I would do next
1. Freeze a new blind test of the home-rate ratio (about 0.49 converged, 28x32 directions) on flows not yet used for
   slopes (e.g. boundary layers, Couette), and derive the eddy family's top (Y3) so the slopes, 2.4x too large, are
   predicted rather than set by a sharp cut-off.
2. Births: keep the home rate and test the LOOP8 projected births (the obvious rival LOOPB5 named) in the same
   operator, only after (1) is converged.
3. Outer drop of `-uv/vv`: test the rival left by LOOPB8, the eddies of size `delta`, by computing the foot of the
   largest eddies of each flow's own mean profile (Couette has a sheared core, pipes and channels do not).
4. No Karman constant until eddy size is carried (LOOP13) and the spectrum is computed.
