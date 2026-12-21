JUDGE GATE 3d_baselines_plan rev1  mode=GATE  item=reports/turbmom_ops/plans/3d_baselines_plan.md  commit=210273a (branch claude/3d-baselines)

VERDICT: NOT FROZEN
Six of the eight required changes are fully met. Two forks remain that could change the verdict: what happens after a run fails to converge or diverges, and how a "split unresolved" C_D,p is scored. Two text fixes are also still owed. All the fixes are small.

WHAT I RAN
- Checked that the gate copy matches 210273a byte for byte: plan, the run/mesh/flat-plate drivers, the README and patch 0002 are all identical.
- `sha256sum -c` on data/tmr_bump3d: every file OK. The two patch hashes match `cost/su2_build_info.txt`.
- Read all six cost logs.
- Recomputed the code-to-code gaps and the L9 to L17 changes from `force_convergence_*.dat`.
- Matched the FUN3D "4000_QUAD" wall nodes to the CFL3D cp_surface nodes by coordinate, using `python3 -I`: 5305 matched, max |dx|,|dy| = 6e-8, none above 1e-6.

REQUIRED CHANGES FROM THE LAST GATE
- R1 met (plan:10-14). The overall statement now requires SA and W06, each on both L9 and L17. SST is reported as an extra.
- R2 met (plan:75-79). The relative change has a denominator, and a run that hits the cap is scored NOT VERIFIED.
- R3 met (plan:103-110, README). The Cp comparison is informational only. Matching by coordinate works on the real files.
- R4 met as a disclosure (plan:37-47). The quoted text matches pages_text.
- R5 mostly met. Logs and build are committed and the timings check out: L17 lin8 2.06 s, lin25 6.5 s, L9 0.29 s. The peak-RSS figures appear only in cost/README.md and in no log.
- R6 partly met. The driver defaults are fixed (run.py:78-80). The wall formula in the mesh docstring is still wrong: `su2_tmr_bump3d_mesh.py:12` still reads `(jdim-1)/4+1`. So plan:8 ("All 8 required changes are made") is not true.
- R7 met, but the stated reason is partly wrong (finding 4).
- R8 met in the plan, but the coordinator's exception does not cover every quantity (finding 3).

FINDINGS
1. Fork: what happens after a failed run, and the LINEAR_SOLVER_ITER=8 question. plan:77-79 says a run that "reaches the cap" counts as NOT VERIFIED. plan:53-54 and plan:122-123 allow CFL changes and "any deviation (CFL, a restart ...)" as long as they are logged.
   - Reading A: the first lin8/CFL 50 run that hits the cap or diverges is final, and the overall statement fails.
   - Reading B: the run is repeated with lower CFL or with LINEAR_SOLVER_ITER=25 until it converges, and the converged run is scored.
   - This matters now. In every cost log, at both settings and both levels, rms[Rho] rises from iteration 7 on (L9 lin8: -0.70 to +1.20 by iteration 11). Nothing says what happens on divergence (NaN), or whether CFL may be lowered.
   - The disclosed 3-iteration agreement does not undermine lin8 as a choice. A converged steady solution satisfies R(U)=0 whatever the inner linear iterations were, and plan:75-77 scores only converged runs. The setting's only real risk is non-convergence, and that runs straight into this fork.
   - The stale comment at `run.py:48`, "same residual history (measured)", contradicts plan:51 and cost/README. It must be corrected.
2. Fork: "split unresolved" (plan:101-102). Reading A: C_D,p (or C_D,v) is not scored, so the model fails "all four". Reading B: it is scored, with a flag. The plan also does not say that C_D,v is divided by REF_AREA 1.5.
3. The exception is narrower than the plan. The coordinator's record (survey_3d_flows:68-74) covers only C_D and C_D,p. The reference data show C_L also moves more than 2% from L9 to L17 (CFL3D: SA +4.6%, SST +4.8%, W06 +4.7%), and so does C_D,v (SST +3.0/+4.4%, W06 +2.9/+2.2%). plan:16 labels "any other number" anyway, without a recorded exception. plan:114-115, which says C_L and C_D,v converge fast, is contradicted by these numbers.
4. The floor reasons are partly wrong (plan:93-95). They are stated to be "just above the L17 gap of the three models". SST's L17 gaps are larger than the floors: C_L 2.23% (floor 1.5%), C_D,v 1.90% (floor 1.5%, and the plan says "0.0-1.7%"), C_D,p 3.12% (floor 3%). The criterion max(s, f|m|) is not affected.
5. The f_beta diagnostic needs an unfrozen build. Patch 0002 has no switch for f_beta (lines 281-296; it has only KW2006_KLIM). So the run allowed at plan:46-47 needs a source change, which plan:55-56 forbids. That run is not scored, so this is a limit.
6. The inflow and boundary-condition values are not in the committed text. The SA, SST and W06 inflow values on the TMR pages are images (pages_text/bump3d_sa.txt:49-52). The SA page says non-default keywords were needed. So nu~/nu=3, Tu 0.0387% and mu_t/mu 0.009 are consistent with TMR's standard values but are not quoted. The same holds for SST's 2/3 rho k in the stress: SU2 adds it (su2_kw06.md:33), and no committed page says whether CFL3D or FUN3D did. On the other side, bump3d_sa.txt:290 says SA-noft2 gives "essentially identical results" for this case.

REQUIRED CHANGES BEFORE FREEZE
1. State what happens after a run hits the cap or diverges. Either the first run is final, or the plan names the allowed retries (CFL values, LINEAR_SOLVER_ITER) and how many there may be. Then correct `run.py:48`.
2. Say how "split unresolved" is scored, and state the 1/1.5 normalisation of C_D,v.
3. Have the coordinator extend the recorded exception to every quantity that fails the 2% rule (C_L and C_D,v included). Then correct plan:114-115.
4. Fix `mesh.py:12`, and the false "all 8 made" at plan:8.
5. Correct the floor reasons (plan:93-95), or say that the SST gaps are larger than the floors.

LIMITS TO CARRY ONCE FROZEN
- Grid-unconverged verification only, done code to code on the same grid.
- The k-omega f_beta term is unverified, and the diagnostic build is outside the frozen patch set.
- The SA f_t2 option and the inflow turbulence values are supported by TMR flat-plate practice only.
- The full driver, the convergence logic and the C_D,v integration are written after the freeze. The AUDIT must diff them against this text.
- C_L and C_D,p do not discriminate between the models.

NOT CHECKED: the TMR web pages beyond the committed text; the SU2 binary; any new run (none exists); the cp_y0 files; the mesh port, which I did not re-check (it was checked at 0cbf168 and its code is unchanged).

VERDICT: NOT FROZEN (required changes 1-5 above).