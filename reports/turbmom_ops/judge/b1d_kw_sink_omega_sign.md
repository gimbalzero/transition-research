JUDGE REPORT  mode=AUDIT  item=B1D k-omega sink rows, unsolved free stream  commit=14b20bd8

**VERDICT:** Published scores UPHELD. The finding is UPHELD WITH LIMITS: the defect is real and worse than the page says.

**1. One solution; the published value rests on it (decides).**
- **Cause, missed by the page:** the solver's ω variable, φ = ω^(-1/2), is zero or negative at 2 to 3 nodes in the AVX2 start-1 states on 200, 400 and 800 intervals (down to -1.2e-2). ω is undefined there. The code clips φ, so those nodes act like a wall. These states are not k-ω solutions.
- **Published class:** both starts have φ > 0 off the wall on 200 to 3200 intervals.
- **My own solver** (unknowns ln k and ln ω, own grid) reaches one state from either class:

| | Re_θ | H | Peak ν_t/ν |
|---|---|---|---|
| Mine, 2000 nodes | 467.887 | 1.44489 | 19.5 at y+ 789 |
| Published, 400 | 468.018 | 1.44486 | 19.15 at y+ 796 |
| Published, 3200 | 467.877 | 1.44488 | 19.45 at y+ 791 |

- (limits) My 4000-node runs did not converge. The 2000-node runs stalled at step sizes of 3e-6 to 9e-6.

**2. Both verdicts stand: fail.** Re_θ misses by 21.6% (band 3%) and H by 6.2% (band 1%). Values from either class, either start and any grid, false states included, span 467.88 to 468.47 and 1.4447 to 1.4449. None changes a verdict.

**3. The page does not contradict itself (minor).** 1.3e-6 is the largest over all grids and comes from 1600 intervals. 7e-11 refers to the 200-interval solves only. "These two" is ambiguous.

**4. Other published answers.** I replayed all k-ω and SST wall parts except injection/suction, on both classes, and tested the sign and collapse of φ and k.
- **AVX-512:** 174 of 174 parts identical to the records. Only the three known KKH CP3 coarse solves collapse, below their accepted pairs.
- **Emulated AVX2:** the same three, plus this part. No other accepted or check solve is affected.
- **Similar edges:** the three sink cases, for k-ω and SST. All are clean on the published class.
- **S-A:** has no ω. Part B covers it on AVX-512; I did not scan it.
- **Version 1:** algebraic, so not exposed.
- **k-epsilon:** tests the residual at every solve and has a floor on k. Its audit found at most 1.6e-5 in the records.

**5. Correction to my earlier rulings (decides for future runs).** I wrote that the held test catches false states and that correction size is the evidence. That is wrong here: these states have corrections of 3e-12 to 1e-7. The ω residual also reads about 1e-22, because its terms use the clipped φ. Only the k residual at a neighbouring node showed the fault.

Future runs must satisfy, before a value is accepted:
- k and the ω variable are positive at every interior node, on every solve a record rests on;
- the residual is evaluated on the actual unknowns, not clipped ones;
- acceptance does not rest on the correction or its shift alone.

Starts and free-stream values need no change on this evidence. Past results stand regardless.

**6. Sentence:** "On an emulated AVX2 machine, one start of k-ω at K = 2.75e-6 gave states with an invalid ω that the solver called converged; the published values come from valid states, and both rows fail either way."

**MAY NOT CLAIM:** that the held test excludes false convergence, or that the k equation alone was at fault.

**NOT CHECKED:** a real AVX2 machine; S-A and k-epsilon re-solved; free-shear and other sealed records.

**DISCLOSURES**
- To skip injection/suction, my script loaded those two record files and read their row names. Nothing was solved or shown.
- One over-wide search matched other sessions' output files and showed only session metadata.
- My temporary directory is removed.
