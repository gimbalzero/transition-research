JUDGE REPORT  mode=DERIVATION  item=D81 §9 (K2b)  commit=1ee49bb
VERDICT: UNSOUND
Reason: the KILL on "no roll" (and the channel pass when no roll is found) rests on a steady solver that is not shown to be able to leave the 1D state, and several decision forks could change the verdict. K2b may not run as frozen.

What I ran: `tools/verify_logs.py --jobs 2 validation/turbmom_rolls_steady_check.py` (OK at 1ee49bb). I also read rolls_steady.py, rolls.py, the base check and K2a scripts and logs, the oracle composite and its log, and the README of data/couette_dns.

FINDINGS (most serious first)
1. "No roll" is not evidence that rolls fail to persist (§9 decision 1). The 1D base is always an exact steady root of the 2D-3C residual, and K2a shows it is linearly unstable for D81 (g = +0.92 Couette, +1.25 channel). In ptc, the step gives a mode amplitude update a_{n+1} = a_n/(1 − λ dt_n). Here λ ≈ 1.8e-3 per wall time unit for Couette and 6e-4 for the channel. Once dt passes 1/λ (about 550 and 1600), the step is Newton, which returns to the unstable root. dt grows by up to 4× whenever the max-norm residual falls (rolls_steady.py:116-120), so whether a seed saturates or snaps back depends on the residual history and on DT0, DT_GROW and MAXSTEP, not on the physics. The steady check does not test this. Its case 1 has no 1D root (the source removes it), and its case 2 has only the 1D root. "No roll from both seeds" therefore cannot KILL.
2. The same defect gives a false pass in the channel. With no roll, Δ = 0, so decision 3 passes. SURVIVES can then rest on the unstable channel base.
3. The decision has an unresolved fork in precedence. Reading A: a converged channel |Δ| > 1 KILLs even when Couette is UNRESOLVED. Reading B: item 5 (any UNRESOLVED gives no verdict) wins. The coordinator's own expectation makes this case likely.
4. VOID in the channel is not defined. Only "A Couette VOID voids the verdict" is stated. With Couette in band and the channel VOID, one reading gives SURVIVES and the other gives no verdict.
5. The seed-agreement rule "within 2% in composite drag error" has two readings. Reading A: within 2 points. Reading B: within 2% of the value, and with no floor stated. With seed errors of −1.0 and −2.5, A gives agreement and B gives UNRESOLVED.
6. e_1D in Δ is not defined. It could be fact 62's +3.49 or the same-grid C0 at R2. The C0 check allows these to differ by 0.5 point, which is half the 1-point band.
7. Mixed classes across grids are not defined, for example rolls on R1 and no roll on R2, or different seeds selected per grid.
8. Converged is not shown to mean a root. The stop test uses only the update (line 114). There is no final residual check, and clipping k ≥ 0 and the om floor (lines 105-107) is applied after the step. A state with active clipping can pass as converged. The file does not require reporting the residual or the clipped nodes.
9. Seed positivity is not addressed. Base + A·Re(q̂e^{iβz}) at A = 0.5 can make k or om negative, and ptc does not clip before its first residual. The file does not say whether to clip or declare VOID. The scaling of max|v| also has two readings, on the grid or continuous (up to 2% apart at nz 16). The eigenvector also has two possible sources: the K2a base at Re_τ 500, or a recomputed base at 509.5.
10. The bands are not predictions. Couette 0 ± 3 is the ladder band, and |Δ| ≤ 1 point has no stated source. Neither follows from D81's assumptions. I found no sign that they were tuned toward a pass. The band is strict, and the channel already fails at 1D (+3.49). The bands may be used as kill thresholds only. The DNS spread reading uses the Re_τ ≈ 1000 pair. Lee & Moser at Re_τ 501 (centre about 19.94) against Pirozzoli at 509.5 (19.879) gives a spread of about 1% at the row itself.
11. Infrastructure that is not validated:
 - the secant on a turbulent problem;
 - the G-driven channel;
 - the force balance under rolls (the convection term v·Dy u is not conservative in discrete form, so the channel's mean τ_w = 1 holds only to truncation error and is not reported);
 - LU memory at R2 (about 96k unknowns, bandwidth about 480).

WHAT THE RESULT MAY CLAIM (after the fixes): screen-grade only. It may claim the drag of the converged steady state(s) found from the two frozen seeds at the frozen single periods, on the outer increment from y⁺ 100 to the centre.
WHAT IT MAY NOT CLAIM:
- that the state found is the attractor, because its stability is unchecked;
- that rolls exist or not at other periods or as unsteady states;
- that the Couette row is independent, because its inner layer is Couette DNS at Re_τ 500;
- any law evidence.

REQUIRED FIXES
1. Remove "no roll → KILL" for any model whose base is linearly unstable, and remove channel "no roll → Δ = 0 pass". Either such outcomes become no verdict, or the solver is first validated on a problem with an unstable trivial root and a known saturated state.
2. Fix precedence between KILL and UNRESOLVED.
3. Define channel VOID.
4. Define the seed rule with a floor.
5. Define e_1D.
6. Define the grid-mixed classes.
7. Require a final residual threshold and zero active clipping, else VOID.
8. Define seed clipping, the scaling of max|v| and the source of the eigenvector.
9. Report the mean channel τ_w.

NOT CHECKED:
- I did not run new solver tests. My remit allows only re-running committed scripts, so the snap-back argument is analytic.
- I did not check uncommitted runs, because they are not visible to me.
- I did not re-verify the rdt2 b formula or the K2a script.
