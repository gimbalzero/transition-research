JUDGE REPORT  mode=AUDIT  item=v4 first test (reports/turbmom_ops/push/v4-mean-and-swirls/result.md)  commit=48a048f23
Judge: Svanhild

VERDICT: NOT UPHELD (claims 1, 2, 3); claim 4 upheld with limits; claims 5 and 6 upheld only in narrower words.
One sentence: the bar on d_E is computed wrongly by about a factor 5, and with the standard error the lines ask for the committed readings give "UNCONVERGED (would be: FORM STOPPED)", not "GO ON to 2000" and not "undecided", which by the lines' own dated addition calls for a further comparison, so the test may not be closed now.

Paths below are under reports/turbmom_ops/push/v4-mean-and-swirls/. [D] decides, [L] limits, [m] minor.

FINDINGS

1 [D] The bar on d_E is wrong (programs/verdict.py:11; copied into programs/bar_parts.py:11).
The code takes hypot(se(total energy), A se(A)/2), which treats the two as independent. The total energy CONTAINS A^2/4, and over the 100-unit blocks the two correlate at r = 0.73 to 0.99. So the fluctuation that cancels in E = total - A^2/4 is added twice instead.
lines.md, "This part alone decides", defines E as all energy less A^2/4 and the bar as two standard errors. The code does not do that.
Computed both ways on the committed program's own blocks (Eb = E_total_b - A_b^2/4 per block; or se(E_total - Abar*A_b/2)). Both give the same result:
                              program        standard error of E
  full 24, E (one s.e.)       1.990 +- .047  +- .008
  candidate pooled, E         2.301 +- .025  +- .008
  d_E (two s.e.)              15.6 +- 6.0%   15.7 +- 1.2%
  half step, d_E              NOT PASSED     +16.0 +- 1.5 against +14.7 +- 1.8: agree
  32^3, d_E                   NOT PASSED     +15.8 +- 2.3 against +14.7 +- 1.8: agree
  net, E 32/24                +0.4 +- 4.2%   +0.4 +- 1.0%: agrees, within 2%
  VERDICT                     GO ON to 2000  UNCONVERGED (would be: FORM STOPPED)
Reproduce: copy verdict.py outside the tree and replace line 11 by
  Eb = E - A**2/4; return A.mean(), se(A), Eb.mean(), se(Eb), len(A)
then run it on the run directory. No other line, mark or number changes.
Why the made-up cases missed it: programs/verdict_cases.py:7 builds the total energy as E + A*A/4 from the constant A, not the noisy a, so total energy and A never correlate there. Neither gate reading caught it.

2 [D] The corrected word. No run is "not clear"; all six states are "several"; no bar is over 5%; the four main runs agree on A (2.168 to 2.229). The next row that fits is "several, |d_A| less its bar over 20%": 23.12 - 1.54 = 21.6% > 20% -> "form stopped". The net line on A still fails (-2.6 +- 1.4% against 2.1% allowed), so the word is UNCONVERGED (would be: FORM STOPPED).
lines.md, the 15:24 addition: "If the word behind 'unconverged' is form stopped or lives here, the comparison is made once more on 32^3, with the full flow on 48^3 as its net check, all other lines unchanged. A judge opens that gate first." That case has arrived.

3 [D] Claim 3 (close now): NO. It is a departure from the frozen lines on either reading.
 - On the program's word (GO ON), closing skips a required step, and "undecided" is reached only after going on. "No line is changed by it" is false.
 - On the lines' text (finding 1), the 2000 extension is not called for (no row fires it), but the 32^3 comparison with a 48^3 net check is REQUIRED, after a gate. It has not been run.
 What must be recorded: (a) a dated correction saying the program computed the d_E bar wrongly, made after all results were seen, with the old output ("GO ON") and the corrected one side by side; (b) the word "unconverged (would be: form stopped)", never "undecided"; (c) the 32^3 comparison shown as owed, or, if the coordinator decides not to spend it, as "not run", in a dated amendment that says it departs from the 15:24 addition and why. Such a stop leaves the form neither stopped nor cleared. The 15:24 addition already states that the cost passes 15 core hours, so the 14 hour estimate is no reason that the lines themselves supply.

