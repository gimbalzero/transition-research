JUDGE REPORT  mode=GATE  item=B1D free shear, S-A and SST  commit=302b15d0, merged 0ab6ea42

VERDICT: FROZEN WITH LIMITS. **S-A and SST may be solved once on the five rows at 0ab6ea42.**
Accepted states are true solutions, and the merge changes no solver, scorer or adapter code.

FINDINGS

1. **decides: no false convergence.** I ran off-row cases with both starts and a residual that uses no Jacobian: mixing r = 0.3 (S-A, SST) and plane jet and plane wake with one constant changed.
   - Residual is at most 6e-11 of the equation's largest term. Node by node, only plane-jet S-A momentum in the outer tail, where f vanishes, exceeds rounding.
   - My Newton correction, with node-relative steps, is at most 2.4e-11. I ran it on mixing (also r = 0.45), plane jet and round jet.

2. **decides: my own solver agrees.** It imports nothing from the repository. Both starts agree with each other.

| Off-row case | Mine (finest grid) | Theirs (n = 3200) |
|---|---|---|
| Plane jet S-A, CB1 0.15 | 0.158936 | 0.158935 |
| Plane jet SST, SW2 0.95 | 0.109468 | 0.109458 |
| Mixing 0.3 S-A | 0.068225 | 0.068228 |
| Mixing 0.3 SST | 0.070587, still falling (first order) | 0.070551 |

3. **Earlier conditions: met for S-A and SST.** The solver file is the one judged at 2ffc6a8b. On section 8:
   - *Row flows at fixed levels:* accepted. No S was printed, and items 1 and 2 cover changed constants.
   - *No manufactured set at r = 0.6:* accepted. r enters only through the edge values, the exact check passes at 0.6, and the codes agree at 0.55 and 0.65.
   - *r = 0.65 and 0.85:* k-omega only. S-A and SST agree within 0.03% there.
   - *SST plane wake high f, S:* already ruled a test artefact. The adapter excuses exactly these two S-A/SST lines.

4. **decides: SPEC section 4 is followed**: starts, ambient levels, domain doubling, repeats on failed checks, going on to 3200.
   - `minor`: the solver tests "laminar" on the base grid only. The runner passes the accepted grid's value and the scorer tests that.

5. **decides: difference check passes.**
   - All three parents are in. Against 19e1a33, src/ and tools/ gain only the four files you name. The free-shear files equal 302b15d0.
   - At 0ab6ea42 `exact`, `mms` and `mms_limiters` replay OK, and the adapter and guard tests pass (136).
   - The adapter reads section 8 as passed for both models on all five flows. Largest code difference 0.035%.
   - r = 0.3 SST runs through the runner.
   - 66cb525 touches one test file and `lessons.md`.

6. **limits: how to launch.** There is no free-only switch. `start --model sa sst` also lists the wall rows, which were already solved and would be refused.
   - Use `part --solver free --index` 0, 1, 2, 4, 5 for each model, with a fresh `--out`. Indices 3 and 6 are the unscored round wake and r = 0.9.
   - The permission must name 0ab6ea42 and that `--out`. Any later commit needs a new permission.

7. **limits: publishing.** The adapter refuses a document in which a listed model lacks any scored row. Until k-omega has its free rows, it cannot share a document with these two unless all free rows are left out. Decide this before opening any value.

MAY CLAIM: S-A and SST scores from verified solutions, with a second code within 0.1%.

MAY NOT CLAIM:
- a blind test: these rows were solved in development, and older results were seen;
- anything about k-omega;
- that the ambient and domain procedure has a second code.

NOT CHECKED:
- `compare` and `spec` were not replayed, because they solve rows. The page says the S-A and SST parts were replayed on two processors.
- `mms3` and the residual log were read, not replayed.
- Not run: `test_turbmom_b1d_free.py` (it solves a row), `test_b1d_v1_tools.py`, `check_repo`.
- Whether the existing wall records merge with the new ones: I opened none.
- My own solver did not cover the round jet or wakes, and is not committed.

No row was solved, and no target or band was opened. My worktree is removed.
