JUDGE REPORT  mode=DERIVATION and GATE  item=v2 P2 frame  commit=08e789b7

VERDICT
- **DERIVATION: SOUND WITH LIMITS** for the ring law, as an asymptotic result. The size and sign argument for condition 15 does **not** stand. With the page's own constants it gives the opposite sign.
- **GATE: GO WITH CONDITIONS.** Make the changes listed below, commit them, then run. No line's band has to move.

One-sentence reason: the ring algebra is right and the lines did not move. But the paper case for condition 15 uses another Cε1, line 15a can be passed by a shifted kappa alone, friction does not determine three constants, and the runner cannot start from a clean clone.

## FINDINGS

**1. decides (condition 15). The estimate uses Cε1 = 1.44, but the frame sets 1.53.**
- `turbmom_v2_p2_signs.py` line 70 has `C1: 1.44`; section 3 of the page says 1.53.
- I reran the script with only that number changed:

| | Cε1 1.44 (page) | Cε1 1.53 (frame) |
|---|---|---|
| l excess per unit energy excess | 1.82 | 1.01 |
| l/(κy) − 1 at y⁺ 60 / 80 / 100, y0 = 5 | +4.4 / +2.0 / +1.0% | −6.5 / −6.0 / −5.4% |
| the same, y0 = 15 | +2.6 / +0.7 / −0.0% | −5.3 / −5.1 / −4.7% |
| viscous ln y coefficient of e | −0.40 | +0.25 |

- "Has a form", "about 1.8 times", "right order on paper" and "+2.6 to +4.4%" therefore do not hold for this frame.
- The peak k⁺ of 5 is from memory. Status: a guess whose sign depends on Cε1.

**2. decides (line 15a). It can pass without the effect, and fail with it.**
- It divides by a fixed κ of 0.401, while line 10 lets the model's own κ run from 0.37 to 0.42.
- A model with κ 0.417 to 0.42 and no excess at all reads +4.0 to +4.7%, which passes.
- I recomputed the simulations: 6.6% and 5.8% at κ 0.401, as the page says.
- Against its own log layer (y⁺ 200 to y/h 0.1, same τ̂^0.639) the 5200 channel's excess is **9.1%**. Its κ from line 10's fit is 0.387.

**3. decides (the fit). Friction determines two constants, not three.**
- I computed the model's Jacobian of U_b⁺ with the runner's own `solve`. The flows were channel 700 and 7000 and pipe 300, 450 and 700, which no line uses. I read no data and ran no fit.
- Singular values are 62.8, 12.6 and 0.10. The smallest is 0.16% of the largest, below the page's 1% rule.
- C_L and A1 act almost in proportion. A 0.5% error in U_b⁺ would move A1 by about 470% and C_L by about 150%.
- So expect the fallback: σ_ε and C_L fitted, A1 held at 0.065.
- That 0.065 is not neutral. It was fitted on channel friction at Re_τ 180 to 4200 (`rsm_equations.md`), a range that contains benchmark rows.
- With two constants the problem is well posed: about 4% and 1% for the same data error.

