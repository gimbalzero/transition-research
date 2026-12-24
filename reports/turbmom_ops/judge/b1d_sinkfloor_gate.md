JUDGE REPORT  mode=GATE  item=B1D sink-floor log  commit=ab3ef15

**VERDICT: FROZEN WITH LIMITS.** My sink-floor condition is met.

**1. Log: yes to both.** Line 1 carries the hashes of the frozen `b1d.py` and row map, which match the files. Against the previous log only line 1 differs; all 14 result lines are identical.

**2. Assembly: sound as far as the repository shows.**
- The halves tool calls the same routine with the same case, limits, tolerances and starts. All 14 floor and model pairs are present.
- Not checkable: the half records, the assembly step and the "local copy" of the tool are not committed.
- I therefore replayed SST at 1e-7, 1e-6 and 1e-5 (off-row, K 2e-6, both starts). All three are turbulent with differences of 0.00, as logged. The failing floors were not replayed.

**3. Failures: stated plainly in `solver_verification.md`.** The log alone gives only the status words. The scored rows use **1e-7**, supported **only from above**: it is the lowest tested floor at which SST converges. Say beside SST's sink rows:

> "SST's sink-flow results depend on a numerical floor on omega (1e-7 U_e/L). From 1e-7 to 1e-3 the answer changes by no more than 0.0001%. At 1e-8 and 1e-9 Re_θ does not converge, and without a floor SST is unconverged. So the limit of no floor is not shown. Tested at K 2e-6 only, which is not a scored row. k-omega converges at every floor."

**4. Publishing: SST may be published once, alone, when rule 2 of `launch2.md` is fully ticked.**

Before:
- every wall row has a record or a named machine fault;
- held rows are ruled blind;
- failed sink checks are read by hand;
- the permission file is removed;
- this ruling is committed.

Beside the score:
- the sentence above, with the table;
- everything under "Beside the number" in `launch2.md`;
- rule 3's counts, with and without the affected curved rows;
- any unconverged sink row named as "no converged answer, cause open", not simply SST's miss.

**NOT CHECKED:** run 2's files (not opened); the half records; k-omega and the failing floors by replay; floors at the scored K values.

My worktree is removed and no repository file changed.
