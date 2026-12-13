JUDGE REPORT  mode=GATE  item=R108  commit=ba0bd2f47af5a20c2aca375dd14536a085157711 (supersedes 0861e24, as instructed)
VERDICT: PASS WITH CONDITIONS (FROZEN WITH LIMITS). The test can be run as written, but in seven places the text and the committed scripts disagree or leave a choice open. Each must be settled in committed text before any run.

The scripts are now committed (521348b, before this ruling). No outputs or logs exist in r108/ and nothing on the data has been run. So the question of writing scripts after the ruling no longer applies. The scripts at ba0bd2f are the frozen implementation. Any change other than C1-C7 below needs a new GATE. I did not run any script. That would have written JSON into the repository, and there are no logs for verify_logs to check yet.

FINDINGS (most serious first)
1. The F rule says two different things. §2.3 says F = max(bootstrap upper bound, E_cc). §4 R3 says "If R3 shows rival C, F = E_cc". These disagree whenever rival C holds but E_cc is below the MAIN upper bound. §4 R1 says that if U limits the result, "the floor rests on R3". summary.py:49-50 always takes the max and only adds a label in the U-limited case (:35). The script follows §2.3; the other two sentences contradict it.
2. The Coleman F rule is only in the script. summary.py:5,56-57 sets F = max(E_noise of B, E_noise of C) with no bootstrap. The text (§2.3) defines F only as a bootstrap upper bound, which cannot be formed from 2 cases.
3. The R1 stop rule. The text says "If E1 > 0.02 anywhere". r1_manufactured.py:103,156-157 tests the median over the 29 cases, so a single case can exceed 0.02 without stopping. Also, the tool's committed validate.log gives stress-route truncation at a=8 of E 0.026 (shear) and 0.038 (recirc) against the exact integral. The 0.02 line can therefore fire because of the frozen tool, not the identity code. "The identity code is fixed" does not say whether the "one frozen fix" may touch torque_score (frozen at 0dd679c).
4. The Ω_z sign convention is chosen from the data. §8.4 and summary.py:64 take, per case and region, the smaller of the two sign readings. This choice depends on the outcome and biases the result against rival L. The source README_source_cases_A_C.txt:24 defines Omega_z as the mean spanwise vorticity, so the convention can be fixed in advance.
5. The rival-L check cannot detect rival L. Rival L is a nonlinear x-averaging commutator in U·∇Ω. The check compares committed Ω_z with V,x − U,y, which are both linear in the averaged fields. It measures differentiation and processing error only. A "no rival L" outcome says nothing about the commutator.
6. The R3 STOP path has no defined outcome. If r3_code_to_code.py:238-240 returns early, it writes no JSON, and summary.py:37 then crashes. Two further thresholds appear only in the script: the minimum of 3 cells in R3 (:244) and the minimum of 5 cells per case and region in common.region_stats.
7. Some F values may rest on very few cases. Cases with fewer than 5 accepted cells after the viscous-share exclusion are dropped from the bootstrap without notice (summary.py:45). There is no minimum case count and no coverage line for E_noise. The tool's own rules are at least 5 cases and 80% coverage; the text neither adopts nor rejects them.
8. The bootstrap is coarse.
   - CREST has only 3 α×L_x groups, giving 10 distinct resamples, so its "95% interval" is not a calibrated interval.
   - The text says "11 groups in all". Because alph05-10071-2024 is moved into MAIN, the script effectively uses 12 groups (3 CREST and 9 MAIN; I checked with read_phx.cases()).
9. What "floor" may mean. R3 compares E_cc, computed on one case at x/H 1-4 from single-station jumps with no x-derivative terms, with that one case's E_noise. A "VALID FLOOR" verdict cannot justify calling E_noise a noise floor for the other 20 MAIN cases or for CREST. E_cc = max(E_cc,R, E_cc,N) is a proxy built from different quantities with a different normalisation; it is not the torque's code-to-code error. Xiao and Krank also reattach at different places (4.39 vs 5.03), so E_cc includes physical differences.
10. The project's 2% two-resolution rule is not addressed. E_noise is expected to change by 3-4× between s=1 and s=2 if truncation dominates, and the text does not say how the rule applies.
11. Already seen.
    - Fact 32 and the discriminator report already show the oracle's recirculation E above 1 (2.6-4.4 in fact 32; 1.4-2.6 in the discriminator's figure). Control 4's "worse than no stress" is therefore known in advance and is not a finding.
    - The discriminator also saw the Krank-Xiao profile differences, which set its prior E_cc of 0.1-0.3. This prior is level with the 0.30 null line, but the line itself is the tool's earlier screen line.
    - Facts 37 and 39 do not touch the vorticity route. I found no committed vorticity-flux computation on these data (searched with grep).
    - No threshold is compromised; the E_noise predictions are blind.
12. Minor points.
    - E4's "valid" band [0.7, 1.3] on an exact field runs against what truncation does: second-order truncation would give a ratio near 4. So r1:166 will rarely print "VALID".
    - R1 runs only on the Coleman C layout, not B.
    - The rival-L null is printed after the Coleman class lines and does not change them (summary.py:59-67).

CONDITIONS (each must be committed in R108.md before any run)
C1. Replace the §4 R1 and R3 floor sentences with the rule summary.py implements (max always, plus the U-limited label), or change the script to match the text.
C2. Write the Coleman F rule (max over B and C, no bootstrap, "consistency only") into the text.
C3. State whether E1 is judged on the median or on every case, and make r1 do the same. State which code the one fix may change (identity code only, or the tool too).
C4. Fix the Ω_z sign convention once, from the source definition, for all regions. State that the Ω check tests differentiation only and cannot confirm or exclude the commutator.
C5. Define the outcome when R3 stops (for example, MAIN labelled "consistency only"), and make summary.py handle it.
C6. Freeze a minimum case count and a minimum coverage per cluster and region for F. Make summary.py print the cases, the groups and the coverage behind each F.
C7. State the number of groups (12 as implemented), and that the CREST interval comes from 3 groups. State how the 2% rule applies.
The coordinator diffs the scripts after C1-C7 and confirms that nothing else changed.

WHAT THE RESULT MAY CLAIM: E_noise, C, the variant ratios and coverage per cluster and region, on the accepted cells only. E_cc for alph10-9-3036 at x/H 1-4. F and its class under the frozen rule, labelled screen-grade until AUDIT.

WHAT IT MAY NOT CLAIM: "noise floor" outside alph10-9-3036 at x/H 1-4. A gradeability class for cells excluded by the viscous-share rule, or for any cell set other than the one F was measured on. Anything about rival L as a commutator. Control 4's outcome as a new finding. A 29-case median, the hill recovery region, or mode O.

NOT CHECKED: I did not run any script, by design. I did not numerically confirm the R1 G correction or that cs_data.header exists. I did not check that Krank's first row is the wall beyond its README. I did not check the Xiao numerical dissipation.

Files: /home/user/transition-research/reports/turbmom_results/R108.md, /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/r108/ (summary.py, r1_manufactured.py, r3_code_to_code.py, common.py), /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/torque_score/validate.log