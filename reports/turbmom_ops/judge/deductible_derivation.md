JUDGE REPORT  mode=DERIVATION  item="the deductible, form F3g"  commit=c02e38f5
VERDICT: UNSOUND
F3g doesn't follow from its core, its count of choices is incomplete, and it breaks exact or hard requirements (wall behaviour at zero wall stress; one rule for all flows). Its low-Reynolds floor contradicts published simulations. The core is neither shown nor refuted.

Judge: Benedikt. "Card" = `reports/turbmom_ops/ideas/round_2/cards/the_deductible_v2.md`. "Mine" = my own code (closed-form channel, Gauss quadrature for the pipe, adaptive grid on the plate). Every channel and pipe solve went through `starter.solve` and the row guard. All numbers are screen-grade.

## Findings, most serious first

1. **decides. At zero wall stress the law breaks an exact wall condition (R7).** The length carries the wall's friction velocity as its unit, and so does the build-up factor. For tau = u_tau^2 + P y at fixed y, as u_tau -> 0, the length grows as u_tau^(-1/4) and the shear goes to 0. In units of P and nu, S/tau (mine):

   | u_tau | y = 0.3 | y = 1 | y = 5 | y = 50 |
   |---|---|---|---|---|
   | 1 | 0.999 | 0.957 | 0.219 | 8.5e-4 |
   | 1e-4 | 0.980 | 0.458 | 0.025 | 1.4e-4 |
   | 1e-8 | 0.50 | 0.060 | 0.0025 | 1.4e-5 |

   In the limit turbulence carries the whole stress down to the wall. No-slip and continuity demand -uv falling at least as y^3, so S/tau -> 1 there. Line W3 was held only because "zero counts as finite". The card admits the lost far field (section 4), but not the lost viscous sublayer.

2. **decides. The form gives up the core it is meant to express.** The core says the share viscosity keeps depends on lot size. In F3g, S/tau = 2/(1 + sqrt(1 + 4 l^2 tau)), so equal lots at different stress keep different shares. The stress enters twice, once through v and once through the balance. The card concedes this (under "Forms and their fate"). The form that keeps the core, F3e, was replaced after its rise came out short.

3. **decides. The floor as written is refuted, and it isn't derived.**
   - Refuted: see Q1.
   - Not derived: the card's own literal condition (one deductible) gives h0 near 9 and the wrong sign (-0.068 at channel 109). The threshold A corresponds to Theta = 8.1 deductibles at constant stress (mine).
   - The retention curve already lets viscosity keep small lots gradually. Cutting them off as well is a second, separate assumption.

4. **decides. In a channel the "average over births above" is a stress read at one edge.** With tau_e = 1 - M/H the claimed formula is identically v^2 = tau_e/(2 - tau_e) (symbolic check). Every channel result, seen or unseen, is therefore blind to the heavy tail of births, which is the idea's distinguishing part. Only non-linear stress profiles, or the pipe's added area factor, can see it. The only such flat-wall data used are the two plates.

5. **decides. On the plates the idea's own term supplies the miss.** Rise of S, y+ 10 to 40 (mine; data by straight lines):

   | | plate 252 | plate 359 |
   |---|---|---|
   | data | -0.008 | -0.021 |
   | F3g as in the law block | +0.034 | +0.018 |
   | same edge function, tau_e/(2 - tau_e), no births further out | +0.020 | +0.010 |
   | sqrt(edge stress) | +0.001 | -0.001 |
   | idea switched off (v = 1) | -0.019 | -0.012 |

   With the idea off, both plates are inside the lines' 0.017. With it on, they miss by about 0.04. The channel needs the opposite: with v = 1 its rise is -0.145 (card).

6. **decides. The count of numbers and choices is incomplete.** See C1.

7. **limits. The law's text has a fork on the plate.** The law block weights the numerator with n g tau. Section 2 of the card derives n g (tau/g) = n tau and calls it "the rule above". The script does the second; both examiners coded the first and called the script wrong. The upper limit (H or 2H) is a second fork. Rises: +0.034/+0.018 against +0.030/+0.017. No state changes.