4 [D] Claim 2 is false about the quantity. "The full flow's own part is 5.5%" (result.md, "Why there is no verdict", point 2; page.md status line; "one of its lines can't be met") is an artefact of finding 1; its true part is about 1%. Point 3 ("two number checks miss on E") is also false. The arithmetic of bar_parts.py is right for its own formula and its log replays byte for byte; the formula is the fault. The claimed "fault in my lines" is a fault in the program. result.md, the page status line and the 17:35 notes on the page all carry it.

5 [L] "Form stopped" behind "unconverged" is marginal and must not be quoted as a finding against the form.
 - The margin is 1.6 points over 20%.
 - Against the 32^3 full flow the pooled 24^3 candidate is -21.1 +- 1.5% (19.6% after the bar, under the line). The single 32^3 candidate run gives 21.3 - 2.1 = 19.2%, and the half-step run 20.7 - 3.0 = 17.7%.
 - Start-up and block choices do not remove it on 24^3: d_A = -23.4 to -24.5% with the start cut at 100, 400 or 600; bar 1.4 to 2.1% for blocks of 50 to 400; in every one of these |d_A| - bar stays over 20% (lowest 21.0).
 - The full flow's two starts on 24^3 differ by 2.82 against 2.91 (about 2.3 of their combined block errors). Taking the full flow's error from those two runs gives a margin of only about 0.4 points.
 So the outcome of the owed comparison cannot be read off the present runs.

6 [L] No start-up effect or block correlation changes the d_A numbers materially. The correlation time of A is about 5 units against blocks of 100 (acf cut at 0.05); lag-1 of the block means scatters around 0 with 8 to 13 blocks. The net miss (-2.6 +- 1.4) is itself about 2.5 combined errors, the same size as the start-to-start difference on one net, so it need not be a grid error. The line is frozen and stays.

7 [L] The raw rows and run logs are not committed (only .log.txt summaries are tracked). verdict.py and bar_parts.py need a run directory, so tools/verify_logs.py cannot replay them and research rule 7 is not met from the repository alone. From the scratch rows: verdict.py and bar_parts.py give their committed logs exactly; re-running the committed copies.py reproduces full 24 start 1 to t = 20 (1e-11), candidate c8_1 to t = 5 (exactly) and baseline 1 to t = 20 (exactly).

8 [L] Artefact check. I found no error of normalisation or of what counts as mean flow and swirl energy that could make the A miss: A is the sin(y) amplitude of U, which is the ensemble mean by construction; E is all energy of U plus C less A^2/4 (other plane-mean parts of U are small, under 0.1 in energy). Half step and 32^3 agree with c8_1 within their bars. This rules out neither a dependence on the chosen start ensemble (one first U = 2 sin y, one spectrum) nor the closure itself, which the page calls unsupported. E includes the time fluctuation of the sin(y) amplitude (about 0.04 to 0.08), by definition.

9 [L] Claim 6 (last section of result.md). Arithmetic right: 1 - nu A = .847, .883 (candidate), .882 (baseline); per unit of shear 1.36 and 1.34. Limits: it is the A miss restated through the force balance (time-stationary sin(y) part only; no stress was measured), not a second piece of evidence; "shear" is that one Fourier amplitude. "Nearly the same momentum" is 4% more. It omits that the two models miss oppositely in energy (candidate +16%, baseline -9%, both with 1% bars under finding 1): momentum per unit of E is .38 candidate, .43 full, .49 baseline. So per unit of swirl energy the candidate carries LESS than the full flow and the baseline more; "the same missing thing in both" is not shown. Naming the broken assumption is premature with no verdict. "Motions act only through the common motion" describes the candidate; for the baseline it is the x-mean, a different thing.

