LIBRARIAN REPORT  commit=d99bcdb143071578c15c5c4539f7f68704c176dd  (branch claude/idea-round-1; Bea; batches 4 and 5)

Paths are under /home/user/transition-research/reports/turbmom_ops/ unless they start with `turbmom_results/`. "Same-round" means a card in `ideas/round_2/cards/`, which is screen-grade and unjudged. "Not found" refers to the searches listed at the end.

# BATCH 4 (the deductible)

## 1. A damping length or lot number from the total stress averaged over heights ABOVE the point
Not found before this round. Nearest tested forms:

| Form | Where the stress is read | Law | What came out |
|---|---|---|---|
| **S-DAMP-3** (`ideas/v2_low_re_damping.md` sections 8, 9, 15) | **one** height above: the edge y_e, the lowest d with d sqrt(tau)/nu = A | mixing length and damping | see below |
| **R81 F3** (`turbmom_results/R81.md`) | max(tau(y), tau at y+ = A) | damping | adverse branch only; says nothing about low-Re channel or pipe |
| **R80 C1, C2** (`turbmom_results/R80.md`) | max or mean of the stress **below** the point (0 to y) | length factor | neither met the line on all flows |

- **S-DAMP-3, pipe against channel.** The near-wall share of the bulk-velocity error was -2.3% at both channel 109 and pipe 181, from -7.3% and -5.5% under version 1.
- **S-DAMP-3, friction** (non-row flows): channel 109 -1.1%, channel 150 -2.8%, pipe 181 -1.3%, pipe 361 -3.2%.
- **S-DAMP-3, plate:** the line "at most 2 points too much fall" was met.
- **After one refit of A (S-DAMP-4).** Judged UPHELD WITH LIMITS that the form is finished as tested. The difficulty was thin inner cylinders (annular, words only). The answer also moved strongly with the chosen edge value 1.

Same-round forms that do average above:
- **The deductible's own F2b** (path above the point): rise +0.179 / +0.112 at channel 109 / 150, +0.184 / +0.084 at pipe 181 / 361, plate +0.05 / +0.02.
- **The book's F2** (weight exp(-(y'-y)/y_o) above y): at y_o = 70, channel 109 rises +0.34 and the plate +0.12.
- **An exact point from the deductible card:** with births 2y^2/h^3 and no floor, the birth average of a linear stress is tau(y)^2. In a channel that average is therefore a local law.

## 2. A smallest reach or fixed height of about 40 to 70; was the number derived?
I found no derived number.
- **Closest tested: S-DAMP-3.** Every height below y_e takes the stress and radius factor at y_e, which is "all share one value".
  - y_e is about 27 to 40 in a low-Re channel (prior-art arithmetic, with a slightly different exponent).
  - The value 1 in its definition was chosen after the data were seen, and A is fitted.
  - Its "no edge below Re_tau 65.5" follows from the form, not from a separate derivation of the height.
- **Published fixed edges** (`prior_art_reports/low_re_damping_before.md`; secondhand or partly read):
  - Cebeci 1970 reads the stress at y+ 11.8, an experimental value.
  - Nickels 2004 uses an implicit edge with critical Reynolds number about 12, empirical.
  - Kays 1971 reports Andersen's critical l sqrt(tau)/nu of about 33, evaluated at y+ = 2B+.
- **Near y+ 70:** Bi 2026 (arXiv:2612.06983, part read) finds the minimum of y dU/dy at y+ about 70 whatever the Re_tau. It is an observation, not a derivation.

## 3. A split of the stress by event size; event-size statistics of -uv
- **S = tau R(Theta) with heavy-tailed lot sizes:** not found before this round.
- **Relatives on record:**
  - Attached eddies of all sizes with their number set by the exact stress (I23). It is Perry & Marusic 1995 and gives no mean velocity.
  - Two bands of sizes (I19). The bands relaxed together on the Couette core.
  - `ideas/v2_p3_integral.md`: an integral over eddy sizes, on paper only. It stopped because the eddy shape is a whole function that nothing on the calibration list fixes.
  - `ideas/v2_ten_ideas_b.md` 18: heavy-tailed lifetimes. No law was tried.
- **Event-size statistics of -uv at low against high Re_tau:** none found in the `data/` READMEs.
  - `data/channel_spectra_shape` holds uv **cospectrum** shapes over wall-parallel wavenumber for plane channel Re_tau 550, 950 and 2000.
  - Those are not events, and none is as low as 109 to 181.

# BATCH 5 (the book)

## 4. A velocity or damping scale read at a fixed height, y+ 50 to 100
Not found before this round, in either an eddy viscosity or a mixing length.
- The nearest tested heights are lower: S-DAMP-3 and R81 F3 (question 1), about y+ 25 to 40.
- Johnson-King reads the maximum stress. In a channel or pipe that is the wall value, so nothing changes there.
- R47 B2 scales the length with the region's maximum stress. It was used for free flows.

