# Judge GATE: R118 (rev1)

JUDGE REPORT  mode=GATE  item=R118  commit=959aded6 (re-gate of bcdedff)
VERDICT: FROZEN WITH LIMITS
All seven required changes have been made, and nothing else changed after the fact. The new CPQS band and the restart rule leave no choice that could change a row's verdict, apart from the limits listed below.

What I ran: `git diff bcdedff 959aded6` on R118.md, the inventory and the whole tree (the only other code change is a filename-skip fix in `validation/turbmom_su2_tmr_flatplate.py`, which does not touch R118). I read `turbmom_couette_poiseuille.py`/`.log`, `coleman2017_table1.dat`, `tools/run_resumable.sh`, the solver signatures in `sigma.py`, `komega.py`, `sa.py`, `bl.py` and `numerics.py`, and `scorecard._job_ext`/`_inflow_kw`. I grepped every committed log for Cheng and Sillero outcomes.

CHECK OF THE 7 CHANGES
1. SEEN per column (R118.md §7, §1). Done. The counts are correct: c1 57 with 5 blind (Sillero); k-ω 44 = 57 − 16 Cal-u + 3 CPQS, with 9 blind (Sillero, Cheng); S-A 53 with 5 blind. The other Cheng logs (R89, R92, R93, R96, D37) score other lines' candidates, not these columns. The Sillero logs (D33-D36) are profile diagnostics with no model C_f. I found no SEEN entry missing.
2. CPQS (§3.4). The targets match R32's `dns` dict exactly. The Re 6000 interpolation and Re 12000 extrapolation check out with the right signs. Re_τ = Re(2P)^½ gives 281.4, 526.2 and 1004.6, all verified.
3. Convergence (§4). Every iterative solver returns `iters=it+1`, and `numerics.cap` returns the default cap under the default state. "Below cap" therefore has one reading. A solve that converges on its very last iteration counts as not converged; that is conservative but unambiguous. `_SIM_STOP` stays None.
4. k-ω ZPG. `closure="komega"` only, which matches `scorecard._job_ext` zpghi. For c1, `_inflow_kw` returns {} because the closure is "principle", so that call is also unambiguous.
5. Long runs. Fresh restarts only, at most 3 launches counted in `.runs`, deviation declared. The jobs are deterministic (threads pinned to 1), so a relaunch cannot pick an outcome.
6. X = 54 and the round-wake path are disclosed as chosen with outcomes in view (§9.7, §3.5).
7. The reading is labelled in-house interim, and the SU2 S-A and k-ω path is acknowledged with a reason (§9.1).

LIMITS (the write-up must carry these)
1. **CPQS quantity and band chosen with outcomes in view.** The switch from P ±3% to Re_τ ±3% (about ±6% in P) was made with R32's numbers in view. Those were c1 at −0.9/−1.5/−5.4% in P and k-ω 2006 at −7.9/−7.0/−9.6% in P, which is about −4.0/−3.6/−4.9% in Re_τ. §5 shows these numbers, but §9.7 does not list this choice. Under R32's k-ω numbers the headline k-ω rows fail either way, but the margin is only 0.6-1.9 points. The c1 CPQS rows are Cal, but they now fall inside the band where Re 12000 did not before. Treat this as declared, not blind.
2. **CPQS targets are not exact.** The Re 12000 target is a linear extrapolation from one code, with no spread between codes. At Re 6000, code A and code C differ by 1.6% in Re_τ, about half the band. The Re 3000 target is not at "exactly zero" stress: the dat file shows residuals of −2.8e-4 to −1.2e-3, which is about 0.2% in Re_τ.
3. **Restart fork.** A kill inside a running container (for example OOM) writes "DONE exit 137", and `run_resumable.sh` does not relaunch it. The reservation only covers relaunches after a container restart. I will audit such a kill as "solver failure, not passed".
4. **Two-level check only.** For marches, the two-level check is the only numerical check; non-convergence of the per-step Picard loop is not tested.

WHAT THE RESULT MAY CLAIM: per-column pass counts, per row and per data set, as an in-house interim reading under the v7 never-seen standard. Only Sillero (and Cheng for k-ω) may be called blind.

WHAT IT MAY NOT CLAIM:
- any bar, tier or README change;
- SU2 or 2-D/3-D results;
- goal.md's forward test (drift and sensitivity are still owed);
- anything about separated flows;
- a head-to-head ranking of the columns, because their row sets differ (57/44/53) and so does their SEEN status;
- blind status for any row listed in §7.

NOT CHECKED:
- No scripts exist yet, so nothing was replayed.
- Clause-b evidence beyond what I checked in the first gate.
- Whether R32's k-ω implementation matches `SG.parallel_komega`.
- Whether the six ZPG and six APG jobs are really the only ones over 15 minutes.

Verdict: FROZEN WITH LIMITS. No changes are required before launch. The write-up must carry limits 1-4.
