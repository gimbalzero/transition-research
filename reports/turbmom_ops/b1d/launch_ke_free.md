# B1D: launch of the k-epsilon yardstick on the five free-shear rows (F7)

> **Done, 2026-12-23.** Run, compared, published once and audited: [ke_free_run](ke_free_run/README.md). This page is the plan as it stood before; where it says jets and wake are
> single-code, or that the published model has not been solved on these flows, it is out of date.

Model page: [baseline_ke.md](baseline_ke.md), section 5. **The run stands at 7d320420** (see the first section below); the
text from "Fixed text" on was written before it. No value of a free-shear row is opened until the coordinator says so;
these rows are published after those of S-A, k-omega and SST.

## Corrections after the judge's gate (2026-12-23; sources of the run untouched)

The judge cleared the launch ("frozen with limits"). The coordinator ran all five parts at 7d320420 from 02:49 to 02:53
UTC, one attempt each, sealed (`b1d/ke_free_run/README.md` on the session branch). The full ruling is
`judge/b1d_ke_free_gate.md` there. Later commits of this branch are not gate commits and nothing of this run comes from
them: the resume code came after the run and is for later runs. The reader at the newest commit and at 7d320420 give the
same document and page, byte for byte, on invented records.

- **The new residual condition is weak alone in the free stream.** Its floor, 1e-6 of the equation's largest term,
  exceeds the node's own terms at most nodes: the judge gives 65 to 70 %; measured here on r = 0.3 and the altered flows,
  82 to 85 % for momentum, `k` and `eps` (0 for continuity). Without the floor the judge measured at most 2.2e-8 on those
  states. With this code's own term sizes and no floor, `k` and `eps` read at most 8.2e-11, but the mixing layer's
  momentum equation reads 1 at free-stream nodes where its one non-zero term is a rounding residue (the residual there
  is below 2e-14 of the equation's largest term). The frozen solver's own tests also hold on every accepted solve.
- **The result may not be called blind or a prediction:** [baseline_ke.md](baseline_ke.md) section 8 states the expected
  outcome for the jets and the wake.
- **A killed part must be stated by hand.** A part killed by the machine leaves a `start` in the run list with no end;
  the reader lists failed attempts and declared repeats only.
- **The run at 7d320420 saves no intermediate solve:** a stopped part is solved again from its start (the slowest off-row
  stand-in, the altered wake, takes under 3 minutes from start to record; altered jets 15 s). The resume described below
  is in later commits.
- **Scoring** (coordinator): one new document with the published reference columns and this one
  (`tools/b1d_ke_join.py`; tested on invented answers only), jets and wake marked single-code, the calibration "unknown"
  beside the scorer's F7 heading. The published reference documents are not edited.

## Comparison of the second code (rules fixed before it is run)

Jets, wake and the mixing rows are single-code as far as SPEC section 8 asks for the published model on the row. The
step that can change this, run once after the judge's gate and before anything is opened:

    python tools/b1d_ke_second_compare.py --records RUN/ke_records --ledger RUN/ke_runs.jsonl --out SEALED --run-rows

with the launch permission file naming the checkout, its commit, `ke` and `SEALED`. Each record must be the one its run
list sealed. It prints, per row, the relative difference and "agrees" or "does not agree", and the hash of the sealed
file with the second code's values; no value of either code reaches the screen or a log. The first code is not run.

| Case | What happens |
|---|---|
| Compared value | the record's value as the scorer reads it (start 1, finer grid of the accepted pair) against the second code's, which must be settled from both starts |
| Agrees | both finite, settled, and at most 0.1 % apart. A missing value or NaN never agrees |
| Does not agree, not settled, or the second code fails | that flow reads "not run: not verified", with no family score, until a cause is found off the rows; the first code is not run again and the record stays sealed |
| First code's row has no accepted value | not compared; the row keeps its status |
| `mixing_r0` | **not compared**: the second code does not solve this layer off the rows (below). It goes with its flow: the mixing layer is decided by r = 0.6, beside the earlier agreement on r = 0.3 |
| Repeats | one comparison per row: a row with a verdict is never solved again. A process killed before its verdict is written may be started again |

`tools/b1d_ke_join.py --comparison SEALED/compare.json` applies this: an agreeing flow loses "single-code" and carries
the largest difference; a disagreeing flow's answers are left out, which the scorer's tables print as "not run".

**The second code on these flows.** `src/turbmom/b1d_ke_second_shear.py` was written from the pages by another session,
which did not read the first code. This session, which wrote the first code, then added the velocity ratios r = 0 and 0.6
and one numerical rule: where a re-mesh while placing the level-0 domain does not converge and the domain has moved by
less than 2 %, the last converged state stands. It refuses the published constants on a frozen case except inside the
comparison tool. Off the rows, with the altered model only: jets, wake and r = 0.6 agree with the first code to 7e-5 or
better; at r = 0 it comes within 4e-4 of the first code but fails its own domain and mesh checks, so it does not settle
(`turbmom_b1d_ke_second_mixing_altered.log`). *Correction, 2026-12-23:* the first log had 4.1e-4 there; a GitHub run
on the same processor class (Xeon 8573C, run 51355438366) didn't: both starts failed at level 0;
on emulated AVX2 it stopped 2.9 % away. Rounding decides how far an
unsettled solve comes, so the log no longer prints a difference for it. No verdict used it: r = 0 was never compared. On r = 0.3 with the published constants: 7.5e-5.

**Run and ruling.** The judge ruled the comparison "frozen with limits" at 181ddad7
(`judge/b1d_ke_second_gate.md` on the session branch), and the coordinator ran it once there; its output is in
`b1d/ke_free_run/second_code/` on that branch. It was made on the rows themselves because SPEC section 8 speaks of
"parameters that are not rows", and for the jets and the wake no such parameters exist with the published model; off the
rows only the altered model was compared. `tools/b1d_ke_join.py` was repaired afterwards (the ruling's points): its text
follows the verdicts, it needs `--comparison` with the records and the run list (or `--no-comparison`, printed), a failed
check is not called a disagreement, and r = 0 is marked beside its row. The first sentence of this section is wrong for
the mixing rows: the mixing layer was not single-code (its second code agreed on r = 0.3).

**Non-positive nodes and coarse-grid states of the five sealed records**, both without a value, to be run before opening:

    python tools/b1d_ke_free_nodes.py RUN/ke_records/free_00?.json      # the counts the run itself recorded
    python tools/b1d_free_holes.py RUN/ke_records/free_00?.json         # yes/no, the judge's rule (copied unchanged)

The records hold the counts because the run's code (7d320420) took them on every full solve a record rests on: no replay
is needed to read them. They are the solver's own test, not an independent repeat.

**Which comparison counts.** The one run at 181ddad75a03 (05:10 UTC, r = 0.6 included): four rows agree, r = 0 not
compared. Its `compare.json` (sha256 f336b21e849da2a7d4f44596ab180b96914a24cc0b8216b8e0aacab50c07173b) goes into the join as it is; it is not run again. 88a7376712ac, which
narrowed the scope to the jets and the wake and removed the fallback below, came after that run and does not apply; the
second code, the comparison tool and their logs on this branch are those of 181ddad75a03 again. Ruled since: the
comparison counts although it was made on the rows (SPEC section 8 speaks of parameters that are not rows; none exist for
jets and wake with the published model).

**The fallback, exactly.** The level-0 loop of the second code places the domain at three times the 1 % distance and goes
on until the domain, the width and the largest `nu_t` move by less than 1e-4. Added by the author of the first code: if a
re-mesh in that loop does not converge, it is not the first pass, and the last move was below 0.02, the last converged
state and its domain are kept instead of failing. So it can loosen the **placement** of the level-0 domain from 1e-4 to
2e-2, two hundred times. The later tests are unchanged (ambient levels and domain doubling below 1e-4 in S, mesh
refinement below 2e-4, both starts equal). Off the rows (altered model: jets, wake, r = 0.6) it never acts, and the code
without it gives the same spreading rates bit for bit (`validation/turbmom_b1d_ke_second_fallback.log`, largest
difference 0). The judge saw it act at r = 0 only. **Whether it acted on a compared row under the published constants is
not known** from the sealed files. `tools/b1d_ke_second_fallback.py --sealed SEALED --run-rows` answers it without a
value (it solves the four rows again with a marker on the fallback's line and says whether it acted and whether the sealed
number comes back bit for bit); whether to run it is the coordinator's and the judge's decision.

## Fixed text (SPEC section 13, verbatim)

- **Free shear.** A pass means "inside the scatter of measured spreading rates", not accuracy and not prediction: these are
  calibration flows. Mixing r = 0 separates none of the reference models, and r = 0.6 cannot order them. The bands and the
  jet averaging window were not set blind.

- Not a blind or unseen calibration. What the authors of the 1974 model fitted it on was not read: **unknown**. The
  family's constants are commonly traced to decaying grid turbulence, the log layer and free shear flows, so any of the
  five rows may be a calibration flow of it.
- Nothing is tuned; there is no round-jet, vortex-stretching or other correction.
- The second codes were written from the same model page. At launch only the mixing layer had one; see "Comparison of
  the second code" for the jets and the wake.

## Rows, starts, order

| Part | Row |
|---|---|
| 000 | free_shear.S.plane_jet |
| 001 | free_shear.S.round_jet |
| 002 | free_shear.S.plane_wake |
| 003 | free_shear.S.mixing_r0 |
| 004 | free_shear.S.mixing_r06 |

The two reported flows (round wake, mixing r = 0.9) are not solved. Each part has the two starts of SPEC section 4, x1
and x10: `f` as the frozen solver's, `k = 0.01 U_s^2` inside `|eta| < 2 L0`, `nu_t = 0.02 U_s L0` times the start,
`eps = Cmu k^2/nu_t`, and the edge values of level 0 outside.

**Ambient statement, for k and eps.** At every free edge, levels j = 0, 1, 2, ...: `omega_e = 10^-(2+j) U_s/L`,
`nu_t,e = 10^-(3+j) max nu_t`, `k_e = nu_t,e omega_e`, `eps_e = Cmu k_e omega_e`. No free stream decay term and no floor
on `k` or `eps` in the first code (the iteration keeps them positive). The level and domain rules are the frozen solver's.

**Laminar statement.** SPEC section 4 unchanged: `max nu_t/(U_s L) < 1e-4` is laminar. The momentum and continuity
operators are the frozen solver's, and the model enters them only through `nu_t = Cmu k^2/eps`; the frozen solver's exact
solutions for them are inherited (`claude/b1d-solver-free`).

## Code and checks

- Solver: `src/turbmom/b1d_free.py` as at 6b64fb3e, unchanged (sha256 f6d1676bf7a444ff...; identical to the file the
  earlier free-shear checks were made with), with `src/turbmom/b1d_ke_free.py` on top. Runner:
  `tools/b1d_ke_rows.py --free`, which solves through the reference runner's `free_part` (imported, not edited).
- Also copied unchanged from 6b64fb3e: `b1d_second_free.py`, `tools/b1d_free_tag.py` and the solver's own verification
  scripts and logs (`validation/turbmom_b1d_solver_free_*`); the frozen adapter's test reads them once the solver is in
  the checkout.
- Accepted solve: positivity (below), the frozen solver's tests (step, and residual scaled with its Jacobian, below 1e-8) and, new, the
  residual condition of the wall code with no Jacobian: each equation at each node over the sum of its own terms'
  sizes, limit 1e-4. A record carries it in `scaled_residual`.
- Manufactured solutions, plane and round jet, plane and round wake, mixing: all pass at order 2
  (`validation/turbmom_b1d_ke_free_mms.log`).
- Off-row status, mixing r = 0.3: turbulent from both starts, S 0.0707575; residual condition: 18 solves, none refused,
  largest 2.0e-8 (`validation/turbmom_b1d_ke_free_status.log`).
- **Jets and wake, with an altered model.** Every defined jet and wake is a frozen case, so they were run once with
  `C_mu = 0.072` and `C2 = 2.30` in place of 0.09 and 1.92 (`validation/turbmom_b1d_ke_free_altered.json`, committed
  before the first solve, not tuned). **This is not Launder-Sharma and no result.** Through the runner and the reader:
  plane jet, round jet and plane wake are turbulent from both starts, the two starts agree to 1e-14, the grid steps fall
  by about four per doubling (400 to 3200), no solve is refused, the largest accepted residual is 2.0e-11 and no node is
  non-positive (`turbmom_b1d_ke_free_altered.log`). The published model on these three flows has not been solved.
- **What the altered runs do not show:** the published model's convergence on these three flows. A second code for
  them came after the launch (above).

## Valid states only (SPEC section 12, 2026-12-23)

Every full solve a record rests on goes through `KELayer.newton`. It is accepted only if `k > 1e-300` and `eps > 1e-300`
at every interior node (the count is taken on the unknowns themselves; boundary values are prescribed and positive) and
its residual passes. The record stores `non_positive_nodes` (of accepted solves, 0 by construction) and
`solves_with_non_positive_nodes` (refused for it).

| Update path | Where `k` or `eps` is limited | Why an accepted state holds it |
|---|---|---|
| frozen Newton | each update kept within 0.2 and 5 times the old value (plus 0.2 of the maximum) | a limit on the step, not on the state: acceptance needs the full unlimited Newton step below 100 tol and the residual at every node |
| frozen time march | a floor of half the edge value, **a clip** | a path only: the march never returns an accepted solve except through Newton |
| `residual()`, `eddy()` | `max(k, 1e-300)`, `max(eps, 1e-300)` | cannot act on an accepted state (the count above), so the residual is that of the actual unknowns |
| carry-over between grids and domains | linear interpolation | a path only |

The second code does clip: its free-stream floors (below) act on the coefficients at 235 quadrature points of the
accepted mixing layer. No value of a record comes from it; the two-code comparison rests on that clipped code.

**The second code's floors** (the model page states none): `k >= 0.5 k_e`, `eps >= 0.5 eps_e` and
`eps >= 0.3 k eps_e/k_e` in the coefficients, active at 235 quadrature points at the accepted solution. It cannot do
without them: cut to 1/10 neither start settles and the two do not agree, so there is no value, and removed it finds no solution.
(Corrected 2026-12-23: this line gave the two starts' last iterates, 0.068 and 0.0003. They are not solutions and
depend on the machine.)
At 1/100, 4 points touch them and S is 0.070772 against 0.070763 (+0.012 %), a run its own settling test does not pass
(`turbmom_b1d_ke_second_floors.log`). The first code has no floor and gives 0.070757, 0.008 % from the second code as it
stands.

## Launch

Detached checkout of the judged commit, permission file naming that checkout, commit, `ke` and a fresh output directory,
then `python tools/b1d_ke_rows.py start --free --out DIR --run-rows --jobs 4`. Refused without the permission file
(`tests/test_b1d_ke_rows.py`). One record per row, each sealed by its hash in the run list `ke_runs.jsonl`. A part that
is stopped is solved again from its start. Permission file removed at the end.

**Resume.** A part keeps every finished solve on disk (`DIR/solves/free_NNN_*`, written atomically) and, started again,
takes each solve whose whole input it meets again from there and goes on after the last one; the folder is removed once the
record is written. Written parts are skipped: calling `start` again does both. Shown off the rows, stopped by killing the
process after the first, a middle and the last but one solve: the record's rows are identical byte for byte to an
uninterrupted run (`validation/turbmom_b1d_ke_free_resume.py`, `.log`).

## Reader

`python tools/b1d_ke_answers.py DIR --free --answers A --page P` (records of free shear only; `--trial` for r = 0.3,
`--altered` for the altered flows). Each start's status must be the scorer's own reading of its numbers, as the frozen
adapter requires. The mixing layer carries the two codes' difference on r = 0.3 (0.008 %); jets and wake are single-code.
Tested on r = 0.3, on the altered flows and on invented records for the five rows.

**Alone and together.** SPEC section 8 counts a row only if some column of the same document that passed checks 1 and 2
has an agreeing second code on that flow, so this column's jets and wake count in one document with the reference
columns (`tools/b1d_ke_join.py`) or with the comparison above.
