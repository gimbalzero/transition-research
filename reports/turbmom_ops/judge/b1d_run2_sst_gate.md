JUDGE REPORT  mode=GATE  item=B1D scored run 2 (SST, wall flows)  commit=acd8960

**VERDICT: MAY LAUNCH AFTER CHANGES.** The changes are to launch conditions and wording, not to code.

**1. Launch**
- Runner, adapter, publisher, scorer, solver and row map have run 1's hashes. The run list has no SST line, and no permission file is present.
- Sink-floor log: not needed to launch. It must be read before SST's sink rows are published. In the old log SST does not settle in every case at floors of 1e-8 and below.

**2. Curved channel**
- All 10 frozen rows are at Re_b 87,000, R 3 to 40.5. **None lies in the failing range** (Re_b 20,000 to 30,000). Every sweep case from 31,000 up is clean. My earlier off-row solves at 80,000, R 3.4 to 37, were clean to 3200.
- Cause: I followed one failing off-row case (R 3.5, 800 intervals).
  - The coarse-grid solution drifts slowly, then settles exactly on a second state, with concave C_f 2.0% lower and a local notch in eddy viscosity where SST's stress limiter switches.
  - So the discretised SST equations have more than one steady state there. The solver stops before reaching the second.
  - I can't say whether the exact equations share this. Do not call it simply "SST's miss".
- Reporting, fixed before launch:
  - **No accepted pair:** "unconverged". SPEC counts it as not passed; "pending" is not a SPEC status. List it apart as "no converged answer, cause open", and quote the count with and without such rows.
  - **Accepted pair, finer grid failed or moved:** SPEC's status stands. Name the row and give the count without it too.

**3. Limits**
- All 14 changed limits, and open channel 994, leave the step-2 limit at 0.1%. Inputs and centres are unchanged. **The solve does not depend on the edition.**
- The records do: they store w, and the adapter refuses a record whose w differs from the row file. **Edition 2 must be in the launch checkout.**
- Run 1's answers score under edition 2 without a new solve (I tried it; the scorer accepts them). Give both counts, out of 114 and 112.

**4. Beside SST's number**
- "Wall rows only, 112 scored, not blind", and the edition.
- Curved channel: the second code did not settle in 3 of 12 sweep cases, plus the wording above.
- Rough pipe: the `rpfine` log. Annulus 0.99: outside the sweep, SST not tried.
- The sink-floor table, and the statements ordered for edition 2.
- S-A and k-omega under the same edition; no ranking on small differences.

**TICKS**
- [ ] Edition 2 merged with the difference check's fixes; adapter tests green.
- [ ] A committed `launch2.md` with section 2's reporting rule, section 4's list, and publishing SST once, alone.
- [ ] Launch commit fixed; tool hashes as in run 1; `--wall-root` at 97c94d4.
- [ ] Fresh output directory, `--model sst --wall-only`, one processor class, one thread per process.
- [ ] New permission file, written last, removed afterwards.
- [ ] Before publishing: held rows ruled blind, failed sink checks read by hand, sink-floor log read.

**NOT CHECKED:** the second state on finer grids or in other cases; an SST-only publish (read, not run); the remade logs' contents beyond their SST lines; the final edition 2 commit's wording.

No scored row was solved and my worktree is removed. The edition 2 trial showed me run 1's new counts; no ruling uses them.
