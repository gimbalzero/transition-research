# Judge, DERIVATION re-review: DERIV_LRA_T 9.9-9.11 (rival a‴), commit 9981afa (2026-12-15), verbatim

JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T 9.9-9.11 (rival a''', re-review)  commit=9981afa
VERDICT: UNSOUND. Do not freeze 9.11 as written. Every required change below is a text or script change; no new run is needed.
Reason: Most of findings 1-10 are answered. But the freeze quotes the one measured size of A6 wrongly, presents the prediction uncertainty as if it were known, does not say in 9.11 that the A6 gate was replaced after its result was seen, does not record that two of the seven frozen runs are already settled by committed states, and fp75 departs from 9.6 rule 7.

What I ran: verify_logs on fp69, fp71, fp73 and fp74, all OK. I read fp67, memory.py, fp70-fp75 and their logs, both smoke logs, NOTES from 01:17, the lessons clause, and git history (no lra_t or fp67 code change between 03fd7d4 and 9981afa).

RULING ON 1-10
- F1 adequate: C_b = G R^T + δ_b1 U' H R^T_2 follows from 8.5 C = ∫S Q, and the code matches.
- F2 adequate only if A6 is defined in the label frame. The 9.11 A6 row does not say so, and the cancellation is exact only for y'' = y; the off-diagonal differential advection is part of A6.
- F3 adequate: ρ_W reproduces 0.9274.
- F4 adequate: the smoke logs carry no E.
- F5 partly answered (see 1, 3 and 6).
- F6 adequate (fp70 not rerun by me).
- F7 adequate.
- F8 adequate.
- F9 adequate.
- F10 adequate.

FINDINGS
1. The A6 size is misquoted (9.10, 9.11 table).
   - From the fp72 logs at τ = 0.25, m/g − 1 is −4.3% to −12.1% with the shear weight (φ = π/2: 0.772 against 0.878) and −4.9% to −13.3% without it. It is not 5-9%, and at φ = π/2 it already exceeds the 10% threshold.
   - The value is read off a trajectory that diverges at a rate of about 20 by τ = 0.5. It is not a clean measure of A6.
   - It was measured at the a'' R only. The F5 table also named "then the a''' smoke state", and that run was not done.
2. 9.11 "Prediction uncertainty: the sizes in the table above" overstates what is known. A6, A1 and A2' have no measured size. A1 and A2' are listed "not measured" with no reason given under the lessons.md rule.
3. A gate was changed after its result was seen.
   - c7564f7 (F5) said: A6 above 10% means "not frozen; A6 to paper". fp72's own log prints "A6 NOT within 10%: not frozen, to paper".
   - 9.10 replaces the gate, and the lessons.md clause allowing this was written by the author in the same commit (bc8b630). No owner approval of the clause is in any committed file.
   - The reclassification is defensible only as a disclosed post-hoc change. 9.11's SEEN list and label do not record it.
   - 9.10's "energy-weighted decay, which is positive" is an observation, not an exact property: 9.8 notes some a_k(q) < 0, and Σb < 0.
   - 9.10 also leaves open whether the growing directions are physical. If they are, A6 hides real physics rather than repairing an ill-posed problem.
4. SEEN is incomplete.
   - smoke_a3_coarse.npz and smoke_a3_ximin003.npz are committed, deterministic duplicates of the frozen coarse and ximin003 runs (code unchanged since 03fd7d4).
   - The coarse κ, and therefore the headline (unless the fine pass moves it by more than 2%), is already settled by a committed file (lessons.md 2026-12-12).
   - ρ_W fixes the ximin003 move at about −3.7% in κ, i.e. the rule-4 "window-dependent" label.
   - None of this is stated.
   - The ximin003 smoke header does not record the OMP/BLAS thread settings, so "exactly the frozen settings" cannot be verified for that run.
5. fp75 departs from 9.6 rule 7.
   - Rule 5 (alt) is checked only for its 2% distance to coarse, not for whether its point value lies in the band. fp65 checks both.
   - fp75 also stops at the first valid fine copy instead of showing every copy, as fp65 does.
   - Its rule-1 regex fails if E is printed (SHOWE=1).
6. The A7' size measures the wrong quantity. "A7 share of η(∞) ≤ 0.4%" does not bound A7', because A7 dominates η at small s (η ≈ η_A7 + sΣa). That threshold was stated in advance, but 9.11 presents it as the size of A7'.

REQUIRED CHANGES BEFORE FREEZE
1. Correct the A6 figure in 9.10 and in the 9.11 table to the logged range. State that it comes from the a'' R on a diverging trajectory, and that the a'''-state measurement listed in F5 was not done.
2. State that the prediction uncertainty is not estimated for A1, A2' and A6, and give the reason A1 and A2' are exempt from measurement.
3. Record in 9.11 that the A6 gate (c7564f7) was replaced after fp72 printed "NOT within 10%", and that the lessons clause was written by the author at that point.
4. Add to SEEN: the coarse and ximin003 outcomes are settled by committed states, and ρ_W implies the ximin003 κ move. Add to may-not-claim: that those two runs are post-freeze predictions.
5. Make fp75 implement rule 7 for alt (point value against the band), as fp65 does, and commit it before any κ is evaluated.
6. Relabel the A7' entry as the asymptotic share only, not the size of A7'.
7. Put the label-frame definition of Q into the A6 row (F2).

WHAT THE RESULT MAY CLAIM (after fixes): the κ of a scalar-memory, wall-grid closure (A1, A2', A6 declared, A7 with calibrated C_s, A7', W), scored against [0.37, 0.43] under the rules.
WHAT IT MAY NOT CLAIM: a test of the LRA or of an operator closure; that a FAIL refutes the LRA; blindness; that the coarse and ximin003 runs are new; a constant-free or window-independent result; uniqueness; that A6's error is small.

NOT CHECKED:
- fp70 and fp72 were not rerun (time); fp72 was read from its committed logs.
- The channel 0.38-0.39 source was not re-located. Pipe 0.421 ± 0.002 is confirmed in data/superpipe_mckeon2004/README.md:43.
- The helper-branch partial logs of the a'' fine pass were not read.
- Whether κ was ever evaluated from the committed smoke states cannot be verified.
