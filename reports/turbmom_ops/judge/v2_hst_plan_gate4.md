JUDGE REPORT  mode=GATE, fourth check (short)
Items: line 13 at 22a966df; analysis script at 82c1d668; mode trigger rule at d72aa4c with its partial log at 3eb5264 (claude/v2-hst-plan)

**VERDICT**
- **Line 13: items 1, 2, 3 and 5 are met. Item 4 is not,** because the author's better model of the mode takes false "varies" over 5%. The blocks are not the cause; the mode rule is.
- **The trigger rule you ordered is NOT SOUND.** Going from 5 to 3 points would pass its own test without fixing anything.
- **Production needs no new gate if one tightening is made** (T1 to T4 below). Otherwise it comes back to me.
- **Pilots: unaffected.** They go on.

**My own rule 1 (second gate) was too loose.** I set 10% and 5 points on a simpler mixture. The numbers below replace it.

## A. LINE 13

**1. Items one by one**

| Item | Ruling |
|---|---|
| 1 block length from the run's own time, no mean shown | Met |
| 2 same blocks for every test | Met, on the page and in the script |
| 3 at least 8 blocks per half, else unmet | Met |
| 4 rehearsed at 20, 40 and 80, false "varies" at most 5% | The blocks log meets it (1.7%) and reproduces (`verify_logs` OK). The later model, which obeys the budget with the mode mixed in, gives **4.7% (upper bound 5.4%)** at shares 10%/5%. **Not met** until section B is settled |
| 5 no other limit loosened | Met |

