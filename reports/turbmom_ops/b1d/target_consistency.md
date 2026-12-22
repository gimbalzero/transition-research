# Can the 1-D targets all be met at once?

**No.** One scored case, the Corenflos Couette-type flow (2 rows), disagrees with the Couette rows and with its own
velocity profile by far more than its 1% limit. Two other Corenflos rows disagree with their own source. Two more groups
miss narrowly or depend on the law's form. No target, limit or row was changed: that is the owner's decision.

Script and log: `validation/turbmom_b1d_target_consistency.py` / `.log` (a few seconds). Criteria, committed first:
[target_consistency_criteria.md](target_consistency_criteria.md). Data only; no model was run or read.

**Seen beforehand:** no version-1 score, run1 file, run-1 judge report or F4 data. I had seen screen errors of one
published stress model on rotating-channel, curved-channel, rotating-pipe and Couette flows at Reynolds numbers that are
not the rows'.

## Verdicts
g is the gap in units of the limits (above 1: the limits do not overlap).

| Rows | Compared with | g | Verdict |
|---|---|---|---|
| Corenflos Couette-type, both walls (Re_tau 114.8) | Couette rows' law at the same U_c h/nu (142 to 145) | 16.7 | **contradictory** |
| Superpipe 6 with pipe DNS 6 (Re_tau 500 to 166 000) | one law, U_b+ | 1.13 to 1.24 | **contradictory, narrowly** |
| Couette, 6 rows alone | one law, two listed forms | 1.11 to 1.81 | **contradictory by the rule; I read it as marginal**, see below |
| Corenflos intermediate, fixed wall (139.6) | KKH CP3 row (154) and zero-friction Couette-Poiseuille DNS (148 to 151) | not formed | can't tell (added after computing) |
| channel 5; pipe DNS 6; Superpipe 6; open channel 6, each alone | one law | 0.14 to 0.70 | consistent |
| annulus ratio 0.99, both walls | channel rows' law | 0.65, 0.73 | consistent |
| rotating-channel source at Ro 0 | channel rows' law | 0.03, 0.12 | consistent |
| rotating-pipe source at N 0 | pipe DNS rows, same Re_b; pipe and Superpipe law | 0.00 to 0.66 | consistent |
| Cheng, 2 rows | CPQS at zero residual stress | 0.02, 0.83 | consistent |
| Nikuradse rough pipe 5; rough channel pair; mixing layers r 0 and 0.6 | fully rough law; log-law slope; each other | 0.00 to 0.48 | consistent |
| supersonic channel and pipe, 7 rows | incompressible rows through two transforms | 0.8 to 10 | can't tell, see below |
| curvature to 0 | the source has no straight case | - | can't tell |
| Couette-Poiseuille KKH and Corenflos Poiseuille-type to Couette or channel; sink flow; transitional roughness; other free shear; rotation or annulus series among themselves | no bridge sharper than the difference | - | can't tell |

## Part A: Corenflos, the source against itself
Value of each route over the tabulated u_tau, minus 1. Rows' limit: 1%.

| Row (wall, case) | Stress balance (source only) | Wall law, bias removed | With itself |
|---|---|---|---|
| fixed, Poiseuille-type (143.55) | +3.9% | +4.6 to +4.7% | **4.7%** |
| fixed, intermediate (139.59) | -0.7% | +0.3% | 0.7% |
| fixed, Couette-type (114.84) | +1.1% | +13.3 to +13.4% | **13.4%** |
| moving, Poiseuille-type (82.17) | -5.6% | -14.2 to -14.1% | **14.2%** |
| moving, Couette-type (114.84) | -2.4% | +15.4 to +15.6% | **15.6%** |

- **Control of the wall-law route:** the same fit on DNS at the experiment's points is biased by up to 6% depending on
  the constants; that bias is divided out, and then the three sets of constants agree within 0.1 point. With points
  above y+ 30 only (2 to 4 points): Couette-type fixed +15%, moving +24%.
- **Control on the pure Poiseuille inflow** (not a row): the table's Re_tau 160.4 is 3% below the channel rows' law at its
  flow rate; its own stress balance gives u_tau +2 to +3% and its wall law +2 to +5%. So the source's friction velocities can
  be low by about that much even without a moving wall.
- **Why the stress balance agrees at the fixed wall:** the page says u_tau_f was taken from the <uv> profile, so that
  route is nearly the same measurement, not an independent one. How u_tau_m was obtained is not stated.
- **Couette-type:** the velocity profile at both walls wants a friction velocity 13 to 25% higher, and the Couette rows
  want 24 to 26% higher. The <uv> plateau wants the tabulated value. A low <uv> from the X-wire would explain this; that
  is my reading, not something these files show.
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
  (0.70 to 0.92). A four-constant form, not listed beforehand, fits all six (0.30). So a smooth law exists; whether it is
  a believable one depends on how much curvature a Couette friction law may have between Re_tau 170 and 2000. **The rule
  says contradictory; I call it marginal. The judge should rule.**
- **Supersonic.** The rule applied mechanically gives contradictory for CH15A, CH3 and P15A. I do not report that: rows
  at Mach 1.5 and 3 are not a limit of incompressible rows, so a smooth dependence on Mach number fits all of them.

## Departures from the committed criteria
The supersonic bridges are the source's van Driest and Trettel-Larsson profiles (not "wall-viscosity Reynolds number").
The near-zero-moving-stress group was added after computing. The two overrides above are stated where they occur.

## Not checked
Corenflos' thesis (not held); hot-wire resolution and wall-position corrections; the uncertainty of the stations'
coordinates; KKH's own consistency beyond what SPEC section 5 already records.