**4. limits (ring law). It is right, but its range is far from Re_τ 181.**
- *Independent derivation.* With k and stress constant the ε equation becomes ∇²(ln ε) = Aε² (Liouville's equation). In a disk its regular solution gives l = κ(R² − r²)/(2R) = κy(1 − y/(2R)).
- That is exact at every y/R in this reduced problem and contains no constant. sympy residual: 0.
- The general factor −1/(2(2n − 1)) also comes back. The free modes are y^(2n) and y^(−1).
- *Consequence.* The large departures in the full model do not come from expanding the ring term. They come from what the reduction leaves out: falling stress, energy, wall and core.
- *Range, from the committed log:*

| y/R | 0.005 | 0.02 | 0.08 |
|---|---|---|---|
| slope (law: −0.50) | −0.451 | −0.372 | −0.230 |

- The lower end needs y⁺ of several hundred, not "above about 30". At Re_τ 20000 the slope is −0.59 at y⁺ 25, −0.37 at 50 and never settles near −½.
- Both ends together need Re_τ of order 10⁵. **At Re_τ 181 there is no such region.** Only the sign may be offered there, as a motive and not as a derived result.
- The near-wall offset of 14 to 18 over Re_τ is a different regime. A pass on 14a cannot be credited to the ring law.

**5. limits. Section 0 and section 2 contradict section 4a.**
- Section 0 still says "right sign and size". Section 2 still uses 6.2% against 2.1% to prefer n = 1 over n = 2. Section 4a says 6.2% is not a valid estimate.
- The size claim and the n = 1 choice both fall.

**6. limits. The selection rule is about a form of equation, not a variable.**
- It holds for gradient diffusion of z itself, with no gradient-squared, cross-diffusion or wall-distance term. Published length or viscosity equations often have such terms.
- For 0 < n < ½ the free mode y^(2n) outgrows the ring term, so the first-order sign is not the leading behaviour there. For n = −1 the sign (+1/6) is right.

**7. limits. Exact-limit check: the planned cases are missing from the page's table.**
- Section 4 announced Re_τ 20000 and 80000. Their slopes peak near −0.36 and −0.43 in the plateau.
- 1 000 000 and 4 000 000 were added, and only those are tabulated. The log has all four.
- The count is wrong too: four Re_τ, so 8 flows, not "three" and 6.

**8. limits (condition 16).** "No forcing by the outer scale" is a first-order estimate, not exact. Core modes of order (y/h)² remain. They are small at y⁺ 5 to 15.

**9. limits (line 9). It cannot fail.** The runner sums the residual of a conservative scheme, so any converged solution passes. It is a code check, not evidence for condition 9.

**10. limits. Outcomes left undefined.**
- "Stop" covers 14a, 14b and 15a only. A miss of F, 10, 16a or 16b has no stated consequence.
- "No second fit" conflicts with "the fit is then made again, once".
- The rule "a fifth of the line's width" has no meaning for 14b, and the runner does not evaluate it.

**11. limits (runner). It does not start from a clean clone.**
- `data()` stops with FileNotFoundError on `data/sources/avsarkisov2014/125.txt`. It fails even for `fit`, which needs committed data only.
- That import (`couette_low_re_length`) is never used in a line. The Kasagi files are also uncommitted, but lines 16b and L need them.

**12. minor (grids).** `stretch_for(Rt, n=n)` keeps the first cell at y⁺ 0.4 on both grids, so 200 to 400 cells does not refine the wall. I tested nested grids at channel 700 and pipe 300: ln l moves by at most 6e-4 and U_b⁺ by 1.6e-4. No verdict is at risk.

**13. minor (register).** SPEC section 9 wants each screen in `versions.md` before the next one. I found no P2 entry there.

**14. minor.**
- 16b's widths (0.08, 0.05) have no stated source.
- The fit bounds are in the runner but not on the page.
- `lines` accepts a constants file that was never committed.

## THE SIX QUESTIONS

1. **Ring result:** correct, asymptotic only (findings 4 to 7).
2. **Conditions 15 and 16:** 15 is a guess with an unsettled sign; 16 is a first-order estimate.
3. **The fit**
   - *Lawful:* yes. All five flows are smooth channel or pipe, and none is a row. Rows are channel 186, 547, 934, 2004, 4179 and pipe 496, 1132 and up.
   - *Objective:* fixed, and the runner matches it.
   - *Labels:* honest on the rotating linear theory behind g1* to g5 and on the unknown origin of C_μ, σ_k, C_T and C_η. Missing: where A1's 0.065 comes from.
   - *Lawful as version 2:* not with the published g's, which are informed by rotation. Provisional use is fine.
4. **The lines**
   - *Did they move?* No. Sections 3 and 4 are byte-identical at 448b308 and 08e789b. The ring script takes 6 s here, so the commit times are consistent.
   - *Page against runner:* 14a, 14b, 15a, 15b, 16a, 16b, 10, F and L compute what the page says.
   - *Line 14:* **not spoiled.** The hint (I get 8 to 10%) points at the upper edge, so it makes a miss likelier, and the fit has no term aimed at it. Reporting it as seen is enough. Keep 3 to 9%. It is a check, seen in the data and hinted in the model.
   - *Able to fail:* 14a, 15a, 16a and 16b yes; 9 no.
5. **What a pass may be called:** see MAY CLAIM.
6. **The pressure slot:** consistent with "fit once" only as two named sets, under change 6 below.

## CHANGES NEEDED BEFORE THE RUN

**Page**
1. Section 0, item 1: replace "with the right sign and size" by "with the right sign, asymptotically (y/R below about 0.005 and y⁺ of several hundred); no size follows at Re_τ 181". Delete "So ε and ω are in range" and the preference for n = 1 over n = 2. Replace "y⁺ above about 30".
2. Section 0, item 2, and the size paragraph: give both Cε1 values from finding 1 and write "the sign is open on paper".
3. Selection rule: add "for equations with gradient diffusion of z only, without gradient-squared, cross-diffusion or wall-distance terms".
4. Section 3: say that A1 is expected to be held, and that 0.065 is a published calibration on channel friction at Re_τ 180 to 4200. State the bounds, and that a constant ending on a bound counts as a failed fit.
5. Section 4:
   - Line 9 is a code check and does not count towards condition 9.
   - Any miss among F, 10, 14a, 14b, 15a, 16a and 16b means that P2 has not passed with this set.
   - Condition 15 counts as met only if 15a passes **and** the 5200 excess over the model's own log layer (y⁺ 200 to y/h 0.1, same τ̂ power) is positive. Print it beside the simulation's 9.1%. This is an added requirement; no band changes.
   - State the grid tolerance for 14b, and the source of 16b's widths or "chosen".
6. Slot rule, fixed now:
   - The present set is called provisional and is never scored.
   - After P1 delivers there is one refit with the same flows, objective, start, bounds and hold rule.
   - Every line is rerun once with unchanged bands, and both sets are reported.
   - P1's choice may not use P2's lines.
   - Say now whether a miss today closes P2 or waits for that refit.
7. Section 4a: add the 20000 and 80000 rows, and correct the count to four Re_τ and 8 flows.

**Runner**
8. Remove the unused Couette import, and let `fit` load the five committed flows only. Give sources and checksums for the two Kasagi files.
9. Print the own-log-layer excess, and an automatic grid verdict for each line.
10. Commit `turbmom_v2_p2_constants.json` between `fit` and `lines`.

**Register**
11. Enter the solves already made in `versions.md`.

## WHAT THE RESULT MAY CLAIM
- *Now:* "In a model with gradient diffusion of ε or ω, the pipe's geometry shortens the log-layer length by the factor 1 − y/(2R), asymptotically and without a constant. The published stress model approaches this at very high Re_τ."
- *After a pass:* "With one set fitted on five friction values, the published elliptic-blending form with provisional pressure constants is consistent with conditions 10, 14, 15 and 16 on data seen beforehand." It is a consistency check that lets the frame go on.

## WHAT IT MAY NOT CLAIM
- A prediction, a blind test or a confirmed derivation.
- That the ring term explains the 4 to 8% at Re_τ 181.
- That the frame explains the overshoot, if only 15a passes.
- Condition 9 on the strength of line 9.
- An advantage over standard models. None is shown on these lines, and any ε or ω model with such diffusion has the same ring law.
- Anything new: prior art was not searched.
- A version 2 result while the published pressure constants stand in.

## NOT CHECKED
- The lines and the fit were not run, as instructed. My Jacobian is at neighbouring flows, so the ratio on the five fitted flows may differ somewhat.
- The author's `dry` step was not replayed.
- 16b's simulation values were checked only against committed output (0.336 and 0.199), because the Kasagi files are not here.
- When commits were pushed, as opposed to made.
- Prior art, and the sources behind the published constants.
- *Exposure:* `version2_direction.md` and SPEC section 9 showed me summaries of standard-model and older scores. I used none. I opened no injection/suction data, Kays data, sealed file or score file.
- *Replays:* `turbmom_v2_p2_signs.py` and `turbmom_v2_p2_ring.py` both reproduce (OK).
- *Housekeeping:* a wrong path briefly put two scratch files of mine (`my1.py`, `my2.py`) in the main checkout. I moved them out by name, and `git status` is clean. My worktree and directory are removed; nothing was committed.