- **Order:** the commit reads 12:18 UTC. I saw no pilot output and can't check when anything was printed.
- **(limits) Block errors are still about 12% too small** (1.09 to 1.15 in the author's log). The rehearsals contain this, so their rates already count it.

**2. A time of 80 in all seven numbers: acceptable.**
- "Not decided" counts as unmet and can't produce a false answer.
- The untested risk was a bias among the few campaigns that do get read. I ran it at shares 10%/5% with the blocks script:

| Length, time | Read | False "varies" |
|---|---|---|
| 4000, 80 | 87 of 1500 | 0% |
| 4000, 60 | 302 of 600 | 0% |
| 3000, 60 | 98 of 1500 | 0% |

- **The price is cost.** If times are this long, most of the 3.8 days buys nothing. Once one of the five runs is unmet, nothing can be read, so stopping the others is allowed.

**3. An accepted drift of one fluctuation: harmless for the readings. No further rehearsal is needed.**
- **The budget:** if ln k drifts by 0.3 over 3000 shear times, the storage term is about 1e-4 S k. The smallest misfit that counts is 0.010.
- **Averaging a nonlinear relation:** if every component of b drifts by one fluctuation and the pressure part follows, the misfit is at most 0.0008 (rapid) and 0.0009 (L). At two fluctuations it is 0.003 and 0.004.
- **False "varies" in my runs:** 0% with drift in ln k at R = -1, and 1.2% with shares of 10%/5%. In a worst case where one number drifts and the others don't follow, 0 to 1.2%.
- **False "constant":** an error below 0.001 can't hide a misfit of 0.010. I argued this; I did not run it.
- These drift runs use the simpler mode model.

**4. Length from the pilot: consistent with rule 5.** One fork: "the pilot's longest independence time" must mean the seven numbers of the drift test, not every line the driver prints.

## B. THE MODE TRIGGER

**1. (decides) The ordered test at 3 points passes automatically.** Shares of 10%/5% differ by 5 points, so at 3 points they are always repeated, and repeated cases gave 0% false "varies" in every constant world I ran. The danger moves to shares just *inside* the new trigger, such as 10%/7%, which the order does not test.

False "varies" for L, everything constant, the author's budget-obeying model, my seeds:

| Shares, true error over target | Not repeated | Repeated without the mode |
|---|---|---|
| 10% / 7%, 0.7 | **19.6%** | 0% |
| 10% / 7%, 0.4 | **35.8%** | 0% |
| 7% / 4%, 0.4 | 7.5% | 0% |
| 5% / 5%, 0.4 | 0% | 0% |

**2. (decides) The 10%/5% line understates the danger.** The shares sit exactly on both limits, so rounding decides whether a campaign is repeated. The 4.7% is therefore a mixture of repeated and unrepeated cases.

**3. (decides) The rate grows as the statistics improve.** The error is a bias, so longer runs or smaller fluctuations raise it. The order fixes the error at 0.7 of the targets. The pilots may show less.

**4. (supports) Repeating always costs little power:**

| Full-size change | Shares | Not repeated | Repeated |
|---|---|---|---|
| rapid part found | 5% / 5% | 76% | 74% |
| L found | 5% / 5% | 91% | 88% |
| rapid part found | 10% / 5% | 54% | 52% |
| L found | 10% / 5% | 97% | 89% |

Without the repeat, a change in the rapid part alone also makes L read "varies" in 44% of campaigns at 10%/5%. With it, 0%.

**5. What settles it without a new gate:**
- **T1.** The rapid and L readings are **always** repeated without the mode, whatever its share. An answer that doesn't survive is "open". There is no trigger for them.
- **T2.** Reading 1 keeps its limits of 10% and 5 points. It gave no false "varies" in any run here. The 20% limit stays.
- **T3.** A committed log shows false "varies" with an upper 95% bound of at most 5%, using the budget-obeying model, at shares 10/5, 10/7, 10/10, 5/10 and 20/10, with errors of 0.7 and 0.4 of the targets. At least 1000 campaigns per line.
- **T4.** T1 is committed before the pilots print, because they print the shares. If that is missed, T1 may still be adopted, since it doesn't depend on the shares. Any *other* value may not.

If T3 fails, it comes back to me. The ordered 3-point run may be reported, but it can't clear production.

## C. DOES THE SCRIPT OPEN A READING BEFORE ITS TURN?

**No mean leaks before its turn.**
- `states` prints times, blocks, drift p, k_max η, loss, mode shares and met or not. That gives ε at most, and not b.
- `reading1` prints and writes b_33, |b| and its answer. It computes the split in memory and doesn't print it.
- `reading2` refuses until reading 1's file is committed.

**To fix before production; none needs a gate:**
1. **(limits) Reading 2 checks only that the file is committed, not that it belongs to these data.** After a change of config, samples or script, an old reading 1 would still unlock the split. It must recompute reading 1 and compare it with the committed file.
2. **(limits) "Committed" is not "pushed".** The order can be shown to others only if reading 1 is pushed first.
3. **(minor) `states` promises "the grid and the box test" but doesn't run them.** The grid test runs inside `reading1`, and a miss shows there only as "open". The reason appears in `reading2`. Say so on the page.

The script otherwise follows the page where I compared them: recipe, blocks, box error, doubling at R = -1, agreement of the two pairs, outcomes.

## STANDING

| | |
|---|---|
| Pilots | GO, unchanged |
| Production | lines 8 to 12 as before; line 13 met once T1 to T3 are in; the script fixes C1 and C2. **Then no new gate** |

**DISCLOSURES**
- I read the author's partial trigger log (one line) and used the author's model from 3eb5264 for section B.
- No sealed file, pilot output or closed data was opened. No row was solved, nothing was committed, and my worktrees are removed.
- Runs: 600 campaigns per constant line in section B (400 at 5%/5%), 300 per power line, of which about 88% were read. Scripts and outputs: /tmp/claude-0/s/755704392552/scratchpad/hstgate4.ahRa (s/ and t/).

**NOT CHECKED**
- T1 at shares 10/10, 5/10 and 20/10 in the budget-obeying model; T3 asks for them.
- `turbmom_v2_hst_analysis_check` and the trigger log were not replayed with `verify_logs`.
- The driver at the commit the pilots use.
- Any real share of the mode or independence time.
- A mode that isn't steady, or that carries pressure strain through its exchange with the eddies.