## 5. One common factor on the EDDY VISCOSITY for low-Re channel and pipe
Only the same-round `the_book.md` section 3 has it. It is data with no model: ln of (-uv/S) over its channel 5186 value, y+ 10 to 40.

| flow | mean | min, max | 1/2 ln tau(70) |
|---|---|---|---|
| channel 109 | -0.530 | -0.610, -0.498 | -0.510 |
| channel 150 | -0.322 | -0.388, -0.297 | -0.313 |
| pipe 181 | -0.343 | -0.394, -0.324 | -0.244 |
| pipe 361 | -0.126 | -0.148, -0.117 | -0.108 |
| pipe 550 | -0.071 | -0.091, -0.065 | -0.068 |
| pipe 1000 | -0.031 | -0.044, -0.027 | -0.036 |
| plate 252 | -0.018 | -0.089, +0.011 | -0.082 |
| plate 359 | +0.012 | -0.017, +0.028 | -0.042 |

The card states that the height 70 and the power 1/2 were chosen by looking at these flows. The earlier judged work was on the length, not the eddy viscosity.

## 6. A body force or stress dip confined to a band of heights
- **None on file**, and no simulation held that could be used. Russo & Luchini 2016 (forced channel) is cited only, with no open copy.
- **Related, not a mean body force** (both from scout pages):
  - Jimenez & Pinelli 1999 alter the fluctuations above a height (cited from memory).
  - Kwon & Jimenez 2021 confine fluctuations to a band under constant stress (abstract only).
- **This round** proposes such a flow in `the_book.md` section 6 and `rest_places.md` section 8. Neither has data.

## 7. Surfaces of constant u
- Nothing before this round on area, spacing or sorted shear.
- **Same-round `the_book.md` section 2:** an identity for the integral of |grad u| on a surface, checked in total on two channel files (closure 0.0013 and 0.0016). The pressure takes 8% at Re_tau 109 and 11% at 150.
- **Related idea only:** Heisel et al. 2020, uniform momentum zones (abstract only).
- I found no held snapshots in the `data/` READMEs.

## 8. How much of the low-Re rise an eddy viscosity with a y/h length gives
Mean ln rise of the shear over y+ 10 to 40. All of these are same-round screens; I found no earlier measurement of this quantity.

| flow | data as the_book quotes it | Cess (kappa 0.416, damping 26) | Nikuradse + van Driest (A 23.19) |
|---|---|---|---|
| channel 109 | +0.145 | +0.124 | +0.079 |
| channel 150 | not solved | not solved | +0.063 |
| pipe 181 | +0.117 | +0.082 | +0.054 |
| pipe 361 | +0.031 | +0.042 | +0.028 |
| pipe 550 | +0.014 | +0.027 | not given |
| pipe 1000 | +0.003 | +0.014 | not given |
| plate 252 | -0.008 | +0.135 | not given |
| plate 359 | -0.021 | +0.097 | not given |

- Sources are `cards/the_book.md` (control C0) and `cards/power_ration.md` (F2n).
- **Friction on non-row flows:** Cess is -4.7% in bulk velocity at channel 109 and -4.9% at pipe 181. The Nikuradse form is 7% low at pipe 181.
- **The cards quote slightly different data rises.** Channel 109 appears as 0.140 and 0.145, and pipe 181 as 0.110 to 0.117. Compare like with like.
- Cess and Nikuradse were also run earlier in `turbmom_results/R01.md` for friction. Those errors are not quoted here. In words, both give too little mixing in Couette flow.

# Note on my first report (batch 3, question 5)
On D78: the judge ruled the derivation SOUND WITH LIMITS, and revision 1 followed that ruling. The assumption table still says "pending judge".

# Searches and limits
**Terms:**
- average or integral of stress above, from above, non-local stress or damping
- y+ 40 to 70 with fixed, floor, reach or edge; mesolayer; minimal channel or flow unit
- Pareto, heavy tail, size distribution, event size, attached eddy, pdf, quadrant
- Johnson-King, Nickels, velocity scale at a height, stress at the edge
- common factor on eddy viscosity, Cess, Reynolds-Tiederman, Nikuradse
- stress dip or band, confined forcing, opposing force
- constant-u surface, level set, sorted shear

**Not searched or not read:**
- Most of `turbmom_derivations.md`.
- Data files themselves (READMEs only).
- The web.
- R47 beyond the B2 line.

**Not opened:** score and run files, sealed or injection material, `b1d/*hst_*` pages, `ideas/wall_layer*`, `direction_two_walls.md`.

**Exposures:**
- A content search on "surfaces of constant u" printed a few lines of `ideas/round_2/chooser.md` and `ideas/round_2/seeds/invented_nothing.md`, which I was told not to open. I did not open those files or use the lines.
- Some search output showed friction errors from R01. None is repeated here.
