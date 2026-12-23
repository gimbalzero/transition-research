JUDGE REPORT  mode=AUDIT  item=B1D SSG/LRR-omega residual replay  commit=8ae82193

**VERDICT: UPHELD WITH LIMITS.** The three records rest on solved states. The failing components are exactly zero by the equations coded, and zero is the state the model returns to in every off-row case I tested. A changed reading is legitimate if it is fixed by structure, in the words of answer 2. Opening is allowed on the conditions in answer 4, which are not met yet.

**1. Do the three records rest on solved states? Yes (decides).**

- **Exactly zero, not merely small.** The parts are a superpipe and two annuli: no frame rotation, no azimuthal drive, walls at rest.
  - Mirroring θ to −θ flips U_θ, R_rθ and R_θz and leaves the rest of the problem unchanged.
  - I tested the coded residual off the rows on three pipes and three annuli. With these components at zero, their own equations give exactly 0.0. A mirrored random state gives the mirrored residual, with difference 0.
  - A Newton correction of 1.0 of the node's own value is what a linear equation without a source gives: the full step lands on zero.
- **Nothing they feed is affected (decides).** The other equations have no linear dependence on them (derivative exactly 0 in my test). The effect is at most of second order. At 1e-27 of their family that is far below round-off.
- **The script measures what it says (minor points only).**
  - Its Newton step is full and unlimited, with the constraint bordered in. Its reported sizes are ratios.
  - The size filter leaves out nodes whose terms are below 1e-12 of the column's largest. The page does not say so.
  - It labels the tenfold tighter solve "a check", although the record stores that value. Those solves are clean: at most 1.8e-12 in the other variables.
- **A decaying start could have hidden an instability; here it does not (decides).** The solver's large time step would also converge onto an unstable zero, so decay from start to finish proves nothing. I tested stability directly:

| Off-row case | Largest growth rate of the three components (L/u_τ units) |
|---|---|
| Pipe Re_b 2.6e5, 200 cells | -0.31 |
| Pipe 3e6, 400 cells | -0.25 |
| Pipe 8e6, 200 cells | -0.09 |
| Pipe 1.2e7, 400 cells | -0.14 |
| Annulus ratio 0.05, 400 cells | -0.21 |
| Annulus 0.12, 400 cells | -0.16 |
| Annulus 0.3, 200 cells | -0.13 |

  - I also gave four of these cases a swirl of 20 to 30% of the axial velocity and advanced them in true time on 100 cells. The swirl decayed by a factor of 190 or more, still falling, and the other variables returned to the same solution.
  - This is off-row evidence, not a proof for each row's inputs.
- **Origin.** In my runs these components are zero in every start field. They became non-zero in one of 18 case-and-start pairs, at 1e-202. That fits elimination round-off; I did not trace it.

**2. Is a changed reading legitimate now? Yes, with limits (decides).**

It was written after the numbers were seen. That is acceptable only because it follows from the case's inputs and the equations, uses no row value, and applies to all parts. The page must keep the original outcome ("none is an artefact by the first reading") and state that the change came afterwards.

Exact wording:

> **Symmetry-zero components.** These are fixed by the case's inputs, never by a computed value:
> - plane flows with no spanwise wall velocity: U_z, R_xz, R_yz;
> - cylindrical flows with no frame rotation, no azimuthal drive and no azimuthal wall velocity: U_θ, R_rθ, R_θz;
> - cylindrical flows with no axial drive and no axial wall velocity: U_z, R_rz, R_θz;
> - every other case, the rotating pipe included, and the sink and supersonic solvers: none.
>
> For these components, on every converged solve of every part, the node-residual and Newton-correction tests are replaced by one test: their largest absolute value is at most 1e-12 of the largest velocity (for a velocity) or of the largest normal stress (for a stress). A larger value means "not solved, or symmetry broken"; the part is then reported and judged. Every other component keeps the 1e-6 line and, above it, both conditions of the first reading, unchanged.

- An invalid node in any component that matters is still caught.
- Parts already at or below 1e-6 pass under either reading, because their figure covered all components. They need no rerun.
- The three parts pass on the committed numbers. Every failing equation is U_θ, R_rθ or R_θz, and the largest size is 1.3e-27.

**3. The two check solves of per-wall part 1: nothing that decides the record rests on them (decides).**

- **100 cells (R13 1.9e-4, last node before the outer wall).** It supplies the starting field for 200 cells and a printed grid value. It is not in an accepted pair, and the held-row correction does not include it.
- **3200 cells (R13 1.5e-6).** It supplies a printed finer-grid value, the "finer grid moved" label and a share of the held-row correction. Continuing it to full convergence moves the quantities by at most 2.8e-9 percent, so the label cannot change.
- In both, the R13 residual is below the 1e-6 line. Only the correction relative to R13's own local value is large.

**4. May the wall scores be opened? Yes, after these conditions (decides).**

- **State at this commit.** 65 parts are listed, all identical to their records, with no non-positive node. That covers 25 of 26 parts of run 2 and 30 of 39 of run 1. It covers only **9 of 24** per-wall parts and **none of the 6 added** ones. Those last two groups are the ones whose results count for the two-wall rows.
- **Before opening:**
  1. Part 032 is written.
  2. The replay is in for every part of two hours or less, the per-wall and added parts included. Each is identical, has no non-positive node, and passes the reading above.
  3. The five long parts are named in the repository. I found no such list. If any of them belongs to the per-wall or added runs, say so there.
  4. The reading above, and what follows from a failure, are committed first. A long part that is not identical, has a non-positive node or fails the reading makes its rows "pending the judge". It is not solved again with other settings, and family and total counts are then withdrawn until the ruling.
- **On publication:** the rows of the five long parts carry "node-by-node replay pending" until it is done.
- **Why the long parts may follow.** SPEC's "valid states only" rule asks sealed runs for a check of the signs before opening. For the wall solver I confirmed that check in the code: its limiter keeps every normal stress at 0.2 or more, and s at 0.5 or more, of its previous value. The node-by-node replay goes beyond that rule.
- My earlier conditions on joining and page text still apply.

**MINOR**
- The first reading was committed at ed19e57 before the outcome. The diagnosis script and its results came together in 8ae82193, so the repository cannot show that the script was fixed first.

**NOT CHECKED**
- The replays and the diagnosis were not rerun on the rows; I read the committed lists.
- Stability at the rows' own inputs.
- Pipes above Re_b 1.2e7, or finite swirl on finer grids.
- The sign guarantee in the sink and supersonic solvers' own limiters.
- Which parts are the five long ones, and their run times.
- Part 032 and all later commits on the branch.

**DISCLOSURES**
- I opened no record, target, band or score. I counted record files by name only.
- My cases were off-row; the solver's 2% guard accepted each one, under the flow names I gave it. One screen of `baseline_rsm.md` showed off-row friction values already committed there.
- I also ran the plane, rotating-channel and curved-channel versions of the zero, mirror and growth-rate tests, one case each. They pass, with growth rates of -0.05, -0.02 and -0.05, and they support the wording for those groups.
- My worktree and scripts are removed by exact path. Nothing in the repository was changed.
