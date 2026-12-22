JUDGE REPORT  mode=AUDIT  item=B1D row runner and adapter  commit=b714afd

**VERDICT: NOT UPHELD for a scored run yet.**
The mapping is right and the refusals are mostly strong. But a disk or memory error inside a wall solve becomes a scored fail, and the score document misdescribes held rows.

(b714afd is b40d9cb plus the "inf" change you described; I read that diff.) I solved no row with an unmodified model and compared no answer with a target. Solver checkouts: wall 2064aae, free f30ef59.

## FINDINGS (most serious first)

**1. [decides] A machine fault becomes a model failure.**
- `save_solves` in `tools/b1d_run_rows.py` does its file reads and writes inside the solver's `solve`. The solver's `CaseRun.level` catches every `Exception` and turns it into a failed grid.
- I tested this off-row: channel, Re_tau 700, S-A with cb1 changed. It is "turbulent" without a fault.

| Fault I injected | Status of the row |
|---|---|
| "No space left on device" on every save | unconverged |
| Every saved file truncated | unconverged |
| MemoryError in the solve | unconverged |

- The wrapper's `except MemoryError: raise` does not help, because the solver catches it one level up.
- The adapter accepts such a record (exit 0) and the row counts as a fail. The only trace is the text in `attempts`.
- A fault on one grid only could also change which grid pair is accepted. I infer this from the code and did not run it.

**2. [decides] The score document is misleading about held rows (your added point).** I built a full invented S-A record set with one held channel row.
- The rendered tables and `answers.json` do not contain the word "held". The row reads "not run … no answer given". SPEC section 5 defines "not run" as "nobody has run it yet", which is false here.
- The headline still prints: "mean of F2 … F8 (7 of 8 families), partial: F1 left out (1-D)", 100.0%. One held row in one column removes its family from the headline of every column. No reason is given.
- The explanation exists only in `answers.json.beside.md`, a separate file that the scorer neither reads nor names.
- **Ruling:** leaving the row out of the count is right. Publishing the tables without the held list is not.
- There is also no way to release a held row after the judge has read it. The threshold is a constant in the adapter, so a release today means editing code after the values are known.

**3. [decides] Failures outside the grid doubling (question 3).**

| Forced failure | Result |
|---|---|
| Wall: only the tight solve on 400 intervals fails | unconverged at grid 400, although 800, 1600 and 3200 converge in the same record |
| Free, level 0 | unconverged at grid 400 |
| Free, ambient level 1 | unconverged at grid 400 |
| Free, doubled domain | unconverged at grid 800 |

- **SPEC, tight solve:** SPEC says "Either start fails step 2 or 3 … unconverged". That covers a tight solve that converges and moves the value. It does not clearly cover one that fails to iterate.
- **SPEC, the rest:** SPEC also says "An iteration that fails on a coarser grid does not end the sequence". Read literally, this covers every case in the table. Two readers would score them differently, so SPEC is ambiguous.
- **Risk:** a standard model can be failed for a numerical reason. The earlier free-shear audit saw this for k-omega at r = 0.3.
- **How often:** I found no natural case.
  - Wall: 15 off-row flow and model pairs, both starts (pipe Re_b 3e6 and 7.5e6, sink, rough pipe, channel). All were accepted.
  - Free: mixing r = 0.3 with SST and k-omega, and k-omega with changed constants on both jets and the plane wake, both starts. All were accepted on 400/800.

**4. [decides, known] Nothing can be scored today.**
- The wall solver gives no `newton_correction`, so the runner refuses every wall record.
- The committed logs carry no solver tag, so the adapter refuses them.
- Both refusals are correct behaviour. The real wall path has therefore never run unpatched. I ran it end to end with that field patched in (question 1).

**5. [limits] "A missing value is refused" is not fully true.**
- If both starts lose their numbers, for example because the tight solve failed, a record with `newton_correction: None` is accepted. It is scored as unconverged, although converged solves stand behind it.
- Such a row can escape "held" and count as a fail.

**6. [limits] One-off rule.**
- Within one output directory, a second answer is not possible: a part with a record is skipped, and there is no option for tolerance, grid or start.
- Across directories, nothing prevents or records it. A second `--out`, or a deleted record, gives a fresh solve.
- Records carry no time, the answers carry no record hashes, and the page tells the operator to delete the log of a failed shard.

**7. [limits] Provenance.**
- The commit in a record is HEAD even when the solver file has uncommitted edits. I tested this: same commit, different hash. The adapter compares hashes with the checkout only, so an uncommitted solver with matching logs would pass under a false commit.
- The runner's own source is not hashed (the page says so).
- Log tags need not name `b1d_rows_map.py`. Free-shear logs need not name `b1d.py`, from which `b1d_free.py` imports its constants. That file will change at the merge.

**8. [limits] Free-shear "not run".** By the page's own account, k-omega on all five flows and SST on the plane wake come out "not run", because their manufactured logs say FAIL. That is neither a false pass nor a false fail, but F7 then drops out of the headline.

