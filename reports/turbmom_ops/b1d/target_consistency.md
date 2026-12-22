# Can the 1-D targets all be met at once?

**No.** One scored case, the Corenflos Couette-type flow (2 rows), cannot be met together with the Couette rows.
Corenflos' friction velocities also disagree with KKH and, for four rows, with their own source by more than the 1%
limit (stress balance: 3.9, 1.1, 5.6 and 2.4%). Superpipe and the pipe simulations miss narrowly. No target, limit or row was changed: that is the owner's
decision. A draft of what could change: [amendment_draft_targets.md](amendment_draft_targets.md).

Corrected after the [judge's audit](../judge/b1d_target_consistency_audit.md) (upheld with limits). Everything marked
"after the audit" was not in the committed criteria, which are unchanged.

Script and log: `validation/turbmom_b1d_target_consistency.py` / `.log` (a few seconds). Criteria, committed first:
[target_consistency_criteria.md](target_consistency_criteria.md). Data only; no model was run or read.

**Seen beforehand:** no version-1 score, run1 file, run-1 judge report or F4 data. I had seen screen errors of one
published stress model on rotating-channel, curved-channel, rotating-pipe and Couette flows at Reynolds numbers that are
not the rows'.

**Seen later (disclosure):** while putting the amendment into force, after the limits had been fixed by ruling, a commit
title in the git log showed me run 1's wall-bounded pass counts for S-A and k-omega. No limit, row or choice was changed
afterwards on account of them. The coordinator's record: this changes nothing.

**Since then:** the limits and the two set-aside rows are in force as the second edition (SPEC section 12). The verdicts
below are against the first edition's limits (`edition1/`).

## Verdicts
g is the gap in units of the limits (above 1: the limits do not overlap).

| Rows | Compared with | g | Verdict |
|---|---|---|---|
| Corenflos Couette-type, both walls (Re_tau 114.8) | Couette rows' law at the same U_c h/nu (142 to 145) | 16.7 | **contradictory** |
| Superpipe 6 with pipe DNS 6 (Re_tau 500 to 166 000) | one law, U_b+ | 1.13 to 1.24 | **contradictory, narrowly** |
| Couette, 6 rows alone | one law, two listed forms | 1.11 to 1.81 | **contradictory by the rule; I read it as marginal**, see below |
| Corenflos intermediate, fixed wall (139.6) | KKH carried to its flow rate and wall speed (149.4 to 149.6) | 4.7 | **contradictory** (after the audit; was "can't tell") |
| Corenflos Poiseuille-type, fixed wall (143.55) | the same (153.2 to 153.6) | 3.6 (KKH's limit there is CP2's 0.91%) | **contradictory** (after the audit) |
| Corenflos Poiseuille-type, moving wall (82.17) | the same (77.2 to 79.9) | 0.5 | consistent, but KKH CP2's own limit there is 8.4% (after the audit) |
| channel 5; pipe DNS 6; Superpipe 6; open channel 6, each alone | one law | 0.14 to 0.70 | consistent |
| annulus ratio 0.99, both walls | channel rows' law | 0.65, 0.73 | consistent |
| rotating-channel source at Ro 0 | channel rows' law | 0.03, 0.12 | consistent |
| rotating-pipe source at N 0 | pipe DNS rows, same Re_b; pipe and Superpipe law | 0.00 to 0.66 | consistent |
| Cheng, 2 rows | CPQS at zero residual stress | 0.02, 0.83 | consistent |
| Nikuradse rough pipe 5; rough channel pair; mixing layers r 0 and 0.6 | fully rough law; log-law slope; each other | 0.00 to 0.48 | consistent |
| supersonic channel and pipe, 7 rows | incompressible rows through two transforms | 0.8 to 10 | can't tell, see below |
| curvature to 0 | committed bridge (a straight case) does not exist; after the audit, least curved case (R 40.5), mean of walls, 0.00423 against channel law 0.00424 | - | can't tell by the criteria; the replaced bridge agrees |
| KKH and Corenflos Poiseuille-type to Couette or channel; sink flow; transitional roughness; other free shear; rotation or annulus series among themselves | no bridge sharper than the difference | - | can't tell |

## Second gate: a pair the check missed
**Annulus, radius ratio 0.1.** Wang, Zhang & Zhao (2026) lie 5.6% (inner wall) and 5.2% (outer) above the row source
(Orlandi et al. 2025) interpolated to that ratio and carried to its Reynolds number, against 1% limits: **contradictory**.
The judge found it; it was not among the groups here. Checked: the quantity is C_f = 2 (Re_tau / Re_f)^2 with Re_f on the
half gap, so R_b = 2 Re_f; the group and solver differ from the row source's. Wang gives Re_tau to three digits
(about 0.5% on C_f) and has two Reynolds numbers at that ratio.

## Part A: Corenflos, the source against itself
Value of each route over the tabulated u_tau, minus 1. Rows' limit: 1%. The stress balance is shown with its range over
fit windows about the centre of the gap (after the audit).

| Row (wall, case) | Stress balance (source only) | Wall law, DNS control of the first pass | Wall law, KKH CP1 control (after the audit) |
|---|---|---|---|
| fixed, Poiseuille-type (143.55) | +3.9% (2.5 to 4.2) | +4.7% | +5.5% |
| fixed, intermediate (139.59) | -0.7% (-4.6 to +0.1) | +0.3% | +1.1% |
| fixed, Couette-type (114.84) | +1.1% (0.9 to 3.2) | +13.4% | - |
| moving, Poiseuille-type (82.17) | -5.6% (-7.2 to -5.6) | -14.2%: **half of it control error** | -6.9% |
| moving, Couette-type (114.84) | -2.4% (-9.0 to -2.4) | **no single u_tau fits** | - |

- **Poiseuille-type moving wall.** The stress changes sign about 32 wall units from this wall, so the Re_tau 180 channel
  was the wrong control; KKH CP1 has the matching stress profile. The 14.2% printed before is not a measured error.
- **Couette-type moving wall.** Inverted point by point against Couette DNS, u_tau is 9% below the table at y+ 7 and 27%
  above it at y+ 46. The 15.6% printed before is not a measured error. At the fixed wall the same inversion gives +7% at
  y+ 7 and +10 to +16% further out, and U+ <= y+ at the two points nearest that wall needs at least +11.7% and +9.2%
  (a 0.1 mm position error would move the first by about 10%, the judge's figure).
- **Half-gap fit windows** move the stress route much further (Couette-type fixed -20 to +7%).
- **Control of the wall-law route:** the same fit on DNS at the experiment's points is biased by up to 6% depending on
  the constants; that bias is divided out, and then the three sets of constants agree within 0.1 point. With points
  above y+ 30 only (2 to 4 points): Couette-type fixed +15%, moving +24%.
- **Control on the pure Poiseuille inflow** (not a row): the table's Re_tau 160.4 is 3% below the channel rows' law at its
  flow rate; its own stress balance gives u_tau +2 to +3% and its wall law +2 to +5%. So the source's friction velocities can
  be low by about that much even without a moving wall.
- **Why the stress balance agrees at the fixed wall:** the page says u_tau_f was taken from the <uv> profile, so that
  route is nearly the same measurement, not an independent one. How u_tau_m was obtained is not stated.
- **Couette-type:** the velocity profile at the **fixed** wall wants a friction velocity about 13% higher (at the moving
  wall no single value fits), and the Couette rows want 24 to 26% higher. The <uv> plateau wants the tabulated value. A
  low <uv> from the X-wire would explain this; that is my reading, not something these files show. Equal wall stresses
  would need Re_q 4950 where the table has 4800, and stations 4 and 5 are only 3.4 gaps apart, so their agreement is weak
  evidence of developed flow (the judge's points).
- **Developed?** The flow rate integrates to 1.00 (within 0.3%) at all five stations of all three cases except
  Couette-type station 5 (0.988). Station 5 differs from 4 by up to 2.4% of U_w (Poiseuille- and Couette-type), 1.0%
  (intermediate). The Couette-type centre velocity is 0.47 and 0.46 U_w at stations 4 and 5, where an antisymmetric
  Couette flow has 0.50. So: not exactly developed Couette flow, by a few per cent.
- **Three-dimensionality:** |W| up to 1.5% of U_q; |<uw>| up to 0.2 u_tau^2, where a two-dimensional flow has zero.
- **Transcription:** the committed case table equals the table on the case-036 page, and the five profile files equal
  the archive's number for number (the source's placeholder zeros are nan). Checked by hand, not by the script.

## The three other findings
- **Superpipe with pipe DNS.** Each set fits a smooth law by itself (0.14 to 0.70). Together the best law misses some
  row by 1.13 limits (also with an extra 1/Re^2 term). The misses alternate: DNS rows above the law, Superpipe rows below
  it, where their Reynolds numbers overlap (Re_tau 1800 to 12 000). It is 13% over, no more.
- **Plane Couette.** The two listed forms miss by 1.11 to 1.81 limits; without the row at Re_tau 1975 every form fits
  (0.70 to 0.92). Forms not listed beforehand fit all six: a quadratic in ln Re_tau at 0.82, four constants at 0.30.
  **The recorded verdict is the rule's: contradictory (g - u = 1.11).** My reading that it is marginal stands beside it;
  the judge agrees that in substance a conflict is not shown.
- **Supersonic.** The committed bridges (van Driest II, wall-viscosity Reynolds number) were replaced by the source's own
  transformed profiles, so **the committed test was not run**. The replacement, applied mechanically, gives contradictory
  for CH15A, CH3 and P15A; I report can't tell, because rows at Mach 1.5 and 3 are not a limit of incompressible rows.
- **Superpipe by local interpolation** (after the audit): interpolating one set to the other's Re_D, without a global
  law, the two differ by 2.9 to 4.0% in lambda (Superpipe 4af, 8f, 11f) and 1.4 to 2.0% in U_b+ (pipe rows from Re_tau
  1972 up).

## Departures from the committed criteria
The supersonic bridges are the source's van Driest and Trettel-Larsson profiles (not "wall-viscosity Reynolds number").
The straight-channel bridge for curvature does not exist and was replaced after the audit. The KKH comparison (carried in
flow rate and wall speed: Re_tau / Re_q^n as a function of Re_q / Re_w, n 0.875 and 0.92, linear and quadratic in the
ratio), the KKH controls, the fit windows, the point-by-point inversion, the local interpolation and the quadratic
Couette form were all added after the audit. The two overrides are stated where they occur. The criteria were committed
under four minutes before the first results, and git cannot show that nothing was computed earlier; the figure of 144
for the Couette-type case was known from the brief.

## Not checked
Corenflos' thesis (not held); hot-wire resolution and wall-position corrections; the uncertainty of the stations'
coordinates; KKH's own consistency beyond what SPEC section 5 already records.
