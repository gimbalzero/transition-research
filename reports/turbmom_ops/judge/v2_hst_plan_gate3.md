JUDGE REPORT  mode=GATE, third check (short)  item=b1d/v2_hst_plan.md  commit=7003e27c (326a4f1f, fc2f5ba and 3bd35381 included)

**VERDICT**
- **Pilots: GO.** They may start now, but the block-length cure (your change 2) must be committed **before either pilot prints its statistics.**
- **Production: the rule still stands,** with one line added (line 13 below). No new gate if that line is met as written. Otherwise production comes back to me.

## 1. RULES 1 TO 7
**All are in, as I worded them or stricter.**
- The rehearsal reproduces (`verify_logs` OK).
- With my own seeds at 3000 shear times and independence every 20, false "varies" is 0 to 3.3% over 12 worlds. The worst case at a length near the cap is 5.0%, right at the limit (shares 10% and 5%, 300 sets).
- My power figures: rapid part 85% at full size and 49% at half; L 87% and 53%. The page has 85, 54, 91 and 54.

**What must be written or coded, none of it a judgement call if done before the pilots print:**
- **φ_11 - φ_22 has its own target (0.007), but the driver doesn't print it.** It prints the 11 and 22 parts separately. Print the difference too.
- **Line 11's test on ln k is not in the driver.** It has to print pass or fail, or p, without showing k.

**Before reading 1 is committed:** the analysis script, with the mode recipe and L' measured directly, is committed and tested on made-up records. The rehearsal takes L from the budget there, and the page says so.

The mode's own dissipation, which the recipe needs, was added to the code at f6da810.

## 2. MINIMUM 3000, CAP 4000
**Acceptable, no new gate.** It was changed on made-up data, before any pilot, for a stated reason. It loosens no limit, and the cap and the 10-day limit are unchanged. The cost estimate of 3.8 days follows from the code page's speeds.

## 3. SECOND GRID, 108 × 76 × 38
**Fair; it need not be finer.**
- I get k_max η of 1.3 to 1.4 from the code's measured rows, as the page now says. It is 1.5 times coarser in each direction.
- A coarser grid should overstate the error of the grid that is read, so a pass is safe. A finer grid would meet the same statistical floor at several times the cost.
- **Limit:** a shift of 0.010 in every number is caught in 34% of cases at 1500 and about 84% at 3000. A shift of 0.005 is mostly missed.
- This meets my rule 7, which asked for a planned comparison. It does **not** show the project's 2%. The page's "no exception to the project's rule" is therefore too strong. The numbers may be quoted only as "two grids agree within X", never as "converged within 2%", unless the coordinator records the exception.

## 4. READING 1 "OPEN" WHEN THE MODE RULE TRIGGERS
**Consistent with condition 6.** That condition concerns order: reading 1, including the answer "open", is committed before the split is opened. No decision hangs on reading 1. It will often be lost: with shares of 5% and 10%, which trigger nothing, it already reads "open" in about 80% of constant worlds at 3000.

**Blindness at R = 0: my ruling does not change.**
- The prediction is that b_33 and |b| are *equal* at the two rates. A rough b_12 at R = 0 gives neither, and nothing at R = -1 was seen.
- Published stationary values at R = 0 were already in the SEEN list, so R = 0 was never fully blind.
- Section 2's "Blind prediction" should read "blind at R = -1; b_12 at R = 0 roughly known". The reading may not be called blind without that.

## 5. P1
**Met.**
- Both logs of checks 1 to 4 reproduce at e200f93.
- The first setup of check 3 had k_max η 1.06, although the check itself requires 1.5. Its random start alone had |b| of 0.024 against a limit of 0.02. It was not a valid trial of the solver. The limits are unchanged and the miss is on the page and in the script.
- **Limit:** the miss is in no committed log, so it can't be replayed.
- Check 4 covers Ω/S of 0 and ±0.25, not +0.5. The R = -1 pilot prints its budget residual, which covers that.
- The solver file changed at f6da810 (one added output). I replayed the logs at e200f93, not after it. **Replay them at the commit the pilots use.**

## CHANGE (1), THE PILOT'S DRIFT TEST
**Accepted.** All four choices are fixed. It is a mild screen and the page says so. A steady state that fails (2 to 11%) ends the campaign, which is a cost and not a bias. I read the script and log but did not replay them.

## CHANGE (2), BLOCK LENGTH: IT CONCERNS MORE THAN THE STATIONARITY TEST
**(decides line 13) The same blocks of 40 give the errors of every reading.** If samples are independent less often than every 20 shear times, those errors are too small:

| Independent every | Block error over true error | False "varies" at 3000, shares 0/0 | Shares 10%/5% |
|---|---|---|---|
| 20 | 0.87 | 0% | 4.0% |
| 80 | 0.61 | 0% | **9.0%** (limit 5%) |

(300 sets each. At 40 the ratio is 0.75; I did not keep the 10%/5% result at this error level.)

**(decides line 13) The pilot can't supply the independence time.** I ran the driver's estimator on made-up records:

| True time | Measured from 300 shear times (5, 50, 95%) | From 3000 |
|---|---|---|
| 20 | 9, 16, 34 | 15, 20, 31 |
| 40 | 13, 26, 52 | 27, 38, 64 |
| 80 | 18, 37, 74 | 48, 71, 142 |

- From a pilot the time comes out too short, by about half at 80.
- The length formula then gives less than the targets need in 60% of cases at a true time of 40, and 79% at 80. The minimum of 3000 covers part of this. The existing "rms error" limits catch the rest only if the errors themselves are right.

**Line 13, added to section 8:**
1. The block length follows a fixed formula from the independence time measured **on the production record itself,** not on the pilot. It takes the largest time over the numbers used and is computed without showing any mean.
2. The same blocks serve the stationarity test, the errors of all readings, the grid test and the box test.
3. A least number of blocks is stated. Below it the state is "not decided", which counts as unmet.
4. The rehearsal, rerun with the formula at independence times of 20, 40 and 80, keeps false "varies" at most 5%, shares of 10%/5% included. It also states how often a steady state is accepted.
5. No other limit changes.

**Must it come before the pilots?**
- It must be committed before anyone sees their independence times. Otherwise the formula could be fitted to them.
- The pilots may *run* meanwhile, because the driver prints statistics only at the end. The commit time of the cure must be earlier than the pilots' final lines. If it isn't ready, pause the pilots with the driver's own pause option.
- The sealed files and checkpoints stay closed.

## STANDING
| | |
|---|---|
| Pilots | **GO,** once the logs replay at the commit used and the two driver prints (section 1) are in |
| Production | **the rule stands:** lines 8 to 12 as written, plus line 13. Check 5 is still open |

**DISCLOSURES**
- I read the run driver, the code page and the changes to the solver file. I did not audit the solver.
- No sealed file or closed data was opened, no row was solved, and nothing was committed. My worktrees are removed.
- My 3000-length checks use the script at 3bd35381; no later commit in the list changes it.
- Scripts and outputs: /tmp/claude-0/s/755704392552/scratchpad/hstgate3.KPo7 (s/ and u/).

**NOT CHECKED**
- The cure itself; it was not committed when I last fetched.
- L' measured directly.
- The resume log and the test suite, which I did not run.
- Code speed on the plan's own grids.
- The commits of the code branch after f6da810.
