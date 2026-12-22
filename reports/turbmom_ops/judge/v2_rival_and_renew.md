JUDGE REPORT  mode=DERIVATION  item=V2 rival foundation  commit=71f5eaf
VERDICT: UNSOUND as written. The exact core is right. Statement N (the "ending rate" law) is not supported as claimed, and it conflicts with the page's own E6, E7 and no-go 1.

`checks.py`, `ceiling.py` and `along_k.py` reproduce with zero differing lines.

FINDINGS
1. **decides. N misses the data that kill equal lives.**
   - The page's best N value is 0.284 (`along_k.out`), against a ceiling of 0.281. It never says so.
   - With the age quadrature corrected I get 0.290 steady, and 0.272 when births grow at 0.1 S.
   - The data end at 0.326, 0.292, 0.314, 0.308 (Tavoularis & Karnik) and 0.320, 0.309, 0.318 (Rogers & Moin).
2. **decides. N breaks E7.** "Every closure must obey this", but isotropic rebirth does not. With stream-invariant modes and equal B = 0.16 (Ω/S = 0.1 and 0.4), `<u_r²>` is 0.82 and 1.78. The `R_ii` in N's rate also contains the rescaled `u²`. Rebirth also turns streak energy into rolls, which E6 forbids. A2's "threatened by" lists only strong rotation.
3. **decides. E2 does not give the rate.**
   - E2 is exact, but it includes sweeping, which ends no life.
   - Linear rather than square-root dependence, one-point `R`, a scalar rate and equal weights are all closures missing from A1 to A4.
   - The repository already says so (`lineD_theory/Q1_replacement_rate.md`, B1 and B2). "Follows from E2" is wrong.
4. **decides. Omitted record: confirmed, and wider than disclosed.**
   - HOM12: rotation effect +0.121/+0.128 against +0.037/+0.039.
   - LOOP11 case E: -51%. It was not blind, and its rate was tied to shear, not to dissipation.
   - Still missing at a3232b0: only 4 of 17 battery rows pass. HOM05, HOM14, HOM20, HOM24 (`-uv` 28% low) and HOM25 (`ww` twice too large) all fail.
   - N is therefore a contradicted hypothesis, not one "left standing".
5. **limits. No-go 1 is right under its premises.** My independent mode solution gives 0.2806 at S t = 4.03. For exponential lives, 0.226 replays (mine, cut at age 12: 0.229). The simulations and most experiments break it; 0.278 does not, and 0.292 is marginal. "Assumption that broke: one life" is too strong: isotropic rebirth or inviscid linearity could equally have broken.
6. **limits. E4's closed forms are right.** "With no closure" is not: they need linear evolution from an isotropic start, and aligned eddies only.
7. **limits. E5 holds only for `k_r = 0`.** Otherwise `ω²` falls by `(k_n/k)²`.
8. **limits. No-go 2 follows as an existence statement.** That the published model fails in the pipe for this reason is inference. The 92 to 108% assumes the model's slow term is kept.
9. **limits. No-go 3 follows for the exact equations,** not for models with rebirth or forcing.
10. **limits. E1's last sentence** holds only without mean shear.
11. **minor.** E3 is correct (sign: `-2(Ω·n) n×u`), but `checks.py` does not test it. The script's "E3" is the page's E5.

E6 and E7 are correct.

MAY CLAIM: E1 to E7 with these limits; the ceiling for its class; "no complete rule survives", which is honest.
MAY NOT CLAIM: that N is derived, survives, or repairs plain shear.
NOT CHECKED: literature and novelty; the flow-class table; `v2_coherence.md`; measurement uncertainty of the shear data.

---

JUDGE REPORT  mode=GATE  item=S-RENEW  commit=71f5eaf
(with difference check at a3232b0)
VERDICT: NOT TESTABLE as committed, at either commit. **SCREEN MAY RUN AFTER CHANGES** 1 to 4 below, applied to a3232b0. No further round is needed if exactly these are made.

FINDINGS
1. **decides. It crashes on the first data read.** `pipe(Re, "0")` passes text into `N*Ub` and raises TypeError. I ran this at both commits. With the number 0 it works.
2. **decides. Horizon.** At 71f5eaf, plane shear at S T = 1.8 gave efficiency 2.8, 3.7 and 7.1 at spans 40, 80 and 160, and the grid check could not see it. **Answered at a3232b0:** S T 1.8 and 2.4 now return no verdict.
3. **decides. Age step: ruling.** Half weight on the end ages is a correction of the quadrature to the stated integral, not a change of law. It may be made before the run, and no halved-step check is needed. Stress ratio at steps 0.04 / 0.02 / 0.01:

   | Case | As is | Half weight |
   |---|---|---|
   | plane, S T = 1 | 0.2576 / 0.2605 / 0.2619 | 0.2633 / 0.2633 / 0.2634 |
   | made-up gradient | 0.1729 / 0.1749 / 0.1759 | 0.1768 / 0.1768 / 0.1769 |

4. **limits. The base state is wrong and normalised away.** At N = 0, N's efficiency is 0.125, 0.119, 0.126 against 0.158, 0.146, 0.148 simulated (15 to 21% low). The plane channel is 8% low. Equal lives are within 6% in the pipe.
5. **limits. N = 2 may give no verdict.** Register medians put total shear times life near 2.4; plane shear stops converging between 1.5 and 1.8. The screen may then be able to kill but not to pass.
6. **limits. Outcome texts overclaim.** "Need no new nonlinear physics" and "A3 broke" do not follow.
7. **minor.** The 8% definition problem is absent: theory and data are both divided by their own N = 0 value. The lines are not derived from data spread. `abs()` hides a reversed stress.

The readers work: pipe and plane on unrotated data, convex on a synthetic file. Calibration succeeds: T = 0.235 to 0.237 (Re 500 and 2000) and 0.316 (plane), in k/ε.

**The pair.** Control against S-V2-1 isolates the shear. N against the control changes both the form and the length of life (about 0.24 against 0.38), so it does not isolate direction.

| Control | N | May be said |
|---|---|---|
| holds | holds | wrong shear explains S-V2-1's stress miss; direction not needed |
| fails | holds | the life matters; form or length unknown |
| holds | fails | N's life law is worse |
| fails | fails | neither the shear nor this life is enough; A2, A3, locality stay open |

**Worth running?** Yes, cheaply, as a kill test and for the control. A pass would not outweigh HOM12 or plain shear.

EXACT CHANGES
1. `screen_renewal.py`, `main`: `pipe(Re, 0)` and `for N in (0.25, 0.5, 1, 2, 4)`.
2. `renewal.py`, `life_along`: replace `np.exp(-age) * W, Q)` by `np.exp(-age) * W * np.r_[.5, np.ones(n - 1), .5][:, None], Q)`. Regenerate `along_k.out` and `test_screen.out`; correct the quoted 0.284.
3. `efficiency`: return `-R[0, i] / (R[0, 0] * S)`, so a reversed stress fails.
4. Page: print and quote the N = 0 efficiencies beside L1 and L4. Replace the outcome texts by the table above plus "L2 or L3 fails: N is dead for the pipe; which assumption broke is not known". State that any no-verdict point means no pass. Enter the register line first.

MAY CLAIM: N fails, or is consistent, in the local pipe and convex-wall response, given simulated inputs.
MAY NOT CLAIM: a prediction, a blind test, which assumption broke, or a version.
NOT CHECKED: no N > 0 or curved result was computed; uniqueness of N's stress iteration; run time; `test_screen.py` was read, not replayed. No scores, vault, injection or run-2 file was opened. Worktree removed.
