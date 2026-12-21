JUDGE GATE 3d_baselines_plan rev2  mode=GATE  item=reports/turbmom_ops/plans/3d_baselines_plan.md  commit=ac19a16 (branch claude/3d-baselines)

WHAT I RAN
- Checked the gate copy against ac19a16 for every file changed since 210273a: all are byte-identical.
- Read `git diff 210273a ac19a16` for the plan, the survey and both drivers.
- The survey exception on main (12103e0) is identical to the one at ac19a16.
- Recomputed the L17 code-to-code gaps and the L9 to L17 changes from `ref/force_convergence_{sa,sstv,w06}.dat`.

THE FIVE REQUIRED CHANGES
1. Met, with one leftover. plan:77-82 now sets a fixed retry ladder: (1) CFL 50 with lin8, (2) CFL 20 with lin8, (3) CFL 10 with lin25. Each attempt restarts from free stream, the first converged attempt is the one scored, and failing all three means NOT VERIFIED. `run.py:48` is corrected. The leftover: plan:53-54 still says "CFL starts at 50 ... and is raised only if the run is stable", and plan:132 still allows a "deviation (CFL, ...)". Since the cap is 8000, a CFL raise inside an attempt can decide whether that attempt converges before the cap. The driver keeps CFL fixed (`CFL_ADAPT= NO`, `--cfl`). The binding reading is section 4, the section marked frozen: each attempt runs at its ladder CFL. That reading is carried as a limit below.
2. Met. plan:108-109 says a split unresolved means C_D,p and C_D,v are not scored and that model-level is NOT VERIFIED. plan:107 says C_D,v is divided by 1.5.
3. Met. The survey on main (lines 72-74) now covers C_D, C_D,p, C_D,v, C_L and any quantity that moves more than 2%. The label at plan:16 and section 7 are consistent with it. The old claim that C_L and C_D,v "converge fast" is gone. plan:124-125 still says the exception "is asked" for. That wording is stale now the extension exists, but it opens no fork.
4. Met.
   - `mesh.py:12` now gives j = 25..65, 49..129 and 97..257 (1-based). This agrees with the code's x = 0 and x = 1.5 argmin (0-based 48..128 at 177) and with the grid nesting.
   - plan:8 no longer claims "all 8 made".
5. Met as to the numbers. The quoted L17 gaps match my recomputation:
   - SA: 0.83 / 0.83 / 1.67 / 2.94%
   - SST: 0.97 / 2.23 / 1.90 / 3.12%
   - W06: 0.53 / 1.24 / 0.06 / 2.92%
   One text error is new. plan:101 says the floors "bind only where the two codes happen to agree closely (C_D, and W06 C_D,v)". In fact the floor also binds for SA C_L, SA C_D,p, W06 C_L and W06 C_D,p, because each of those gaps is below its floor. The criterion max(s, f|m|) at plan:94 is explicit, so this opens no fork. It is a misstatement only.

MINOR (no fork)
- plan:122 gives C_D,v moving "+2.2% to +4.4%" for SST and W06. Divided by the L9 value, SST FUN3D moves +4.5%. The 4.4% figure holds only when divided by the L17 value. This does not change the outcome.

VERDICT: FROZEN WITH LIMITS

LIMITS TO CARRY
- CFL within each attempt is the ladder value of section 4. A run that converged only after a CFL raise, or after any step outside the ladder, is a deviation. The AUDIT will flag it and will not count it as a first-attempt pass.
- The plan verifies code to code on identical grids, and none of its numbers is grid-converged. Every force number (C_D, C_D,p, C_D,v, C_L) carries the exception label unless its own SU2 L9 to L17 change is within 2%. None of these numbers may enter the bar or a physical claim.
- The k-omega f_beta term (3-D only) is unverified. The diagnostic build that switches it off lies outside the frozen patch set and is not scored.
- The SA f_t2 option and the inflow turbulence values rest on TMR flat-plate practice only, not on the 3DB page text.
- C_L and C_D,p do not separate the models. Only C_D, and C_D,v at L9, can support a model-specific statement.
- The floors were chosen after the published gaps were seen (declared). plan:101 misstates where they bind.
- The full driver, the convergence logic, the retry handling and the C_D,v integration are written after the freeze. The AUDIT must diff them against sections 4 and 6.

NOT CHECKED: any SU2 run (none exists); the mesh port beyond the docstring and the WALL_J line; the TMR web pages beyond the committed text.