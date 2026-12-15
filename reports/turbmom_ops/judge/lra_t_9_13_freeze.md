# Judge report (verbatim): DERIVATION, DERIV_LRA_T 9.13 (a‴ freeze), commit 85f47b0 (2026-12-15)

JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T 9.13 (rival a‴ freeze)  commit=85f47b0
VERDICT: ACCEPT WITH FIXES
Reason: the SEEN list is complete. But at this commit rule 2 can no longer return PASS or edge, and 9.13 does not say so; it also misstates how outcomes map to verdicts, and leaves several forks in fp75 and in the FAIL attribution. Each needs a text or script fix before any frozen run starts.

I did not re-litigate the owner's A6 override.

FINDINGS (most serious first)

1. The outcome is already settled and 9.13 misdescribes it (DERIV_LRA_T.md:1164-1167, 1185).
   - Take coarse = 0.3398, which is seen, and δ = |fine − coarse| ≤ 0.02·fine.
   - PASS needs fine − δ ≥ 0.37. That is impossible: fine − δ ≤ 0.3398.
   - Edge needs fine + δ ≥ 0.37. Within the 2% limit, fine ≤ 0.3467 and fine + δ ≤ 0.354, so this is impossible too.
   - The only reachable headlines are FAIL, or UNCONVERGED/invalid (rule 1 or rule 2).
   - "FAIL unless the fine run moves κ by more than +8.9%" is therefore wrong: a +8.9% move gives UNCONVERGED, not PASS.
   - "May claim: the formal verdict … against [0.37, 0.43]" overstates what the runs test. They can only confirm FAIL or report non-convergence.
   - This must be stated, and the may-claim narrowed to match.

2. A sketch number is the basis of the frozen prediction.
   - 0.3398 and the −3.7% come from sketch_a3_kappa.txt and are used at lines 1166 and 1170.
   - The owner allowed that sketch on the terms "It sets the priority of the paper work, nothing else" (NOTES.md 02:37-02:38).
   - lines.md:71-76 says sketch numbers are never cited as evidence.
   - Because the headline is already fixed by finding 1, the frozen coarse κ will in effect reproduce a sketch number. 9.13 should state this conflict and how it is resolved.

3. fp75 does not implement everything 9.13 scores.
   - Rules 3-5 are evaluated only if the headline is PASS or edge (fp75 lines 59-74). On a FAIL, it reports no rule 3-5 outcomes, labels or relative moves. But 9.6 says "the outcome of each is reported", and 9.13:1168-1171 makes rule 3-4 predictions that fp75 cannot score.
   - "ξ_max = 60: a few per cent expected" is not a falsifiable number.
   - fp75 accepts fine2 and fine3 copies and uses "the first valid" in name order. Neither 9.11 nor 9.13 defines those copies, which leaves a fork.
   - It does not check the commit SHA in the log or the run settings (n, NT, NPSI, NR, C_s). It trusts the file names.
   - It parses "g change" from a log printed to one significant digit (.0e, fp67:90), so values near 1e-8 are rounded before the test.
   - I confirmed that the κ fp75 computes is the same formula as fp63_kappa.py.

4. The C_s prediction and the A7 weight in the FAIL list rest on incomplete reasoning (1169, 1177).
   - "Under 1% because I_A7 ≈ 1.5% of I" ignores the role of C_s in G7 in the Lyapunov operator and in η_A7.
   - The 9.11 corrections say A7 dominates η at small s.
   - For a″, I_A7 was similarly minor, yet C_s −24% moved κ by +6.6% (9.7).

5. The "What a FAIL will name" section is incomplete and overclaims (1173-1180).
   - It omits A2′, A7′ (whose size is unknown, per the 9.11 corrections), ξ_max and the numerical error.
   - The A1 evidence (fp76) concerns the operator response, which a‴ does not use (9.10:1862).
   - "It is the only candidate that also gives A6 a well-posed fuller version" contradicts 9.12 step 2(b) [EXACT]: "cannot give a scale-free, well-posed fuller version. It can only move the edge". It also does not rule out (a).
   - The A6 evidence covers τ ≤ 0.5, where g ≈ 0.95, which is a small part of ∫g, whose half-life is 2.4-2.7.

6. Part of the 9.11 corrections is still open against the lessons.md rule.
   - lessons.md:128 says "none is frozen with an unknown size".
   - The override covers A6 only, yet A7′ (corrections, 1946-1947) is frozen with an unknown size.
   - The author's clause at lessons.md:130-133, flagged as unapproved, is still in the file, although 9.13 says lessons.md is unchanged and the rule stands.

7. The override record is not where it is said to be. At 85f47b0, NOTES.md has no entry for the 03:18 decision: its last entry is at 03:16, and this commit changes only DERIV. The decision is recorded only in 9.13.

8. The freeze commit is ambiguous. The heading says "FROZEN" but line 1193 says "FROZEN on the judge's acceptance". No commit SHA is named that run logs must postdate.

9. Minor: 9.13 replaces the A6 row, and it is unclear whether the label-frame definition from the corrections (1940-1941) still stands.

WHAT THE RESULT MAY CLAIM: whether the fine pass confirms the already-seen coarse FAIL of the scalar-memory closure (A1, A2′, A6 untested, A7 with calibrated C_s, A7′, W) at the frozen settings, plus the κ values of the unseen alternative runs as information.

WHAT IT MAY NOT CLAIM:
- a blind or post-freeze prediction of the headline;
- that A6 or A7′ was measured;
- a test of the LRA;
- an attribution of the FAIL to any single assumption;
- that the 9.12(b) wall step is the only route to a fuller A6;
- that C_s has a small effect, unless cs0195 and cs015 show it.

NOT CHECKED:
- I reran fp72 with verify_logs (OK). This reproduces only the default a″ log. The a‴ logs (_a3_n4000 and _a3_n8000) were read, not reproduced.
- fp75 was not run, because no frozen logs exist.
- HEAD has moved past 85f47b0 (commits 2b0d03c..5f0089f, "9.13 freeze on hold"). I did not judge them. I checked that the DERIV lines I judged (1-1194) are unchanged.

Files: /home/user/transition-research/reports/turbmom_ops/first_principles/DERIV_LRA_T.md, /home/user/transition-research/reports/turbmom_ops/first_principles/fp75_verdict_a3.py, /home/user/transition-research/reports/turbmom_ops/first_principles/sketch_a3_kappa.txt, /home/user/transition-research/reports/turbmom_ops/lessons.md, /home/user/transition-research/reports/turbmom_ops/first_principles/NOTES.md
