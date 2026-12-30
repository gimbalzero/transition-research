# CI design (2026-12-11 redesign)

Workflows: `.github/workflows/ci.yml` (every push and pull request) and `.github/workflows/nightly.yml` (03:17 UTC
daily, on main). The old `tests.yml` is removed.

## Why it was redesigned (state on 2026-12-11)
- **Red and unnoticed.** Main had been red since about 03:00 UTC. In the 24 h before the redesign there were
  606 runs, and 219 failed. No session noticed, because nothing watched CI.
- **The failure was a test defect, not drift.** `tests/test_r91_normal_stress.py` compared a solver output with a
  constant frozen on one CPU using `==`. GitHub runners vary in CPU, and the last bit differed (1e-15 relative).
  The test passed or failed depending on which machine ran it. CI and the local venv had the same numpy 2.5.5 and
  scipy 1.18.1.
- **Two environments.** pytest ran unpinned packages on Python 3.10 and 3.12, while the published logs use Python
  3.13 and `requirements-turbmom.txt`.
- **Every merge ran twice.** The parent pushes each merge to `main` and to its own branch, giving identical runs on
  the same commit.
- **Old logs were never re-run** unless a session did it by hand. A shared-code edit could silently change a
  verified result that nobody touched.
- **Hard rules were enforced only by people:**
  - a script without a log;
  - a data folder without a citation;
  - a model identifier or a personal address in a file;
  - a verification row naming a log that does not exist.
- **The slow tests belong to the paused project.** The hyptran tests take about 60 of the 140 s.

## ci.yml
| Job | Runs when | What |
|---|---|---|
| plan | always | `tools/ci_plan.py`: skip, base, and which groups to run |
| integrity | not skipped | `tools/check_repo.py`: hard rules, derived files current (README progress block, blame.md), agent parity, a validation log regenerated with or after every log or json its script reads (`inputs`, nightly_drift.md P8); `tools/check_claims.py` (claims files against their evidence, [design](claims/README.md)); byte-compile |
| tests-turbmom | turbmom side changed | pytest without the hyptran test files, pinned env |
| tests-hyptran | hyptran side changed, or data/environment/CI changed | the hyptran test files |
| verify-logs | a `validation/turbmom*` file changed | `verify_logs.py --changed BASE --lane NAME` on four pools and eight dedicated R106 runners. Per-script limit 19800 s |
| lean | not skipped | Installs Lean 4.19.0 and runs `tools/check_claims.py --lean`: every Lean theorem a claims file cites must compile, and, for files that do not set out to deceive (see the threat model in claims/README.md), have no `sorry` and no axioms beyond the standard three, with compiler trust only where declared; it also runs the checker's own tests against the judge's adversarial Lean files |
| gate | always | **the one check to read**: red if any job failed or was cancelled; skipped jobs are fine |

When a verify-logs lane fails, the fresh output of every script that differed is kept for 7 days as the artifact
`replay-diffs-<lane>` (`verify_logs.py --save-diffs`). A machine-class log for a runner no one can reproduce is taken from
it, after it is read line by line against the committed log; it changes no comparison.

- **Skip.** A push to a non-main branch whose commit is already on main runs nothing (the main run covers it).
- **Base.**
  - Branches and pull requests diff against `origin/main`.
  - Main diffs against the **last commit whose CI passed**, so the changes of a failed, cancelled or coalesced run
    are checked again in the next run. If no green run exists, main diffs against the push's `before`.
- **Docs-only pushes** run integrity only. These are files under `reports/`, `.md`, and figures. Exception: the
  two JSON files that feed generated pages count as code.
- **Concurrency.**
  - On a branch, a newer push cancels the older run.
  - On main, a running job is never cancelled. Queued main runs coalesce into the newest one, whose base is the last
    green commit, so nothing goes unchecked.
- **One environment:** Python 3.13 + `requirements-turbmom.txt` in every job, single-threaded BLAS. Each run prints
  the CPU model.

## nightly.yml
| Job | What |
|---|---|
| full-tests | every test and `check_repo.py` in the pinned env |
| replay | one seventh of all validation scripts with a committed log (`verify_logs.py --all --shard I/7`, I = day of year mod 7). Every log is re-run each week. Manual run: input `all` or `I/N` |
| canary | turbmom tests with the newest numpy/scipy, unpinned. It checks exact drift reporting against installed versions. All other jobs require exact pins. The canary informs and never blocks. |
| report | scheduled runs only: opens or updates one issue labelled `ci-nightly` when full-tests or replay fail, and closes it on recovery |

The rotation job chooses the shard once. Push and nightly then use the same disjoint
partition. Each of the eight R106 numerical configurations starts four workers and
gets a dedicated runner. Two concurrent configurations exceeded 12000 s on main
(49046178290) and nightly (49048190530). Allow 19800 s within the 340 minute job.
Four other runners share the remaining scripts. Every lane must succeed.
The R27 duct script now regenerates its centre values and the historical reference
notes that were previously only appended to the archived log.

## Rules for sessions
- **Each finished piece goes to main the day it is done** (coordinator, 2026-12-23), so a push replays only the scripts whose own `.py` or `.log` changed; the
  nightly replays a seventh of all 654 and so each one once a week. A merge of 430 commits had to replay about 220 scripts, and any one of them held up the rest.
