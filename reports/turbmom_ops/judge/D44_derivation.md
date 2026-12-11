# Judge reports: D44 (DERIVATION mode)

Stored verbatim. The first report is on commit 9cf41e9 of `research/turbmom-d44-freeshear`.

## Report 1 (2026-12-11, commit 9cf41e9)

JUDGE REPORT  mode=DERIVATION  item=D44  commit=9cf41e9
VERDICT: UNSOUND as written (the core negative T1 / #55 survives; T2 / #56, the E3 "confirmed" wording and the #58 "cause" attribution do not survive as stated).
One-sentence reason: the empty T1 intersection is what the committed log shows and is decided by the bands with wide margin, but T2's FAIL for G1-G3 flips to PASS when its intervals widen by 3-8%, E3 is not checked by any script, and the cause attribution rests on an undeclared five-flow correlation.

What I ran: read the entry, the three scripts, three logs and JSONs; `git diff 0f23843 9cf41e9`; hand re-derivation of E1-E3; inline recomputation from the committed `turbmom_d44_oracle.json` and `turbmom_d44_data.json`. Background replay (`/tmp/claude-0/s/755704392552/scratchpad/d44_verify.out`): `turbmom_d44_groups.py` OK, `turbmom_d44_data.py` OK; the oracle replay was still running when I reported.

FINDINGS (most serious first)

1. T2 (#56) is not robust for G1, G2, G3. The intervals carry only the S band at fixed shape (wall jet: range of three stations). No uncertainty is included for the assumed shapes (Gaussian wake, erf mixing layer), the fitted tails or the derivative at y_1/2. Re-running the script's own monotone test on the committed JSON:
   - Widening every interval by +/-3% gives PASS for G1, G2, G3 on Y_h (G3 already at +/-2%); +/-8% gives PASS on Y_W too.
   - Dropping the wall jet alone gives PASS for G1, G2, G3 on Y_h. The Y_h failure is the wall jet's top station 0.196 against the round jet's 0.205, a 4.5% gap, while the wall jet's own stations span 18%.
   - The Y_W failure for G1 is round jet 0.075-0.082 against plane jet 0.062-0.065, and depends on the plane-jet 1% front (3.23 y_1/2) extrapolated from a tail fit beyond the tabulated 2.5 y_1/2 (`turbmom_d44_data.log:4`).
   - Only G4 on Y_W and G5 on Y_W survive +/-15%.
   So "FAIL for every group examined" and ledger #56 "broken for the groups examined" are supported for G4 and G5 only; G1-G3 are not distinguishable from a pass.

2. T2's criterion is narrower than assumption #56. #56 says "one function of one group"; the test requires a monotone function. With distinct G values any seven points are a function, so only the tied cases (G4, G5) test #56 as worded. G is also taken as a point (mean over the band) although it varies with S and the G intervals overlap (mixing layer r = 0 and wake under G1; the mixing layers, wall jet and round jet under G3).

3. E3 is correct algebra but no script checks it, and "E3 confirmed" / "measured loop gains 0.18-0.49" overstate (derivations.md:3399, 3448, 3488).
   - I re-derived lambda_E/W = beta sqrt(S) Pi and d ln S/d ln beta = phi/(1 - phi/2) at fixed Pi; both hold for the similarity rows.
   - `turbmom_d44_groups.py` only computes g and relabels it as g/(2+g). phi is never measured, so the identity is assumed, not tested.
   - Direct phi/2 = (1/2) d ln S/d ln(lambda_E/W) from the same JSON, against the claimed value: plane jet 0.35 / 0.37, round jet 0.29 / 0.30, wake 0.41 / 0.47, mixing layers 0.39, 0.44, 0.45 / 0.45, 0.49, 0.49, wall jet 0.175 / 0.18.
   - Pi is not fixed: d ln Pi/d ln beta is +0.04 to +0.31, so phi/(1 - phi/2) underpredicts g by 4-24%.
   - The wall jet has no exact similarity (the entry's own E1), so E3 is not exact there; its g is a one-sided difference, not centred as the docstring says.
   - "Differs per row" survives (0.175-0.45).

4. An uncommitted number is used as support: "mixing layers run away at c = 2 (n 4801, r = 0.6: S 0.77, no convergence in 4x10^5 steps), as E3 predicts" (derivations.md:3395). The committed scan stops at c = 1.30. This comes from the scratch probes that, per section 7, shaped E3, so it is neither logged nor a prediction.

5. Attribution (e) goes beyond the tests; "Broken: ... as the cause, #58" (header) and "its cause is #58" (6c) are not earned.
   - The term table was not declared at 0f23843; `turbmom_d44_groups.py` first appears at 0236c3b.
   - It is a correlation over five flows with the dividing line (1.03 / 1.12) chosen after the fact, and nothing intervenes on the length shape.
   - The data side has no uncertainty, and the "measured 1% width" is an assumed or extrapolated tail in every row.
   - The plane jet passes with a 12-15% Y_h error of the other sign. The round jet's 1.12 goes with a rate miss inside its own numerical cycle.
   - The wall-jet ratio is 0.97 at c = 1 (0.1727 against the 0.178 station mean); 1.36 appears only at c = 1.72, where y_m is out of band. Its data are not at the matched S (station mean 0.0785, not 0.073).
   - "Too little nu_t at the edges" was not compared with data anywhere.
   - The ledger wording "strained; named cause (not tested as a law)" is the most the table supports; the header and 6c say more.

6. E4 is listed under exact consequences but "beta can only rescale, cannot redistribute nu_t" is not exact. The scan shows shape quantities moving with c: x01 1.37 to 1.54, l(1)/y_1/2 0.17 to 0.29, wake Y_h ratio 0.92 to 1.03. I confirmed beta enters only through lambda_E (`src/turbmom/unify.py:186, 256`); the "only rescales" part is a qualitative claim.

7. T1 detail. Emptiness itself is confirmed: I recomputed the 128 combinations and none is non-empty.
   - The 128 are 4x4x4 mixing-layer grids times 2 wall-jet grids; similarity rows enter on g1 only (g2 was run at two c values, no g2 interval). The count is decided by the wall jet alone (1.693 or 1.719 against 1.039).
   - "It overlaps only at n 4801 (r = 0.6, 0.9)" is wrong: n 2401 also overlaps (0.986, 0.979). Without the wall jet the intersection is still empty on every grid because mixing layer r = 0 never drops below 1.068.
   - Round jet: 7 of 8 scan points did not converge, and the reported value is the cycle minimum (0.08554 in [0.08554, 0.08664]); the committed reference is 0.08589 +/- 0.00016. The bound "c >= 1.006" is inside the numerical spread.
   - Wall-jet y_m exists on one grid only (3601) and one step. "Cannot pass both rows with any beta" rests on y_m about 0.124 against 0.13 (4% margin) at c 1.72, on a scan of c 1-1.75. S enters its band only at the last scan point, by 0.6%.
   - Unmet stop tests (plane jet at c 1.05 and 1.10, wake at c 1.00) are not mentioned.

8. T3 has an undeclared fork and an invalid interval.
   - Mixing layers use the high-speed front only, a choice added after the declaration. Under G3 and G = 1 the two fronts would share lambda/W, but the oracle solution has 0.085 against 0.158, so it is not a solution of those rules.
   - The wake's G2 interval is inverted ([2.094, 2.086]) because beta_G is non-monotone in c, so the endpoint method is invalid there.
   - Emptiness does not depend on either: under G2 the plane jet [2.53, 2.63] and round jet [3.21, 3.54] are disjoint, and under G3 and G = 1 the plane jet and wake are disjoint.
   - #57's table lists six groups; T3 tests four.

9. Declared against scored: sections 1-6 are byte-identical between 0f23843 and 9cf41e9 apart from the status line; the seven rows, bands (matching `src/turbmom/scorecard.py:102-112`), grids and pass conditions are unchanged. The oracle script gained only output fields at 0236c3b. No finding beyond items 5 and 8.

Bands or solver? The bands decide, with margin, where it matters. For an intersection to exist without the wall jet:
- the mixing-layer r = 0 lower edge would have to fall from 0.060 to 0.050 (n 9601, -16%) or 0.048 (Richardson, -21%), or the plane-jet upper edge rise from 0.110 to 0.124-0.127 (+13-15%);
- with the wall jet, its lower edge would have to fall from 0.073 to 0.061 (-17%).
These exceed the grid error (4-5% per mixing-layer level, in the failing direction; about 1% for the wall jet). Mixing layers r = 0.6 and 0.9 miss by only 3-4% in S at n 9601, less than one grid level; they are not individually distinguishable there and rest on the monotone grid trend.

Effect of the T2 disclosure: the group list, the monotone criterion and T3's group list cannot be shown to predate T2's outcome. T2 is a post hoc data observation and a recorded limitation. Since the outcome is negative, the risk is in the choice of criterion (item 2), not in tuning toward a pass.

Oracle legitimacy: it is a legitimate assumption test. It runs R61's solvers with only beta scaled, names #55 and #57, freezes nothing and is not cited for a law.

REQUIRED FIXES
1. Restate T2 / #56 (entry and ledger) by group, according to robustness to shape and tail uncertainty (finding 1), and state that only monotone dependence was tested (finding 2).
2. Remove "E3 confirmed" and "measured loop gains": state that the gain is inferred from g at fixed Pi, with the direct values and the Pi drift, and mark the wall jet as not exact.
3. Commit a log for the c = 2 runaway or delete the sentence.
4. Remove "as the cause, #58" and "its cause is #58" from the header and 6c; mark the term table as an undeclared, post hoc correlation; stop calling extrapolated tails "measured".
5. Move E4's "only rescales / cannot redistribute" out of the exact list.
6. Correct the n 4801 overlap sentence; attach the cycle spread to the round-jet bound; state that wall-jet y_m is single-grid and that "any beta" means within the scan.
7. State T3's high-front choice and the inverted wake interval.

WHAT THE RESULT MAY CLAIM: under R61's statement, no single c puts the seven rows in their scorecard bands on any grid run, decided by wall-jet S and mixing layer r = 0 with 16-21% band margin; the same holds for the four readings in T3 (by the plane jet against the wake or round jet); the sensitivity g differs by row (0.45-1.9).

WHAT IT MAY NOT CLAIM: that #56 is broken for G1-G3; that E3 or the loop gains were verified; that #58 is the cause; that beta cannot change the shape; any impossibility result for front-offset rules, mixing lengths or groups beyond those listed. The 6c wording "of the forms examined" is adequate on that last point.

NOT CHECKED: the oracle replay (running in the background, about an hour); the R61 solver internals beyond where beta enters; the data READMEs behind the scorecard bands (bands taken from `scorecard.py`); grid convergence of wall-jet y_m at c > 1 (no committed second grid).


---

## Report 2 (re-review at 27e3848, 2026-12-11)

JUDGE REPORT  mode=DERIVATION (re-review)  item=D44  commit=27e3848
VERDICT: SOUND WITH LIMITS
All seven required fixes are met in the entry, ledger rows 55-58 and the groups script/log; three small wording residues remain in the entry, and three files outside the entry still state what the entry has withdrawn.

What I ran
- `git diff 9cf41e9..27e3848` on the entry, the ledger and `validation/turbmom_d44_groups.{py,log,json}`, plus a full read of the revised entry.
- `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d44_groups.py validation/turbmom_d44_data.py` in a scratch clone detached at 27e3848: both OK.
- Hand checks of the new numbers against the committed `validation/turbmom_d44_oracle.log`.

THE SEVEN FIXES
1. T2 / #56 by group: MET. The header, 6b, 6c, section 10 and the ledger status ("broken for G4, G5 on Y_W; not decided for G1-G3") all agree. Monotone-only testing, G taken as a point, and T2's post hoc status are stated.
2. E3 "confirmed" / "measured loop gains": MET, one label left (finding 2). The direct phi/2, the Pi drift and the wall jet's not-exact, one-sided status are in the log and the text.
   - With the drift included, g = phi(1 + dlnPi/dlnbeta)/(1 - phi/2) reproduces 1.15 (plane jet) and 1.80 (wake).
   - The "underpredicts g by 4-24%" figure checks out.
3. c = 2 runaway: MET. The sentence is deleted; SEEN records the probes as "not logged and not used as evidence".
4. #58 as cause: MET in the header, 6c, section 5, the table heading, section 10 and the ledger. "Measured" front is replaced by "data-side (assumed or extrapolated)".
5. E4: MET. "Only rescales" is marked not exact; the scan numbers 1.3742 to 1.5405 and 0.1662 to 0.2870 match the oracle log.
6. T1 details: MET.
   - The n 2401 overlap is corrected.
   - The round-jet bound is tied to its cycle (7 of 8 stop tests unmet, confirmed in the oracle log).
   - Wall-jet y_m is marked single-grid, and "any beta" is now "within the scan c 1-1.75".
   - The unmet stop tests are listed (plane jet 0.85, 1.05, 1.10; wake 0.85, 1.00, confirmed).
7. T3 high-front choice and inverted wake interval: MET, with the four-of-six group count stated.

FINDINGS (most serious first)
1. Three files at this commit contradict the revised entry. They came in with the merge of main (7e5b283, 80acce4), not from the revision itself.
   - `README.md:70`: "the shape of the length across the layer is what breaks".
   - `reports/turbmom_ops/lines/nonlocal/CHARTER.md:11`: "the wrong length shape, not the constant, is what breaks (D44)", and "0.43-0.77 of the measured width".
   - `reports/turbmom_ops/prior_art.md:14`: cites D44 for "one spreading constant cannot serve the plane jet and the round jet". D44 says the opposite: the round jet is compatible on [1.006, 1.039] and its bound is not distinguishable from c >= 1.
2. The T1 table (derivations.md:3806) still heads a column "loop gain phi/2" with the inferred values (0.37, 0.47, ...) and no "inferred" label. The paragraph below it says the loop gain is not measured.
3. E3 (derivations.md:3744-3745), under "Exact consequences": "for phi > 2 no finite self-consistent front exists (runaway)". This is unchanged from 9cf41e9 and I missed it in report 1.
   - It is not exact. Local phi > 2 at a fixed point of Y = beta Pi sqrt(Phi(Y)) means the fixed point exists with negative sensitivity and is unstable under iteration.
   - Non-existence needs a global statement about Phi that the entry does not make.
   - After fix 3, nothing committed supports it.
4. Ledger #57 says "plane jet against wake or round jet decides". That holds for G2, G3 and G = 1, and it echoes loose wording in my report 1.
   - Under G1 (R61's own rule) the plane jet, wake and round jet intersect on [0.393, 0.406].
   - Emptiness there is decided by the wall jet (0.672) and mixing layer r = 0 (0.446); r = 0.6 and 0.9 (0.414, 0.411) are within 1-2% of 0.406.
5. "g 0.45 -> 0.35" (derivations.md, wall-jet bullet): the revised groups script no longer prints the top-of-scan g. I recomputed 0.352 from the oracle log, so the number is right, but no committed log now prints it.
6. Section 10's closing sentence directs the next derivation to "the shape term, not the front offset or beta". That is a direction resting on #58, which the same paragraph says is not shown to be the cause. It is a recommendation, not a result.

NEW OVERCLAIMS FROM THE REVISION: none found in the entry, ledger or script. Every changed sentence is weaker than or equal to what the logs support. The only excess statements at this commit are those in finding 1.

STILL REQUIRED (text only; none changes a verdict in the entry)
a. Label the T1 column as inferred at fixed Pi.
b. Move or qualify "for phi > 2 no finite self-consistent front exists".
c. Correct the #57 parenthesis for G1.
d. Bring `README.md:70`, the nonlocal charter line 11 and `prior_art.md:14` into line with the entry before D44 is recorded as judged.

WHAT THE RESULT MAY CLAIM
- Under R61's statement no single c puts the seven rows in band on any grid run, decided by wall-jet S and mixing layer r = 0 with 16-21% band margin.
- The same holds for the four T3 readings.
- g differs by row (0.45-1.91).
- #56 fails for the tied groups G4 and G5 on Y_W.

WHAT IT MAY NOT CLAIM
- That #58, or the length shape, is the cause.
- That the plane and round jets are incompatible under one beta.
- That #56 is broken for G1-G3, or for G4 and G5 independent of the width convention. On Y_h the tied rows are 8-12% apart, and the Y_W widths are assumed or extrapolated tails.
- That mixing layers r = 0.6 and 0.9 individually exclude the plane jet's beta.
- That the wall jet's two rows are incompatible beyond the scan, or on more than one grid for y_m.
- Any loop-gain value as measured, any runaway, or any class or impossibility statement.

NOT CHECKED
- The oracle replay (about 39 min; its log is unchanged since 54ba20f and was not in this diff).
- A re-run of the +/-3%, 8%, 15% T2 widening: the entry quotes my report 1 computation, which no committed script reproduces.
- R61 solver internals.
- The data READMEs behind the bands.

Scratch clone used for the replay: /tmp/claude-0/s/755704392552/scratchpad/c27 (the project tree was not touched).


---

## Parent note (2026-12-11, at 13ac5d7)

The session applied report 2's text items (a), (b), (c), the wall-jet g print (finding 5) and the section 10 wording (finding 6) at 13ac5d7; item (d) was fixed by the parent on main at b5ededd. The parent replayed `turbmom_d44_groups` and `turbmom_d44_data` in a fresh worktree at 13ac5d7 with pinned packages (both OK) and merged. The oracle script and log are unchanged since 9cf41e9; their replay at 9cf41e9 was still running at merge, so D44 has no verification row yet and stays PROVISIONAL.
