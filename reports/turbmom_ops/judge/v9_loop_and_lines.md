JUDGE REPORT (Thorgerd) mode = DERIVATION + GATE, item = version 9, `carrier.md` and `carrier_lines.md`, commit b92780fd78309ab255775c498b020dd6b20f5ca0

Folder: `reports/turbmom_ops/push/v9-chances-in-motion/`

## Verdicts
- **DERIVATION: SOUND WITH LIMITS.** The loop formula and the parity argument hold under a calculation of my own. The statement is about weak exchange only.
- **GATE: NOT READY.** "Alone" has no defined R, the net rule does not give the listed nets, and the control cannot separate the two claims.

## What I computed
- **Exact fourth order.** I built an order-by-order stationary moment hierarchy with couplings written from the Euler equation.
- **Direct interaction at fourth order.** I computed it separately, in closed exponential algebra.
- **Comparison.** (exact − closure − `loop()`), over the largest loop entry:

| Net | Relative difference |
|---|---|
| S viscous holes 1 | 2e-9 |
| S viscous uneven 1 | 1.3e-4 |
| L viscous uneven 2 | 1e-8 |
| new y=(0,0,3), corner (1,-1,0), hole | 3e-5 |
| new y=(-3,0,1), corner (-1,1,2), hole | 7e-9 |
| new y=(-3,0,9), corner (-3,-3,-3), control | 1e-8 |

  The two larger values come from the small splitting I used for equal rates.
- **Lone face.** On the same six nets, exact fourth order equals closure fourth order, to between 6e-11 and 6e-5 of the largest entry.
- **Enumeration.** On S, L and three new nets, every momentum-conserving four-point all-joined drawing uses one of two face sets (one surface orientation or its negation), with twelve different signed waves.
- **Reruns.** `apex.log.txt` reproduces (only the number formatting differs). Every block present in `loop.log.txt` reproduces exactly. `tools/verify_logs.py` does not apply to these `.py.txt` programs with arguments, so I ran them directly.
- **Blindness.** On the new nets I computed only the R→0 coefficient (which is the formula), the formula's shares, and net scales. I ran no truth or closure on them at any finite R.

## DERIVATION findings
**Points 1 and 2: confirmed.**
- The first missing drawing on the tetrahedron is the loop, once per face. A lone triangle has none.
- Two directions per wave do not enter the parity argument, which is about wave vectors. Unstirred waves only remove terms at lowest order.
- Signs, factors, the time integral and the 27 ways are right.
- `lead()` in `apex.py.txt` equals the exact second order (1e-16).

**D1 (limits). "Grows as R²" for a lone triangle** (`carrier.md` l.18).
- Parity proves the miss starts no earlier than R².
- That it is not zero at R² rests on the six-point drawing not cancelling. No general argument is given.
- The logged lone-face data on S (and on L, more curved) are consistent with R². I did not compute sixth order.

**D2 (limits). Nothing is derived at R = 1 to 4.** At R = 1 the formula overshoots the hint by about 6 on the two fast waves and 12 on the slow one. `carrier.md` section 5 says the size question is open.

**D3 (minor). The hint figures are in no committed log** (`carrier.md` l.37). I reproduced them: exact − closure (+.0021, −.0417, +.0396), formula (+.0244, −.2532, +.2288).

**D4 (minor). `loop.log.txt` has an unfinished section.** S viscous uneven 1 has no R = .16 and no "to R = 0" block. In my rerun the straight-line value misses the formula in the smaller entries, for example +.80 against −.23. My fourth-order check shows this is convergence, not the formula. The page does not mention it.

**D5 (minor). The L check is worded fairly, if weakly** (l.34). Straight-line misses reach 22% of the largest entry and 67% of a smaller one. A three-point extrapolation of the same logged values is within 6% of the largest, and my check confirms the formula there.

**D6 (minor). The exact side of `loop.py.txt` uses rung 6 only**, with no rung convergence check. My independent check covers the formula.

Point 3 otherwise: the S table matches the log. "Alone it halves with R" is correct for the quantity shown, which is the difference times nubar³.

## GATE findings, by severity
**G1 (decides). "Alone" is not defined** (`carrier_lines.md` l.8, l.10).
- R uses couplings averaged over twelve waves and losses over six. A lone triangle can take these from itself or borrow them from a tetrahedron, as `loop.py alone` does.
- At "R = 1", the y loss under the own-triangle reading against the value borrowed from tetrahedron A differs by factors 1.25, 1.06, 1.62, **3.34**, 0.84 and 1.03.
- A and B also give the triangle different losses, by up to 10%.
- Row 2 and row 3 both turn on the lone |sigma|.

**G2 (decides). The rule does not give the listed nets** (l.6).
- For y_x = −1, "a shortest whole vector with |y|² at least 9" is (−1,2,2), with |y|² = 9. The list and program use (−1,0,3), with |y|² = 10.
- For y_x = −3 the shortest is (−3,0,0), which is collinear. The exclusion of collinear vectors is not written.
- "In its other parts or in all" gives (−1,0,9) or (−3,0,9) for the second large triangle.

