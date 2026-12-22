JUDGE REPORT  mode=AUDIT difference check  item=B1D wall solver  commit=e6c85f5

**VERDICT: UPHELD WITH LIMITS.** The numerics are unchanged and the new rules work. One small code change is needed before the logs are tied to this file, and it concerns the sink flow only (finding 1).

I solved no scored row and compared nothing with a target. The injection data and the vault stayed closed.
- The numerical runs were partly on dfa6dbc. From there to e6c85f5 the first solver changes only texts and `gap_mean_failed`.
- For a few minutes three of my processes ran at once instead of two.

## NEEDED CODE CHANGE (name it now)

**1. [decides for sink rows of k-omega and SST] The held test misses ambient solves on an earlier grid.**
- The ambient sequence is settled on the first grid that converges. If the accepted pair lies higher, `records` looks only at grids from the pair upwards.
- I marked every 200-interval solve as bad (off-row sink, SST). At the 0.1% limit the pair was 200/400 and the mark was reported. At 0.03% the pair for Re_theta was 400/800 and **the mark disappeared**.
- The record's `ambient_sequence` rests on those solves, and SPEC counts ambient levels as check solves.
- The risk today is small: the largest sink correction I saw was 2.5e-7.

## YOUR SEVEN QUESTIONS

**Q1. Solve unchanged, correction a pure diagnostic: yes.**
- I compared the full records and finer grids with e624b66 on 51 flow and model pairs (17 flows, no injection). All are identical, and no check failed in them.
- I recomputed the correction with my own Jacobian (central differences), my own solve and my own scales. The residual function is the solver's.

| Off-row case | Code | Mine |
|---|---|---|
| pipe SST, n 800 | 1.17e-11 | 1.18e-11 |
| curved k-omega, n 800 | 2.69e-12 | 2.69e-12 |
| pipe, one node bumped by 1e-4 | 9.790e-5 | 9.789e-5 |

- The shifts agree too: -9.98e-6 against -9.96e-6 in U_b+ for the bumped pipe. The state is not altered by the measurement.
- It is not reliable at an SST limiter switch; see Q6.

**Q2. Failed-check rule: does what SPEC says.** Forced failures, off-row:

| Forced failure | Result |
|---|---|
| tight solve on 400 | pair 400/800, listed once |
| tight solve on every grid | "unconverged" at grid 25600, 7 lines |
| Delta U+, rough tight solve on 800 only | both solves move on together to 800/1600 |
| sink, second ambient value on 400 | restarts from the first ambient value on 800, pair 800/1600 |
| sink, doubled domain of 800 | 800 is dropped from both places, ambient restarts on 1600, pair 1600/3200, named "grid of 800" |

- I did not run a sink domain failure on every grid to the end. The unit tests cover one domain failure, and the all-grids case with the tight solve only.
- [minor] If the *first* ambient value fails, `failed_checks` has no line. The grid still shows as failed in `finer_grids`.

**Q3. Machine faults: closed.**
- I raised ten kinds of error on one grid only, in `outputs`, `splu`, `setup`, `solve`, `grid` and `newton_correction`. They included MemoryError, OSError, an odd RuntimeError, KeyError, ValueError and RecursionError.
- **Every injected fault ended the run.** The case from the row-runner report (in `outputs`, 400 only) is among them. So is a fault in the gap-mean side solve.
- Singular matrix, FloatingPointError and LinAlgError still count as a failed grid, as intended.

**Q4. No value in the texts: yes.** By reading and by test, `failed_checks`, `attempts` and `gap_mean_failed` hold only start, step, grid and exception type.

**Q5. False convergence by clipping: the helper is right.**
- For k and nu~ the clipped step is hidden only below about 1.25e-13 of the maximum. For omega it is never hidden, because its scale has no floor.
- The smallest interior k in the nine states I tried was 2e-9 of the maximum.
- The log confirms 736 of 740 at 1.1e-7 or less.
- I reset k to near zero in parts of nine converged states and iterated again. No falsely converged state came out.
- **[limits] But SST has spurious exact solutions on coarse grids.** They satisfy the discrete equations, so the correction test passes them:

| SST, off-row | Error at n = 400 | Correction | On finer grids |
|---|---|---|---|
| sink K 1.9e-6 | 4.2% in Re_theta | 6e-13 | 2.7% at 800, gone at 1600 |
| channel Re_tau 470 | 2.3% and 1.9% in U_b+ | 4e-8, 2e-10 | gone at 800 |

