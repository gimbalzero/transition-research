JUDGE REPORT  mode=AUDIT  item=S-RENEW  commit=9ff777e
VERDICT: The run is UPHELD. The reading "undecided" is NOT UPHELD as stated: the text frozen at b8ca828 gives a fail for N, at Re_τ0 500, not at N = 2.

1. **Run as frozen: yes.** b8ca828..31d7f82 adds only the output file. All printed marks follow from the printed numbers. My own equal-lives code gives the same fine-grid values:

   | Re_τ0 | N | L1 | L3 |
   |---|---|---|---|
   | 1140 | 1 | 0.657 | 0.391 |
   | 2000 | 1 | 0.683 | 0.344 |

   At N = 0.5 it gives L3 = 0.162 and 0.161. The peek changed nothing in the committed files.

2. **N = 2: "no verdict" is right.** You may add only that all eight values are 0.67 to 0.77, over four times the line, and unconverged.
   - **decides. Re_τ0 500, N = 1.** L3 is 0.295 to 0.296 on both grids and ages, marked "fails". L3 says "any N up to 2", and the data list includes Re_τ0 500.
   - The sentence "N = 4, Re_τ0 500 and the control are printed, not judged" was in the earlier versions. It was **deleted in b8ca828**, before the run, without notice.
   - The author exempts Re_τ0 500 by that deleted sentence, yet judges the control it also exempted.
   - Read literally, N is dead for the pipe. Read with the deleted sentence, N is undecided and the control unjudged. The frozen text governs. Record the ambiguity.

3. **Control: earned, within limits:** median inputs, two Reynolds numbers, local inviscid theory, isotropic rebirth, life 0.38.
   - *Life value (my runs, after the fact):* at 0.30, L1 at N = 1 just passes (0.741, 0.774), but L3 still fails (0.31, 0.26).
   - *S-V2-1* did not lack azimuthal shear; it had too much. With the simulated shear its miss at N = 1 shrinks from 0.36 to about 0.67, and N = 0.5 comes inside. So the wrong shear explains part of the miss, not all.

4. **Close N: agreed.** Grounds: this L3 failure, plain shear, HOM12 and most of the blind battery, and a start 17 to 20% low. A finer grid is not worth it.

5. **Register.** The three paper comparisons are already in the coordinator's 152. With +6, M = 158.

NOT CHECKED: N's own law was not recomputed; what the helper saw.

---

JUDGE REPORT  mode=AUDIT  item=V2 route A screen  commit=978eb66
VERDICT: UPHELD WITH LIMITS. The screen fails by its lines. Closed for these data, not for the class.

1. **Order and replay: sound.** The plan (d3b27df4) precedes the script and is unchanged. The log reproduces exactly (run serially). The edits look harmless: one enforces the plan, one meets its accuracy limit. The first run was not committed, so "verdicts didn't change" is the author's word.

2. **The bound is not a weighting artefact.** All seven sources separately ask for a negative g3*, and without the bound the window is narrower.
   - **The scan does not carry the claim alone (limits).** It has a hard edge at the sources' range and three P/ε values. I searched from the other side, with my own equations confirmed by their tool:

   | Keeps | b_11, b_22, b_12 | Outside the range by |
   |---|---|---|
   | R = -1 only | 0.154, -0.227, -0.156 | **0.27 sd** |
   | both ends | 0.089, -0.121, -0.167 | 1.6 sd |
   | both, pipe ≥ 0.40 | 0.088, -0.098, -0.172 | 1.9 sd |

   - So the lower end alone is nearly compatible with plain shear. Both ends together are not.
   - "Your window needs b_12 = -0.217" holds for my borrowed point only. In general the price is b_11 too small.
   - The sd of b_11 (0.049) is inflated by one run (0.319); without it the distances are larger.
   - *minor:* the published set also fails the +0.35 end (+0.12 to +0.14).

3. **HOM12: right for this class.** With b axisymmetric about the rotation axis, every rotation term linear in W vanishes. It is not true of terms quadratic in W or of rotation-dependent coefficients.

4. **May be claimed:** no admissible refit to these seven sources passes; the form cannot hold both ends with a measured plain shear. **Not:** that the class is closed in general. Quadratic terms, P/ε varying with rotation and rotation-dependent coefficients stay open.

5. **Register: 9 is right. M = 152 + 6 + 9 = 167.** S-V2-3's control (3 by its own plan) is not in the registers I read; if still owed, M = 170.

NOT CHECKED: HOM14 and Brethouwer errors beyond the replay. No closed file was opened. Worktrees removed.