8. **limits. g is a per-flow switch as written:** "1 in channel and pipe", Klebanoff's curve on a plate. R4 forbids that. The area factor could be geometry; its power can't, being read from pipe 181.

9. **limits. Friction on the plate fails.** U+ at the edge is 7.7% and 9.3% low, which is about 17% and 22% too much friction. No line of the round covers this. The intermittency rule made it worse (without it: 19.70/20.45 against data 20.26/21.44).

10. **limits. Near the floor the law isn't single-valued.** At bulk numbers U_b h/nu of about 1220 to 1235 there are two turbulent states (Re_b is 1234.7, 1220.4, 1228.7 at Re_tau 81.6, 82.5, 84). A laminar state also exists for every Re_b up to about 2220.

11. **limits. The predictions aren't of the required kind.** The E3 uncertainties (0.015, 0.02) aren't traced to any assumption, and no target exists. The onset number was written with a remembered contrary fact beside it.

12. **limits. Constant-stress shape.** l/(0.41 y) is 0.87, 0.93, 0.97 at y+ 60, 80, 100. The measured length is 5 to 8% above kappa y there (condition 15; reference kappa 0.401). The card says it has no maximum.

13. **minor.** Correct as claimed: the retention curve is that of a Pareto (Lomax) distribution; index 5/2 follows from -uv ~ y^3 given Theta ~ y^2 (y^3 itself is only the lower bound); h0 values; E1, E2, E3 (+0.023, +1.31, mean +0.051); the friction table for channel 109, 150 and 5186 and the four pipes.

## Claims

**C1. NOT UPHELD.** The equations are consistent with the core plus many choices; they don't follow from it, and one contradicts it (finding 2). Missing from "Honest count":
 a. lot size is distance y times speed, although lots are said to come from h;
 b. lot speed at birth is sqrt(tau(h));
 c. the Pareto family itself: the exponential was dropped after sight for uneven shortening (first card, F3c);
 d. one curve evaluated at the root-mean-square speed, instead of averaging the kept share over the births;
 e. births counted only up to H. The first card's normalisation gave v = 1 - M/H; the second gives sqrt((1 - M/H)/(1 + M/H)). The change isn't mentioned;
 f. build-up in wall units, kept after lot units (F3f) doubled the channel's rise: after sight;
 g. the length in the wall's friction velocity, kept although the local unit gives the far field, because that halves the channel's shortening: after sight;
 h. every height below h0 shares the births above h0, and the flow is laminar if there is no h0;
 i. the plate's weighting and upper limit.
 *Correct part:* A is the only fitted constant, and what the count does list is labelled honestly.

**C2. UPHELD.** Both statements are exact consequences of the equations: max h sqrt(1 - h/H) = 2H/(3 sqrt 3), so the onset is 81.6 for A = 31.4. The first needs choice (e). This is a property of the law, not a fact about channels.

**C3. UPHELD WITH LIMITS.** Both examiners find no dead condition. I reproduce the pipes: +2.19, -0.47, -0.39, +0.62%. All W1, W2, W4 conditions had been looked at, and W6 can only kill, so nothing held is evidence. Limits:
 - W6 was a real chance to die on three unseen channels, so "not confirmed" is more exact than "not tested".
 - W4 on both plates and W6 at 298 and 396 are undecided, not held.
 - The card's own kill list is met twice: the floor's line (Q1), and F3g's "a plate, as now".

**C4. UPHELD WITH LIMITS.** As a functional it differs: E3 gives +0.051 against +0.020 for the same edge function without births further out, and E1 +0.023 against -0.003. But in every channel it is an edge law (finding 4), with the archive's own edge condition and a different function of the edge stress. Where the difference can be compared with data, on the plates, it counts against the new content.

