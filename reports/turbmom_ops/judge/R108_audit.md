# Judge reports: R108 (audit)

## Report 1 (AUDIT, commit dca9eaf, 2026-12-13)

JUDGE REPORT  mode=AUDIT  item=R108  commit=dca9eaf1830de985197c5f02b55be5712e52abdb
VERDICT: UPHELD WITH LIMITS
The stop holds under the frozen rule, with a wide margin, on medians from 28-29 cases. But the script never applied the rule itself, the committed log does not pass verify_logs, two sentences overreach, and the 0.06 and 0.35 ends of the quoted ranges rest on 2 cases.

FINDINGS (most serious first)
1. The stop was applied by hand, not by the frozen code. r1_manufactured.py:179-194 (the stop test, the E4 ratio and the classification) never ran. The script crashed at :175 (Coleman), so the log has no "STOP" or "R1 CLASSIFICATION" line and no JSON was written. The verdict still stands. The frozen test at :179 is "any median nan or > 0.02", and Coleman values could only add stops. The four hill medians at s=1 are 0.104 (29 cases), 0.114 (28), 0.288 (2) and 0.056 (13), all above 0.02. The a=3 medians alone exceed the line fivefold on 28-29 cases, so the small counts do not decide the verdict.
2. Reproduction. `python3 tools/verify_logs.py --jobs 2 r108/r1_manufactured.py` reports FAIL (exit 1). I re-ran the script with the README command: stdout is identical to the committed log and the tree stayed clean. The numbers reproduce, but the project rule that a committed log must pass verify_logs is not met.
3. The fix was not tried. §6 defines the first null as "R1 fails E1 after one frozen fix" (R108.md:162), and the script's own STOP text says "fix, freeze, send" (:185). The permitted fix to common.py was never attempted. "Ruling (b)" is cited, but its content is committed nowhere (only STATE.md:22). So this is "fails E1 as frozen, no fix attempted", not §6's null as written.
4. Case counts. The a=8 shear row has 2 cases: E1 0.288, stress route 0.058, vorticity route 0.347. The s=2 recirculation row has 3 cases (0.287, stress 0.013). The s=2 shear row has none. These fall below the project's 5-case minimum (C6 as an analogue; C6 does not bind R1). So the upper ends "0.06" (stress) and "35%" (vorticity) come from 2 cases. Rows on 13 or more cases give a stress route of 0.005-0.010 and a vorticity route of 0.06-0.11.
5. "Excess in the vorticity route" is supported on the adequate rows: a=3 vorticity 0.106/0.113 against stress 0.005/0.009, and a=8 recirculation 0.060 against 0.010. At a=8 shear the stress route (0.058) is itself about 3 times the 0.02 line. Under C3 that is partly "tool not fit", but on 2 cases. The text does not say this.
6. The cause is labelled a hypothesis (R108.md:291-297), which is correct. One rival goes unnamed: for the manufactured fields, conv estimates T + G, and G is subtracted after the fact (r1:76-82). The viscous-share acceptance also uses this raw conv (common.py:128). So if |G| is much larger than |T|, the vorticity route's relative error is inflated by an effect that has no counterpart in DNS data. I did not quantify |G|/|T|.
7. Two overreaches:
   - "cannot serve as a consistency floor for the torque tool at this layout" (line 308) extends a manufactured-field result to data use (see finding 6).
   - The null name "not fit at this column spacing" (line 314) names spacing as the cause, but spacing was not varied except at s=2 on 3 cases.
8. The Coleman bug (U(0) = −0.6b: I checked that U_y(0) = (3+2.4b)/δ > 0) invalidates no reported number. All reported numbers are hill numbers printed before the crash. The Ω truncation level and the Coleman E1 rows were never produced.
9. Same test: r1 changed between ba0bd2f and 6805b23 only by the C3 diagnostic. common.py did not change, and torque_score did not change between 0dd679c and dca9eaf. The E2 and E3 values quoted match the log. E4: the write-up says "no ratio formed", but a recirculation ratio (0.287/0.056) could have been formed, on unequal case sets. Not grading it is the right call.
10. Baselines, regressions and ingredients do not apply (a measurement-quality result, no closure, no new constant).

WHAT THE RESULT MAY CLAIM: R1 E1 exceeded the frozen 0.02 line in every hill region and sharpness evaluated, so R2, R3, the controls and F were not run, and nothing is stated about the DNS data. On smooth manufactured fields on the 29 hill layouts, in rows with 13 or more cases, the vorticity-flux identity as implemented errs by 6-11% against the exact cell torque, and the frozen tool's stress route by 0.005-0.010. The cause is an untested hypothesis.

WHAT IT MAY NOT CLAIM: The 0.06 and 35% bounds as established (2 cases). That the identity cannot work on DNS data, or that column spacing is the cause. Any Coleman statement. Anything on noise, gradeability or closures. That the log passes verify_logs. For R110: the stress-route values are seen, so "semi-blind" is the right label. The a=8 shear value comes from 2 of 29 layouts after the viscous-share filter, so the single alph10-9-3036 layout may have no accepted cells there. The 0.06 expectation is not a measured bound.

NOT CHECKED: The size of |G|/|T|, and the Gauss-Legendre accuracy at a=8 (I wrote no scratch code). The content of ruling (b) (it is not committed). R110 beyond the lines quoted.
Files: /home/user/transition-research/reports/turbmom_results/R108.md, /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/r108/r1_manufactured.py, /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/r108/r1_manufactured.log, /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/r108/common.py