- I reached them only by tampering with k, never from a SPEC start. The grid pair and the finer grids to 3200 expose them. So a small correction does not prove a right answer; the finer grids are needed as well.

**Q6. The four flagged states: valid solutions, but the description is wrong.**
- They are one case (Re_tau 900) with two starts. **Two of the four are the smooth solve**, which is an ordinary SST channel. "Rough wall" is incorrect.
- Newton runs to its 600-step cap there, and the march accepts the state. At a limiter switch the code's one-sided differences exaggerate the correction: 1.4e-5 and 3.8e-5, against 1.4e-7 and 1.6e-7 with mine.
- At a tolerance of 1e-9 the correction falls to 1.1e-7 and 4.5e-7, and u+ moves by less than 0.001 of the limit. The states are right.
- **What it means for rows:**
  - Off-row neighbours of all rows except injection, 261 runs, one start each: two were flagged, **SST channel at Re_tau 514 and 887** (2.1e-5 and 2.5e-4). Their shifts are 0.002 and 0.031 of the limit, so the ruling would be "accept".
  - Expect SST channel rows to be held, and with them that family until the ruling.
  - Next highest: fully rough channel, SST, at 6.5e-6. The neighbours of the two Barros rows were clean.
- **[limits] The accept rule can fail a correct state.** With the tight absolute limit of the Barros type, the flagged smooth state has a shift of 0.092 at 3200 and **0.14 at 6400**. Above 0.1 the rule says "unconverged", although the solution is good. This is a property of the rule in SPEC, not of the solver.

**Q7. Second code's start list: it stays independent and cannot choose agreement.**
- The choice uses only its own settling, in a fixed order. The first code's value never enters.
- [limits] If the first start settles, the others are not tried, so other states are not looked for.
- [limits] A "laminar" second-code result counts as not settled and sends it to the next start. It therefore leans towards turbulent answers.
- [minor] Section 9 of `solver_equations.md` reads as if every flow used the list. Sink and rough-channel solves use one start.

## LOGS

- **No committed log belongs to this file.** `laminar`, `mms` and `f5t` carry the hash of dfa6dbc (4f429646…). The solver here is 9ff85780…. The rest carry no hash.
- What the reruns must show:
  - `laminar`, `mms`: all pass, with the final hash.
  - `compare`, sweeps, `f5t`, `rpfine`: no FAIL line. Any `@10` or `@0.1` marks and `[also…]` entries must be read, not just counted.
  - Curved sweep: SST at R 3.5 (Re_b 26799) may stay unsettled. In my run no start settled there.
  - `sinkfloor`: whether 1e-7 still separates "turbulent" from "unconverged" for SST.
  - `status`: verification cases unchanged, except SST on the curved channel.
  - `residual`: rerun with the hash and the corrected description of the four states.
  - `rough_pipe` sweep: case 2 is a scored row. Rerunning it solves that row again with unmodified models. Leave it out or disclose it again.

## TABLE

"Ready" means the solver may be used for scoring once its logs are committed with the final hash and show the above.

| Flow | S-A | k-omega | SST |
|---|---|---|---|
| channel | ready | ready | ready; expect held rows |
| pipe, open channel, annulus, Couette | ready | ready | ready |
| Couette-Poiseuille (four), rotating channel, rotating pipe | ready | ready | ready |
| injection (reference models) | ready (a) | ready (a) | ready (a) |
| supersonic channel, pipe | ready | ready | ready |
| fully rough pipe | ready | ready | ready |
| fully rough and transitional channel | ready | ready | ready; may be held |
| curved channel | ready | ready | ready; labels must be read |
| sink | ready | after finding 1 | after finding 1; floor table beside |

(a) Not run by me in this check. The code path is the shared one.

## SMALLEST LIST
1. Finding 1, before the log rerun.
2. All logs with the final hash.
3. Correct "SST, rough wall" for the four states.

**MAY CLAIM:** accepted answers are identical to those of e624b66; failed checks and machine faults are handled as SPEC says; no false convergence of the free-shear kind was found.

**MAY NOT CLAIM:** that a small correction proves the right solution; that a correction above 1e-5 proves a wrong one; that the committed logs verify this file.

**NOT CHECKED:** the full logs; injection; second starts of the 261 neighbour runs; the row runner with this solver end to end; the second code's list beyond two curved cases (R 2.5 and 3.5). All 36 solver tests pass. My worktrees are removed.
