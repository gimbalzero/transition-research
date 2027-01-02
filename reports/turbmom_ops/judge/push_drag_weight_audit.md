JUDGE REPORT (Hygeburg)  mode=AUDIT  item=push drag-weight, how the drag feels an error at each height in the pair closure  commit=7b8d22b9

VERDICT: **UPHELD WITH LIMITS**
The word WILD follows from the lines, and I get the same negative weight by my own marches from rest. It is a fact about one small net at Re_tau 60. Several sentences around it need limits, and one is wrong in its numbers.

Marks: [K] my run or computation, [H] by hand, [R] read. My programs: j.py, an.py, lam0.py, seq.log in this folder.

## Findings, most serious first
1. **[decides, for the page] The measurement is right.**
   - [H] Steady: nu S + T + t = 1 - y, so dU_b = -int lam t dy with (nu + K^T) lam = 1 - y. The program adds t sgn(y) to <uv>, which is t added to T on both halves. Predictor and corrector of the mean both get it; the swirl equations feel it only through U.
   - Half-channel averages are used on both sides, so the 1/2 is right. lam_j is the average of lam weighted by the bump as it stands inside the gap. The tail cut off at the wall (the bump at y = .1 is .46 of its top there) is left out of numerator and denominator alike.
   - [K] With the swirls switched off, the page's mean solver gives the laminar weight <(1-y)>/nu to .05% at all five heights, on both nets. The bump's integral on the grid is right to .3%, though in the middle only 2 to 4 points see it.
   - lam is defined for a stress error given at held shear, with the closure settled again. It is not the early answer: at y = .35 and .7 lam starts positive and turns negative after 2 to 6 time units.
2. **[decides] The negative sign reproduces by another route** [K]. Own driver and own bump term, started from rest with the bump on from t = 0, against a twin without it, to t = 40. March, exchange and basis are the page's programs.

   | run | lam/S | page |
   |---|---|---|
   | 12 motions, y = .5, eps +.01 | -2.620 | -2.63 |
   | same, eps -.01 | -2.637 | not run |
   | same, other start (E 30, flat mean) | -2.46, still falling towards it | not run |
   | 12 motions, y = .2 | .580 | .583 |
   | 10 motions, y = .1 / .35 / .5 | .897 / -1.04 / -1.61 | not run |

   So at y = .5 it is linear, it isn't another settled state, and it isn't the base's drift. The last ten units still moved lam by 1 to 5% in these runs (other start: not settled). Smallest eigenvalue ratio 9e-4 or more in all my runs: no negative energies. The page's bump runs don't print that number (its bases do: 6.0e-3, 6.6e-4).
3. **[limits] "The closure's own stress gives way by more than was added" is true of the whole gap, not of the height where it was added.**
   - [H] Exact in the steady state: int (1-y) dT = -int (1-y) t - nu dU_b. From the page's logs the closure gives back, in that weight, .29, .68, 1.29, 1.40, 1.09 of what was added (12 motions) and .16, .50, 1.24, 1.29, 1.16 (16, not settled).
   - [K] For the bump at y = .5 (12 motions), at the grid point nearest its top the closure's stress falls by 3.1 where 4.1 was added: **less**, and the shear there falls. The excess is lost at other heights: at y = .23, where almost nothing was added, the stress falls by 1.3 and the shear rises. That is where the speed is gained.
   - The page shows no profile, so a reader takes the sentence as local. As that it is false.
4. **[limits] "What broke: that the stress at a height answers mainly the shear at that height" was not shown by the page's numbers.** A negative lam rules out a local law with m >= 0. A local law with m < -nu S/T gives a negative lam too [H]. My profiles supply what was missing: stress falls while shear rises at y = .15 to .33, and both fall at y = .45 to .58. So the sentence stands for this net, on evidence that isn't on the page.
5. **[limits] The net isn't converged, and the page's "judged state" is not the one used.**
   - Judged is the state with 8+8 motions (`judge/push_walls_by_copies_audit.md`). The five deciding runs use 6+6. `pairs-between-walls/page.md` calls its march unjudged.
   - The same audit says that at Re_tau 60 the answer turns with the motions: copies of this closure at 16+16 die from the three starts tried. So the settled state itself may not survive refinement. The page doesn't say this.
   - lam/S at y = .5: -1.61, -2.63, -1.30 with 10, 12, 16 motions. No size may be quoted, also not with 12.