**9. [minor]**
- If one start cannot run, the other start's finer grids are neither required nor printed.
- A free start that fails step 3 has no finer grids, although SPEC says "whatever the pair says".
- An inertial-frame solve that fails is dropped without a reason, while a failed gap mean is recorded.
- After `--wall-only` finishes, `start` without it prints "finished" and never runs the free parts (from reading `run_resumable.sh`). The adapter then refuses, so this is safe.
- Rotating-channel starts use the mean of the two walls' u_tau, and CPQS uses the scored wall's value on both. SPEC says "that wall's value". This affects the start only.

## QUESTIONS

**1. Mapping: UPHELD.**
- The real plan has 95 cases: all 119 scored rows once, plus 2 reported rows.
- I read the set-up of all 88 wall cases against the row definitions, and checked these by hand:

| Flow | Check |
|---|---|
| pipe | Re_b = 2 × 495.6 × 17.15 = 17000, so diameter-based |
| open channel | 2850/180.7 = 15.77, so depth-based |
| KKH CP1 | (148/1800)² + (79/1800)² = 0.00869 against 2P = 0.00868, so walls and sign are right |
| CPQS C3000a | (281.4/3000)² = 0.0088 = 2P, so the scored wall is the right one |
| Cheng | Re_c and Re_M match the source's table header |
| Corenflos | full gap in Re, half gap in Re_tau |
| annulus | full gap, inner wall first |
| supersonic | bulk density and bulk velocity are both 1, so C_f = 2 tau_w |
| transitional roughness | bulk velocity for Barros, centre-line for the other four; the inputs in both places agree |

- One case of every wall flow except injection went through runner, adapter and the scorer's status rules. Inputs were shifted and S-A was perturbed. All were read as turbulent with no missing field.
- **Curved channel: the r-weighted mean is right.** My integration of the five Re_b 87000 files gives 0.99999 (r-weighted) against 0.9983 to 0.9996 (plain).
- **Coriolis wording: correct for the three reference models.** The scored solve has no rotation term, and the inertial side value uses |dU/dy − Ro| and 2N with the right sign and wall.
  - For a future stress rule the text has a fork. "Absolute vorticity" belongs in the modelled pressure-strain. If it is also put in the production next to the full Coriolis term, rotation is counted one and a half times.
  - This must be settled before any stress rule, not before this run.

**2. Status: NOT UPHELD** (findings 1, 2, 5). I found no route from a wrong or missing result to a pass. A right result can become a fail through finding 1. The 1e-5 rule is applied as stated wherever a value is given, and "inf" is held.

**3. Early "unconverged": NOT UPHELD as it stands** (finding 3). Before any row is solved, SPEC must say which reading holds. Until then such a row may not be counted as a fail.

**4. Refusals: UPHELD WITH LIMITS** (findings 1, 6, 7).
- The adapter and scorer tests pass with the real solvers (132 passed).
- Shares are complete and disjoint for 1 to 4 machines with 1 to 4 jobs.
- An off-row sink run killed three times and resumed gave a byte-identical record.

**5. Wall-only: UPHELD.** Free rows read "not run", the F7 headline is "not available", and the label is "wall-bounded 1-D".

**6. Frozen script: UPHELD.** The SHA-256 is the frozen 64b34a73…. Script, both row files and `bands.json` are identical to main. SPEC differs from main in one line of section 12 (the size of the curved-mean effect).

**7. One-off rule: UPHELD WITH LIMITS** (finding 6).

## MUST CHANGE BEFORE THE FIRST SCORED RUN
1. No file, disk or memory fault may become a solver status.
2. Held rows must be named as held, with the reason for the missing family, in whatever is published as the score. How a held row is released must be written down before any row is solved.
3. SPEC must settle the failures of finding 3, and the code must follow it.
4. A missing Newton correction must be refused whenever any converged solve exists.
5. The solver must deliver `newton_correction`, the tagged logs must be committed, and the unpatched wall path must be shown off-row.
6. A solver file that differs from its named commit must be refused, and repeat solves must leave a trace.

**MAY CLAIM:** every row reaches the right case, quantity and normalisation; the frozen scorer, targets and bands are untouched; an interrupted wall run resumes identically in the case tested.

**MAY NOT CLAIM:** that every "unconverged" is the model's failure; that the tables alone show what was held; that a row was demonstrably solved only once.

## NOT CHECKED
- S-A free-shear runs, SST on the round jet and plane wake, and the second start of SST on the plane jet. I stopped these for time.
- Injection beyond its inputs and set-up. Its data and targets were not opened or printed.
- k-omega and SST through the full runner path, SST on the curved channel, and a real run on several machines.
- Version 1's path, beyond reading it.
- The solvers' own correctness, which other judges have.
- Clean-up: my three worktrees are removed and I stopped only my own processes. Scratch scripts and outputs remain in /tmp/claude-0/s/755704392552/scratchpad (`probe*.py`, `p3.py`, `p4.py`, `p6.py`, `p3.out`, `p4.out`, `k/`).