10 [m] lines.md says the full runs' program is copies.py at 4fd5cde. Their logs have no cfl or xmean field and their rows six columns, so they were made with the earlier version (c245bbf38). Finding 7's replay shows the same path, so nothing changes.
11 [m] "Half the step limit" changes the actual step from .020 to .013 at the final state (whole substeps), not to half. It is what the lines say, and a weaker check than it sounds.
12 [m] "About four motions" is the participation number (3.98 to 4.32, c16 4.04 to 4.09), not a count: all 8 (9 to 11 of 16) stay above 1e-6. Sixteen motions were tried in one run only.
13 [m] The stored full_nets and gate.txt "NET CHECK passed" is the old 5% line; result.md rightly does not count it.
14 [m] Changes after results: verdict.py is unchanged since e4b63f4e2 (before the candidate runs). lines.md gained the program change note, the net addition (written having seen candidate log lines, declared) and clock corrections; no band, mark or case list changed. Run times of the counted runs sum to 7.7 core hours, as stated.

RULINGS ON THE CLAIMS, WITH THE SAFEST WORDING

1 NOT UPHELD. Safe: "The committed program printed 'go on to 2000 once' because it computes the bar on E wrongly. With the standard error of E that the lines ask for, the word is 'unconverged (would be: form stopped)'. The correction was made after the results were seen."
2 NOT UPHELD. Safe: withdraw. "The lines could be met; the fault was in the program's bar, not in the lines."
3 NOT UPHELD. Safe: "Not closed. The lines call for one more comparison on 32^3 with a 48^3 net check, behind a gate."
4 UPHELD WITH LIMITS (finding 1 does not touch the states). Safe: "On this one forced box at viscosity .0533, up to t = 1000, the candidate did not turn back into the flow itself: by the pre-set reading the spread stayed shared by several motions (effective number about 4, holding 84 to 86% of E at the end), in six runs: two random starts and two sizes of spread with the same first mean flow, 8 motions (16 in one run), 24^3 and once 32^3, and once a tighter step limit. None settled. This says nothing about later times, other flows, or whether the closure is right."
5 Numbers UPHELD, the framing narrower. -23.1 +- 1.5% (24^3 against 24^3) and -21.3 +- 2.1% (32^3 against 32^3, one run) are right; baseline -22.5 +- 2.0%, not distinguishable in A. Safe: "The candidate's mean flow was about a fifth too slow, no nearer than the baseline. On 24^3 this crosses the pre-set 'claim fails' line by 1.6 points, but the net misses its check and against the finer full flow the margin goes; so it is unconverged and not yet evidence that the form fails. The candidate's swirl energy is 16% high (baseline 9% low), with bars of about 1%."
6 UPHELD WITH LIMITS. Safe: "By the force balance both models need about the same swirl momentum as the full flow (4% more) at a mean flow a fifth slower, so about a third more per unit of the mean's sin(y) amplitude. This restates the miss; what causes it is not shown, and the two models differ in swirl energy."

WHAT THE RESULT MAY CLAIM: the states (claim 4), the d_A numbers, d_E = +16% with about 1% bar (after the recorded correction), the numerical checks on d_A and d_E passing within their tolerances (not converged to 2% where said), the net check failing on A only, and the word "unconverged (would be: form stopped)" as a hint with a comparison owed.
WHAT IT MAY NOT CLAIM: "no verdict because a line cannot be met"; "undecided"; that the test is closed or that closing changes no line; that the form is stopped or fails; that it lives; anything about other flows, walls, speeds or starts; that the same missing piece explains candidate and baseline.
BASELINE: shown on the same rows (d_A). No mixing-length or standard model, which these lines did not ask for.

NOT CHECKED: checks.py and verdict_cases.py not re-run; same_as_first.py not run; the long runs not repeated beyond the short replays of finding 7; tools/verify_logs.py not used (not applicable, finding 7); the published numbers and section 8 of page.md (only the direction claim noted); novelty. No closed, sealed, score, vault or exam file was opened. The worktree was not modified (scripts run with python -B; my copies and outputs were in my own scratch directory and are removed, this report kept). No process of others touched.