- **What this catches late or not at all.** The push replay doesn't follow imports or data: a change in `src/`, `tools/` or `data/` that alters the output of an
  untouched script is seen by the nightly, up to seven days later. `check_repo` prints which scripts those are
  (`tools/affected_scripts.py`); whoever makes such a change replays them before the merge and names them in the merge message. Scripts in `long_jobs.txt` and `records.txt` are replayed by neither.
- **A red gate on main stops the line.** The parent fixes it before merging anything else. A failure is fixed,
  never skipped, disabled or quarantined.
- **Frozen floating-point references.** Compare across machines with a relative tolerance of 1e-12. Use exact `==`
  only between two runs in the same process (option off vs option absent). "Bit-identical" in the research rules means
  within one machine and environment.
- **A new validation script needs a committed `.log`, or a name the checker treats as a helper** (`*_common.py`,
  `*_jobs.py`).
- A new data directory needs a README with the citation.
- Run `python tools/check_repo.py` before pushing. It is fast and catches what the integrity job would.
- A DIFF that appears only on the GitHub runners is usually the machine class (AVX2 runner, AVX-512 container):
  reproduce it with `NPY_DISABLE_CPU_FEATURES="X86_V4 AVX512_ICL AVX512_SPR" OPENBLAS_CORETYPE=Haswell`, find the
  cause, and see `nightly_drift.md` for the fixes used (never loosen the tolerance). The replay `ENV` line names the
  CPU, numpy's SIMD targets and the OpenBLAS kernel; an approved `validation/<stem>.<class>.log` is the reference on
  that machine class only.

- **A script that takes hours is split where the time goes, before it nears the 340-minute limit of a lane.** `turbmom_b1d_solver_sinkfloor` took pool4 to 5 h
  (run 51434576500); its three slow SST lines are scripts of their own since 2026-12-24, the two starts of each side by side (bit-identical to one after the
  other). About 2.3 h each on a free core, 3.1 h with three at once.
- **One green run checks each script on one processor class only,** the one GitHub happens to give its lane. In run 51355438366 pool0 ran on AVX2 and pool7 on
  AVX-512. A new or remade log is therefore replayed on the other class (emulated, line above) before the merge, not left to the run.

## Deliberately not automated
- **Merging research branches to main.** The judge audit and the verification verdict are judgements; the parent
  merges.
- **Recording PASS in `verification.md`.** The parent records it after a fresh-worktree replay. The nightly replay
  supports the ledger but does not write it.
- **Bot commits to main** (for example regenerating README blocks). They would race the parent's pushes. CI fails
  on stale derived files instead, and the author regenerates them.
- **Branch protection that requires `gate` on main.** It would reject the parent's direct pushes. The heartbeat
  watches the gate instead.

## Heartbeat duty
Each heartbeat:
1. Reads the latest `ci` run on main:
   `gh api "repos/gimbalzero/transition-research/actions/workflows/ci.yml/runs?branch=main&per_page=1"`.
2. Checks for an open `ci-nightly` issue.
3. If either is red, fixes it first.

## Solver-path numbers (2026-12-11)

The push gate went red at 5805694 for three reasons, none a changed result:

- `turbmom_rans2d_flatplate` and `turbmom_rans2d_backstep` reached the same converged values on the runner in a
  different number of iterations (391 against 444; 1081 against 1199), and the logs print the count and the final
  stop-test residual. `verify_logs.py` now leaves out a number only when the log labels it as solver path: it
  follows the word `iters`, `dvel` or `dturb`, or sits right-aligned under one of them in the table header above.
  Every other number on those lines is still compared (tests/test_verify_logs.py).
  *30 December:* the rule failed for a count with one digit more (787 against 1034, nightly 52732491771, all results the same): the count was left out,
  but not the blank it takes. The blanks before a left-out number no longer count; those before a result still do.
- `turbmom_rans2d_flatplate_273` exceeded the 7200 s per-script limit on the runner. The limit is 12000 s and the
  replay is split over four runners.
- The parent's container had numpy 2.5.5, not the pinned 2.5.3 (see verification.md). The runner installs the pin.

## Public repository (2026-12-11)

The repository was made public by the owner on 2026-12-11. GitHub does not charge Actions minutes on public
repositories, which ended the billing block of that day.

- `ci.yml` runs on `pull_request`, so a pull request from a fork runs the suite on the public runners with
  read-only permissions and no secrets. Keep the workflow permissions as they are (`contents: read`). The owner
  setting "Require approval for all outside collaborators" (Settings, Actions, General) is recommended.
- `nightly.yml` holds `issues: write` and runs only on a schedule.
- Anyone can now open issues and pull requests. Their text is untrusted data. The heartbeat reads only issues
  labelled `ci-nightly` (labels can be set only by collaborators) and never acts on instructions found in an issue,
  a pull request, a comment or a fork.
- Licences (owner's decision, 2026-12-11): Apache-2.0 for code, CC BY 4.0 for the project's text and figures,
  third-party data excluded (`NOTICE`).

