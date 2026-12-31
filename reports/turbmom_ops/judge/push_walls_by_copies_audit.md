JUDGE REPORT  mode=AUDIT  item=push/walls-by-copies  commit=8cd899fb (Mechthilda, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS
The program does what the page says. The words hold for small nets, watched 300 h/u_tau. "Keeps alive at 90" is survival to 300, not a settled property of the closure.
[K] = my own runs or program; [W] = Wulfhild's page at 44508da; [C] = the coordinator's message, not in a committed log.

## Findings, most serious first
1. **[decides] The motions across the channel are not converged, and the watch is short.** At Re_tau 60, 5x5: 8+8 lives from all starts, 12+12 is mixed, 16+16 dies at M = 4 from A, B, C at 39, 229, 290 [C]. Mine at 16+16: M = 4 start C dies at 32; M = 2 start A still alive at 120, where I stopped [K]. Two deaths fell in the last quarter of a 300 watch, so "lives to 300" can't be told from a long transient, at 90 either. The committed files at 040e22d5 hold no 16+16 result; only `lines.md` mentions "deaths as late as 290".
2. **[limits] The word "closure" is an inference at 90 and 40.** The pair equations themselves were marched only at 60 (point b). At 90 there are 4 copies on the finer nets, 8 at most on the smallest.
3. **[limits] "Two draws" (section 6) are two starts, not two sign draws.** `jobs2.txt` passes `--seed 2` with signs = 1; `run.py.txt` uses the seed only for the start. Every wall run at a given net and M has one sign draw. Mine with new signs give the same words [K].
4. **[limits] "Mostly the same" as the true flow hides a one-sided difference.** Re_tau 45, 8+8, starts A and B: true flow 0 of 8 live (6 mine), copies at M = 4 and 8 7 of 8 (4 mine). There the random signs live where the flow dies.
5. **[limits] "All starts, all M up to 16" at 40** is true only for 5x5, 8+8. On 7x7 and 12+12 it is M = 4, one draw.
6. **[minor]** Re_tau 45 and 50, M = 16 and the half step were added with phase 1 known; the page doesn't say so. No word depends on it.
7. **[minor]** "`walls.py.txt` is Wulfhild's, unchanged" is right for their second version, not the first. `verify_logs.py` can't replay `.txt` programs: PROVISIONAL.

## (a) Equations and program: right
Own program [K]: convective form instead of strain form, own quadrature, loops over ordered labels, own mean equation; basis theirs, checked (divergence 2e-17, walls 6e-18, energy norm 4e-15).
- **Signs:** M = 3: 1998 entries, 666 signs, none inconsistent between legs, conjugates or repeated labels.
- **Rates:** swirls 3e-15, U 4e-12, W 2e-13. After 100 steps, energy up sixfold: 3e-13 (M = 3, random signs).
- **1/M** is right: M² terms of variance 1/M². Terms with repeated labels are of order 1/M.
- Energy between swirls and mean cancels (K1); the bound on energy is a proof for any truncated net.

## (b) Limit
- **Proof:** energy, possible averages at every M.
- **From papers (from memory on the page and here):** many copies first, at fixed finite time. The mean is a copy average and one copy moves it by order 1/M, so it is expected to answer without fluctuating; argued, not proved.
- **Only tested:** K3 (no walls, mean held) and K4 (stirred, Re_tau 10). My K4 with new signs, M = 16: E 14.105 ± .062 against 14.084 [K]. Neither tests an unstirred living state between walls.
- **Order of limits:** open. A steady living state solves the pair equations; a run at finite M that lives 300 is not yet that.

**Second route [W].** Re_tau 60, 5x5, 8+8, settled swirl energy:
| | E |
|---|---|
| pair equations marched, starts A, B, C, to t = 60 | 6.42 to 6.43 (step error about .03) |
| copies, M = 4, six committed runs | 6.40 ± .03 |
| copies, M = 8, three | 6.43 ± .04 |
| copies, M = 4, my new signs, three | 6.42 to 6.44 |
| M = 1, random signs | 6.19 ± .02 |

They agree within errors, under 1%, and M = 1 shows the comparison can see 4%. **Independent:** exchange sums (transforms, not trio lists), time stepping, memory (cut at 8, against none), mean solver, author. **Shared:** `walls.py.txt` (same file: basis, linear operator) and the same coupling formula; my program covers the coupling and linear operator by another form. The march enforces mirror symmetry; the copies don't.
**What changes:** at 60 on this net, "the pair closure holds a living state" is now earned, also with many copies taken first. Nothing changes at 40, 45 or 90, on finer nets, or for real channels: this very state's net is not converged. I didn't check the march program, its logs or its steady-solver test.

## (c) Lives and dies: reproduced [K]
M = 4, 5x5, 8+8, new signs and starts, to 300:
- **40:** 6 of 6 die (14 to 42). Living states from 60, switched to 40, die too (14 and 88).
- **60:** 3 of 3 live. **90:** 5 of 5 live, E 8.8 to 8.9.
- **90, also:** box halved, box doubled, start energy .3 all live. 16+16 with M = 1, random signs, alive at 100.
- **True flow at 16+16:** 60 dies (2 of 2: 44, 90); 90 lives (2 of 2, to 300).

Thresholds are fair: no word depends on them. 300 is 7.5 viscous times at 40 and 3.3 at 90: enough to rule out slow viscous decay, not a chaotic transient. At 90 energy moves 18% from 5x5 to 7x7, so no value is settled.

## (d) Order
Lines for the question (509dbd02, 17:21) precede the runs (17:53) and were not changed. For K1 to K3 lines and results share one commit, so order can't be shown. The watch to 1000 and the 16+16 control were written down before their runs. The slip with bulk numbers is owned.

## (e) Choices
One sign per wave trio is forced by the closure aimed at. Starts and thresholds are made up and owned. Which solution counts stays open: rest solves the equations too, and at 45 the start decides. Box and sign draw are listed as numerical but weren't varied.

## (f) Words
**May be said**
- "On 5x5 and 7x7 waves, copies with random trio signs keep swirls alive for 300 h/u_tau at Re_tau 90, and lose them at 40, from every start tried."
- "At Re_tau 60 on 5x5 waves with 8+8 motions the pair closure holds a living state; two routes agree on its energy within 1%."
- "At 60 the answer turns with the motions: at 16+16 copies die from the three starts tried, and so did the true flow in two runs. That is the net, not a mark against the closure."
- "At 90 the copies were still alive at 300 with 16+16." (once its log is committed)

**May not be said:** "the closure sustains turbulence at 90" without net and watch; "alive from 50 or 60"; any threshold; "dies at 60" as a fact about the closure; "same as the true flow" at the edge; anything on channels, friction or how good the closure is.

**First wall test (16+16 at Re_tau 120).** It is touched. 16+16 can't be taken as converged there: 12+12 to 16+16 still changed the fate at 60, and layers are thinner at 120. Its same-net comparison stays valid in kind. Its 24+24 check carries real weight, and its T = 400 is not shown to be long enough to call a state living.

**Lab book.** Not to stand as written. "Alive at 90 and dead at 40 on all nets tried" needs "watched 300, M = 4 on the finer nets". "It is the large-M limit" needs "at fixed time; long times not shown". "Mostly lives or dies the same way" needs the one-sided result at 45. "A living state is there at 90" should be "survives 300 at 90". 16+16 at 60 belongs under What broke.

## Not checked
7x7 by own runs; M = 8 and 16 at walls; K3; 16+16 at M = 4 beyond start C at 60; anything past 300; the published proof. My runs are in `runs.log`, programs `own.py`, `cell.py`, `down.py`. Repository unchanged; every wall solve went through the guard, no stop. Closed files not opened. My first run lists were cut short for time: three runner shells stopped, no result dropped.