6. **[limits] The checks were made where nothing was at stake.** Size of the bump and time step were checked only at y = .2, a tame height. At the three heights that carry the word, the page has neither. I add sign and size of the bump at y = .5. The half step at a negative height isn't checked by anyone.
7. **[limits] The half-step run misses the 3% settling line:** 15.317 to 15.907 between t = 14 and 24, 3.7%. The page says "All hold" and doesn't report it. Compared at equal times (.595 against .581) the step matters 2.5%, not 2.2%. Well inside the 10%, so the word doesn't change.
8. **[limits] "My forecast held at y = .1 and .2 with 12 motions only" is wrong as written.** The forecast was .6 to .9 of S. The 12-motion values are .924 and .583: both just outside. With 16 motions .867 is inside and 1.048 is outside. What held with 12 motions is "tame" at these two heights.
9. **[limits] 16 motions.** That base still drifts. By geometric continuation .0013 of bulk speed is left, worth about .6 in lam, always towards larger lam: 2% at y = .1, 7% at .5, 22% at .7. Taking it out makes the three negative values more negative. So the signs are safe. At y = .1 lam stays slightly above S (about 1.03 to 1.05), so that height fails the claim too; the page shows the number and doesn't say it.
10. **[minor] The lines.** lam = S(nu S + T)/(nu S + m T) is right, and m >= 1 gives 0 < lam <= S [H]. It assumes a local law, and T > 0. "Tame" therefore tests a bound that every such law obeys; it does not test locality, since a non-local law can be tame. "Wild" (-.1 and 3) are round numbers with no derivation, as "no decision" between them admits. The word here rests on values 5 to 26 times past the line.
   "Weakened, never magnified" holds in this sense: for 0 <= lam <= S a relative error of the stress gives at most that relative error of U_b [H].
11. **[minor] Order.** Claim, lines and checks: bfb02923, 01:42:50. Results: 7b8d22b9, 03:04:55. No line was changed, text was only added. Programs and all logs came in that one later commit and carry no clock times, so that no run preceded the lines is the author's word; nothing speaks against it. The four extra 16-motion heights are declared as added.
   The word follows the lines: at three heights lam is below -.1 S.
12. **[minor]** The logs can't be replayed as committed: the programs point to another worktree, and the saved base isn't kept. The step-.05 base has no log. `tools/verify_logs.py` doesn't read .txt programs: PROVISIONAL.

## Verdict per claim
| Claim | Ruling |
|---|---|
| 1. relation, sign, normalization, bump | **holds** |
| 2. the local-law line | **holds**; "wild" excludes local laws with m >= 0, not every local law |
| 3. lines before runs; reading | reading **follows**; order shown for the lines, not for the runs |
| 4. lam < 0 in the middle | **holds** on 5 x 5 waves with 10, 12, 16 motions, sign only |
| 5a. "gives way by more than was added" | **holds for the whole gap, weighted by 1 - y; false at the height itself** |
| 5b. "what broke" | **holds for this net**, by my profiles, not by the page's numbers |
| 5c. "my forecast held" | **doesn't hold** in its numbers |
| The claim "lam is tame" | **refuted on this net at Re_tau 60**, nowhere else tested |

## May be said
- "In the pair closure at Re_tau 60, on 5 x 5 waves with 10, 12 or 16 motions, a small steady extra stress centred at y = .35 or .5 raises the bulk speed once the closure has settled again; at .7 too, with 12 and 16."
- "Summed over the gap with weight 1 - y, the closure's own stress then falls by more than was added; at the height itself (bump at .5, 12 motions) it falls by less."
- "Near the wall (y = .1, .2) the extra stress lowers the bulk speed, by roughly half to all of the local shear's worth."
- "On this net the stress isn't a function of the shear at the same height."

## May not be said
- Any size of lam in the middle as a property of the closure; "the pair closure is wild" without net and speed.
- "The stress gives way by more than was added" without "over the whole gap".
- "All checks hold"; "judged state" for the 12-motion state; "my forecast held".
- "The middle of the channel can't be mended by adding stress" as a general lesson (lab book): one steady stress, held, in one small net. It says nothing on a change of the exchange itself, which also changes the swirls.
- Anything about a real flow, higher speed, more waves, or a gap's rank for drag.

## Not checked
More waves; 7 x 7; 14 or 24 motions; 16 motions by my own runs; half step at a negative height; memory other than 8; bump widths other than .08; y = .7 by my own runs; whether the state is stable against swirls that break the mirror symmetry (the march enforces it); the exchange program itself. A step of .2 broke down (eigenvalue failure) and gave nothing. I did not open runs1.log.txt, exact_march.log.txt or any closed file. Every solve of mine went through the row guard; nothing was refused. Repository unchanged.

Ledger: change Ada-0102-3: outcome stays "failed, this form only"; judged: yes, upheld with limits (Hygeburg, 2 January 2027); reason_checked: partly. Add to why: "over the whole gap the closure gives back 1.1 to 1.4 of the added stress (weight 1 - y); at the height itself less than was added; the rest is lost nearer the wall, where the shear rises. Reproduced from rest with both signs of bump (y = .5) and with 10 motions." Add to open: "the mechanism in the swirls; half step at a negative height; the state itself isn't converged with motions (copies at 16+16 die at 60)."