**G3 (decides). The control does not discriminate, and its figures are wrong** (l.20, l.28).
- From the formula, control/hole for A is .358, .339, .344, .374, .359 and .398. For B it is .706, .727, .672, .819, .328 and .741.
- The stated "(.36 to .75)" is wrong: the range is .33 to .82.
- The verdict rule is "under half in at least five of six A nets". The loop hypothesis itself predicts six of six, so "shrinks" is what both claims predict.
- The control also changes two things at once: it stirs x and the opposite edge, and it raises x's loss tenfold.

**G4 (decides). The rows do not test carrying as the table states it** (l.20, l.26).
- The table gives carrying "shrinks strongly" and "grows" with size. Neither enters row 3, and "about the same size" does not either.
- Row 3 therefore reads any fault already present in the lone trio as carrying. That includes the higher-order corrected couplings a lone triangle has (D1).
- That third explanation is left out. So is higher-order corner coupling, which row 2 would read as "the loop".
- x is unstirred in every hole net, so its energy is only what the net hands it. A believer in carrying by an energetic slow wave could say it was not tested.

**G5 (limits). Row 2 has no size floor for A and B** (l.25). Signs "resolved" at |sigma| of .01 or a little more, with a smaller lone value, declare "Loop". Section 6 then withdraws "shared wrongly" and names a "first fault" where there may be no wrong share by the lines' own .06.

**G6 (limits). Section 6 promises more than the test can give** (l.33).
- "Not in memory or carrying" is not tested. Only the share is measured, at R = 1, on six triangles with extreme corners.
- Anything direct interaction lacks is a corrected coupling, including in a lone triangle. So that phrase separates nothing.
- The R = 1 signs are an extrapolation of the derivation. The formula's sigma there reaches −2.85. A failed Loop row would not refute the derivation.

**G7 (limits). The "Seen before" list is wrong** (l.38). It says S and L up to R = .16. `memory2_closure.log.txt` has exact truths against the closure on its own feet, with shares, on S and L at R = 1, 2 and 4 (judged in the examiner of memory). The new nets themselves are unseen, as far as the commits show: lines, program and formula log arrive together in b92780fd.

**G8 (decides for running by program). Undefined choices:**
- What makes a net "counted", and which trios of a tetrahedron must settle.
- "e between closure steps" when the steps are extrapolated: raw values or extrapolated.
- "Too dear".
- Closure starts, tolerance, range, and what happens with no answer or two answers.
- How fewer counted nets apply to the control and size readings.
- Run order. With "if hours are left" and a 5 core-hour budget, order decides what is "not examined".

**G9 (minor). Program against text** (`apex.py.txt` l.21–25).
- The search box truncates "all fourth corners" for triangles 5 and 6: 12 and 32 allowed corners are not searched. I searched them, and A and B do not change.
- Coplanar corners are excluded by code, not by text.
- "x is so equally slow in all six" is true only to about 30% relative to y (ratio .10 to .135).
- Mirror-image ties are harmless.

Row order between rows 2 and 3 does not matter (they cannot both hold), so "both" in row 4 cannot occur. Choosing corners by the formula is declared. It maximises the predicted A/B contrast, so a Loop pass may be claimed for extreme corners only.

## Changes needed before the gate (what must be settled in the file)
1. Define R, the losses and the net construction for "alone", consistently with A, B and the control (G1).
2. Make the triangle rule and the six listed y agree, with no "or" (G2).
3. Correct the control figures, and give the control a reading that the two claims predict differently, or drop it from what it is said to show (G3).
4. Bring the carrying claim's own signatures into the rows, or rename that row to what it tests. State the third explanations, including x being unstirred (G4).
5. Settle whether "Loop" may be declared with no wrong share in A and B (G5).
6. Cut section 6 to what share, R = 1 and these nets can show (G6).
7. Correct "Seen before" (G7).
8. Settle every item under G8, and match text and program on the corner search (G9).

## Wording that may be used
- "On the tetrahedron, at weak exchange, the first term the direct-interaction closure lacks is the four-point loop, one for each face read. It was checked to fourth order by an independent calculation on six nets."
- "A lone triangle has no such term: its transfer agrees with the closure through fourth order in the coupling."
- "On one previously seen net at R = 1, the formula has the signs of the miss and is several times too large."

## What may not be claimed
- That the loop rules at R = 1 to 4, or in a flow.
- That carrying has been ruled out.
- That the lone triangle's miss is proven to be exactly of order R².
- That these lines, as written, can decide between carrying and the loop.

## Not checked
- Sixth order.
- Feasibility: whether the ladder settles on the new nets, and the 5 core-hour budget. Running it would have shown outcomes.
- Prior art, and the textbook attributions in `carrier.md` section 2.
- The earlier judged programs beyond what these checks use.
- No closed files were opened. No repository file was changed, and my scratch directory has been removed.