**C5. NOT UPHELD.** Findings 1, 2, 3, 5 and 8 each prevent it. It has no unit valid at zero wall stress, no derived floor and no working plate. No blind prediction with data behind it is on offer.

## Questions

**Q1. Yes, the kill line is met.** Taken from the prior-art report (I didn't open the papers):
 - Tsukahara et al. keep turbulence at Re_tau >= 64 in a box 25.6 x 2 x 12.8 half heights.
 - Shimizu & Manneville, mostly 500h x 2h x 250h, find bands down to Re about 700. Their force balance gives Re_tau = sqrt(2 Re) = 37 (conversion checked).

 Intermittency doesn't rescue the floor. A mean-flow law can't be asked for the bands or for the flow inside a patch. It can be asked for the long-time plane average, which obeys S + (-uv) = tau with -uv above zero while bands persist. F3g says -uv = 0 and laminar friction. Uniform turbulence ends near Re_tau 88 (Re 3900), close to 82, but the card doesn't claim that reading and laminar flow below 82 would still be wrong.
 **What dies:** the floor as written, and so F3g as a law for all Reynolds numbers. Above 82 its equations are untouched by this. The core doesn't die. Lowering the threshold isn't free: for an onset at 64 the rise at channel 109 falls from +0.150 to +0.086 (data +0.144) and at pipe 181 from +0.115 to +0.080 (data +0.116), constant not reset. Both examiners find channel 109 and pipe 181 dead with the threshold divided by 1.5 (onset 54).

**Q2. All three are choices.** The core's own floor is one deductible, and that fails. The core allows a spreading power from 0 to 1; 1/4 was read from pipe 181. Reading the curve as a length contradicts the core at varying stress. Count: 1 fitted constant, about 10 declared assumptions or after-sight choices, and about 9 undeclared ones: some 20, against 12 line conditions (8 held, 4 undecided), after about 600 comparisons by the author's estimate. Not all are free numbers, but the agreement carries no weight as confirmation. The outcome hangs on one of them: moving the threshold by 1.5 either way kills conditions.

**Q3. The low-Reynolds effect has the wrong dependence on Reynolds number.** Friction errors in channels: +0.4 (109), -1.6 (150), -2.2 (298), -1.8 (396), -0.8 (643), 0 (5186, set). The law is right at 109, where its floor makes it steepen, then has too little friction and recovers slowly. The pipes' shear agrees: the rise is too large by 0.023, 0.021, 0.014 at 361, 550, 1000. The cause is structural: the effect goes as 1/Re_tau or slower in the limit (apparent 1.06 to 1.12), while the pipes ask for about 1.45. Limit of this reading: each miss is within or near the 2% limit, 298 has one source, and the 5186 target alone moves each by 0.6 points. It is a consistent pattern, not a refutation. The swing of 2.6 points between 109 and 298 is within one database, so a common offset doesn't remove it.

**Q4. They speak against it, short of deciding.** In plate 252 the stress is 0.96 of the wall's at h0, 0.73 at y+ 100 and 0.49 at 150, yet the near-wall length doesn't shorten. The law predicts that it does and misses by about 0.04 in ln S on both plates: above the simulations' scatter of 0.017, below the lines' dead limit of 0.051. The edge stress alone, or no idea at all, does better (finding 5). So the heavy tail of births from far out has no support, and its only flat-wall data count against it. "Something a little above sets the length" isn't excluded. The plate's edge friction also fails, but that mixes in the missing wake and can't be charged to the central statement.

**Q5.**
 - *Falling sharply:* no turbulent answer when h sqrt(tau) stays below A everywhere. For a linear fall this means a wall slope steeper than 1/82 in wall units; E2 is laminar (maximum 26.9). Accelerated layers are benchmark flows, so I didn't evaluate them.
 - *Rising sharply:* yes. The length grows, the right sign, size unchecked.
 - *Zero wall stress:* no valid answer; R7 fails (finding 1), and the length has no scale from the flow there (R3).
 - *Unequal walls:* undefined. The card counts births out to where the stress changes sign. It doesn't say which wall's friction velocity or distance applies in between, or where births end if the sign never changes. R10 is open.
 - *R4* fails through g and the false laminar range. R11 is not met, which isn't held against a 1-D law. Plane Couette flow without a fall is reproduced (v = 1), but was known beforehand.

**Q6. For F3g nothing more is needed:** the zero-wall-stress limit on paper and the card's own floor line decide it now. For the core, the smallest deciding step is the one the first card names: -uv events at y+ 10 to 40 sorted by size and by height of origin, at low and high Re_tau. **No such data are on file.** Data nobody has shown to the idea, as far as files show:
 - channel 4180, and friction of channel 2000 and pipe 495: all benchmark conditions, and at high Reynolds number the effect is too small to decide;
 - plates above Re_theta 1000 other than those in the data pack: on file, but the expected effect (about 0.013 at Re_tau 500, scaled as 1/Re_tau) is below the scatter;
 - Tsukahara's channels at 64 and 80: the law's answer there is laminar, already contradicted;
 - published channels with a height-dependent force: figures only, closed until a signed line exists, and the grower "vaguely" remembers such results. They can test whether stress sets the length, not the births;
 - E3: no simulation exists.

 So there is no unseen data on file that could decide the core.

## Core and form
**Form F3g: dead as a candidate law**, by the exact limit at zero wall stress and by its floor. This kills these equations only.
**Core: open, unsupported.** "Viscosity keeps the first part of every momentum transfer, so transfer size matters" has not been tested: F3g no longer expresses it, and no event data exist. Its second half, that size is set by the stress much further out, has weak evidence against it from the plates.

WHAT THE RESULT MAY CLAIM: the wording below.
WHAT IT MAY NOT CLAIM: derived; predicted; blind; confirmed by low-Re channels or pipes; a derived floor or onset; a solved pipe-channel difference; support for births far from the wall; validity at zero wall stress, below Re_tau 82, on plates or between unequal walls; that the core is dead.

NOT CHECKED
 - Channel friction errors at 109, 150, 298, 396, 643: the data are reserved. I rely on two examiners whose codes agree within about 0.005 points.
 - The papers behind Q1, beyond the prior-art report.
 - The card's script as a whole: it has no log and needs an older commit. I reproduced its main numbers with my own code instead.
 - The constant wasn't reset for the lowered threshold; the examiners' resets move A by less than 0.4% for larger changes.
 - Standard models on these flows: no baseline is shown on the card but a control without low-Re physics.
 - Thin cylinders, jets, homogeneous flows: the card gives no law or no number.

EXPOSURES
 - The round's lines aren't in this commit's tree; I read the examiners' copies from git history at 244d392.
 - One of my solves (channel 150, threshold x 1.5) was stopped by the guard after it ran, 1.07% from an annular row; not used.
 - A search of `papers.md` and a directory listing printed the name and citation of the closed injection/suction data, no content. No scores, runs or sealed files were opened. Nothing in the worktree was changed.

## Exact wording that may be used about this law
> "The deductible, form F3g, is a screen-grade mixing-length law for the smooth wall layer with one fitted constant and about twenty further assumptions and choices, several made after seeing the data. Two examiners found no dead condition on the round's lines; nothing it held is evidence, because those flows had been looked at or the line could only kill. The judge found the derivation UNSOUND. The equations don't follow from the stated idea. At zero wall stress they lose the viscous sublayer. Their floor makes every channel below Re_tau 82 laminar, while published simulations in large boxes keep turbulence, partly intermittent, well below that. In a plane channel the law is the same as one that reads the stress at a single edge height; on the flat plate, where the two differ, the added content makes the agreement worse. Form F3g is closed as a candidate. The idea behind it, that viscosity keeps the first part of every momentum transfer so that the size of transfers matters, is neither supported nor refuted; no data on file can decide it."
