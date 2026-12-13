# Judge reports: R110 (gate)

## Report 1 (GATE, commit dca9eaf, 2026-12-13)

JUDGE REPORT  mode=GATE  item=R110  commit=dca9eaf1830de985197c5f02b55be5712e52abdb
VERDICT: PASS WITH CONDITIONS (FROZEN WITH LIMITS)
The bands, the stop path and the nulls are fixed and the scripts are deterministic, but two thresholds and one rule for missing values exist only in the scripts, and T_s is not the truncation of the quantity E_cc measures. That makes P2 and the wording "floor" stronger than the runs support.

What I checked: R110.md is identical to the line draft apart from the title. r108/ and torque_score/ have not changed since 6805b23 (git diff, only the r1 log was added). I compared q2 with r108/r3_code_to_code.py line by line: the only edits are the three declared ones plus the two thresholds in finding 2. I ran nothing.

FINDINGS
1. T_s and E_cc measure different things (R110.md:13-15, 25-29, 63-64, 73; q1:36-37; q2:46,75).
   - T_s is the error of torque_score's stress route on the full cell torque, including the x-derivative terms. It is measured on the Xiao-layout cells over the whole layout (j 2..16), and its regions are the manufactured field's U<0 zones, not the DNS bubble.
   - Q2 does not call torque_score at all. Its jumps come from np.gradient of uv plus linear x-interpolation across Xiao columns about 0.21 H apart.
   - The truncation of that path is never measured, so it sits inside E_cc and is counted as "code-to-code".
   - So P2 ("floor set by the codes and not by the tool") compares unlike quantities. F = max(E_cc, T_s) is a max of two unlike measures under shared region names.
2. Two thresholds appear only in the script.
   - Per-station E_cc needs at least 2 cells (q2:103).
   - The x/H 4 flag needs at least 2 other stations (q2:106).
   - §6 lists only the 5- and 3-cell minima. A per-station rms over 2 cells, normalised by its own rms(J_K), can be very large.
3. One a missing (q1:57). If one value of a gives NaN (fewer than 5 cells) and the other does not, nanmax quietly uses the other.
   - Reading A: T_s is the max over the a values that are available.
   - Reading B: the region is "not evaluated" (R110.md:29).
   - This matters in practice. In r1_manufactured.log, a=8 shear had 5 or more accepted cells in only 2 of 29 layouts. So T_s(shear) may rest on a=3 alone (about 0.005), not the 0.058 level.
4. Which cells count in Q1 (common.py evaluate, ok flag). A cell counts only if it passes the viscous-share test of the vorticity identity, which R110:20 says does not close at this spacing. The text does not say that this filter decides Q1's cell set.
5. Seen before freeze, not declared in R110.
   - discriminator/torque_reference_design.md:46,96 records Krank-Xiao rms profile differences (uv 0.0003-0.0020, N 0.0008-0.0021). The prior 0.1-0.3 was built from them.
   - P3 (F < 0.30) and the 0.15/0.30 lines were therefore set with Q2's inputs partly in view.
   - P1 is declared semi-blind and is close to certain given the medians already seen (log: 0.0046-0.0579).
6. Silent drops and a crash path in Q2.
   - Krank cells whose Xiao value is NaN (below Xiao's first fluid point) are dropped with no count (q2:76).
   - If a station has no cells, `br` is undefined (NameError) or left over from the previous station (q2:83).
7. The "2F" sentence (R110.md:71-72) follows from the triangle inequality only for a jump error on the same cells with the same rms(J_K) normalisation. It does not need F < 0.30, and it says nothing about torque_score's E.
8. The stop rule (q2:84) pools all points and only catches a global sign flip. It is adequate as declared.

CONDITIONS (to be committed in R110.md before the run; the coordinator diffs the scripts)
C1. State that T_s is the stress-route truncation of the full torque on manufactured regions over the whole Xiao layout. State that the truncation of Q2's own path is not measured and is included in E_cc. Reword P2 and §3 bullet 3 to match.
C2. Declare the 2-cell per-station minimum and the flag's 2-station requirement in the text.
C3. Freeze reading A or reading B for a missing a. Make q1 print which a set T_s.
C4. State that Q1's cells are selected by the viscous-share filter.
C5. Add the discriminator's profile differences to the SEEN list.
C6. Make q2 print the cells dropped per station and region, and handle a station with no cells.
C7. Qualify the 2F sentence as in finding 7.

WHAT THE RESULT MAY CLAIM: E_cc,R, E_cc,N and E_cc for Xiao alph10-9-3036 against Krank at Re_H 5600, x/H 1-4, on the Q2 cells. T_s on manufactured fields on that one layout. F and its class under the frozen lines, screen-grade.

WHAT IT MAY NOT CLAIM:
- Anything about the other 28 hill cases, CREST, Coleman, other Re, or x/H outside 1-4.
- That E_cc is noise. It includes the reattachment difference (4.39 against 5.03) and Q2's own interpolation and differentiation error.
- That T_s bounds Q2's error.
- That F is a floor for the full torque. Call it "the level of disagreement between the two DNS references for the jump proxy", not a noise floor.
- Anything about a closure.

NOT CHECKED: I ran no script, by design. I did not check the Xiao IB first-point heights against Krank wall + 0.05 H at x/H 1-4, or how many cells survive at each station.

Files: /home/user/transition-research/reports/turbmom_results/R110.md, /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/r110/q1_truncation.py, /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/r110/q2_code_to_code.py, /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/r108/common.py, /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/r108/r1_manufactured.log, /home/user/transition-research/reports/turbmom_ops/discriminator/torque_reference_design.md