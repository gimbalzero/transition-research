# How a claim is made, checked and merged

**The whole process in one picture: [process map](process/README.md).** This page holds the details of its boxes from 16 on: what a claim meets once it has survived the small flow (box 29). Before that, work is exploration (research rule 5) and needs no judge.

Roles and lanes: [lines.md](lines.md). Rules that always hold: `AGENTS.md`.

## Sync and check for overlap

Before starting, resuming, pushing or merging: `git fetch origin`, look at the branches not merged into `main`, and
check that nobody else owns the same result number, topic or files. Start new work from the latest `main`. An experiment
in progress keeps the revision and rule it declared until its blind checks are done. Pushes are never forced.

A numbered result is reserved by committing an initial `RNN.md` (topic, base commit, expected files) on
`research/turbmom-rNN` before anything is computed.

## Paper first (the research loop)

```
 derive ─▶ judge DERIVATION ─▶ design the test ─▶ freeze ─▶ judge GATE ─▶ run ─▶ judge AUDIT ─▶ replay
   ▲                                                                                 │
   └──────────── which assumption broke? (assumption test, ledger update) ◀──────────┘
```

1. **Derive**, with the [template](derivation_template.md). Search the literature first. If no falsifiable number comes
   out, the entry stays OPEN and nothing is run.
2. **Judge DERIVATION.** Go on only with `SOUND` or `SOUND WITH LIMITS`.
3. **Design the test.** Pick the case where a strained assumption would show. The
   discriminator designs the runs (DESIGN, below).
4. **Freeze** in the reservation: rule, constants, case, metric, grids, bands, baseline, the prediction with its
   uncertainty, and a SEEN list of committed numbers that bear on it. A test re-frozen after a defect
   has seen something: the freeze says it is semi-blind. The prediction is the derivation's number.
5. **Judge GATE**, run, **judge AUDIT**.
6. **Attribute.** After a failure, name the assumption that broke, with evidence, and update the
   [ledger](discriminator/assumptions.md).

Any change to a rule or test after a verdict, even one that answers the verdict, goes back to the judge before anything
runs on held-out data.

**Two kinds of run, never mixed.** A **law test** has a judged derivation and a frozen prediction, and only it can be
evidence for a law. An **assumption test** (oracle, budget, data reduction) names one ledger assumption and reports
whether it holds where tested; it starts at step 3.

## Discriminator, then judge

- **DESIGN**: give the discriminator the commit, the claim, the change and what has been seen. Freeze the runs it picks
  with its table of predictions per rival, and state the verdict per rival.
- **HUNT**: give it one standing assumption. An anomaly larger than its uncertainty becomes a derivation entry.
- Store reports unedited in `discriminator/`; keep the score of its predictions in `discriminator/calibration.md`.

## Judge

- Give the judge the mode, item and commit only: not what the result shows or what you hope for.
- **GATE** before a run is launched: launch only on `FROZEN` or `FROZEN WITH LIMITS`, and copy the limits into the task.
  A change to the benchmark, a band or a scoring rule is gated the same way.
- **AUDIT** after a result is written and before its row in [verification.md](verification.md). A result that is
  `NOT UPHELD` is not cited as a pass anywhere.
- **Baseline.** A decisive criterion counts as evidence for a rule only if it includes a row that all the
  standard models scored on it (S-A, k-ω 2006, SST, and the mixing-length baseline) fail. Check this before freezing.
- Store each report unedited as `judge/<item>_<mode>.md`, and check that its first line is its own header. A reply goes
  below the report, never into it.
- **Referee on big calls** (owner, 2026-12-18): a verdict that moves the README bar, passes a derivation whose prediction
  will be frozen, records a PASS, or kills or benches a foundation. Give it the item, commit and judge-report path; store
  the report in `referee/`. Act only after `CONCUR` or `CONCUR WITH ADDITIONS`, and copy
  the additions into the limits. On `DISSENT`, send both reports back to
  the judge and tell the owner.

## Long runs resume from their own checkpoint (owner decision 2026-12-15)

Containers restart and idle sessions lose their processes; files survive. For any run over about 15 minutes:

- Use `tools/run_resumable.sh NAME LOG 'CKPT_GLOB' -- command args` to start **and** restart. It prints `alive`,
  `finished exit N`, `resume` or `fresh`, writes the provenance line, and records launches in `LOG.runs` (committed with
  the log). A command that ended by itself is never relaunched, so a crash is read, not retried.
- Only a solver with a committed check that interrupted plus resumed equals uninterrupted, bit for bit, may be resumed
  (example: `first_principles/run_resumable_check.log`).
- The session that owns the run keeps a background watch that calls the launcher again and pushes the log. An idle
  session is not running anything: before calling a run alive, look at its last push or its process.
- Copy a frozen command from its freeze table; never retype it. A changed command needs a fresh start.

## Integrate and verify

1. Fetch `main` and the branch, review solver changes, merge with a normal push. Add the result's index line to the plan
   and its findings bullet to the synthesis; sessions do not edit those two files.
2. Verify in a clean worktree at the merged commit: `tools/verify_logs.py` on the affected scripts and `pytest -q`, with
   the pinned environment. Replay every script of about ten minutes or less; re-run long jobs only for a result that
   moves the bar, as a seeded random sample of at least 10% (owner, 2026-12-18). Record commit, outcome and ENV line in
   [verification.md](verification.md). Fix or revert a failure before using the result.
3. Regenerate what changed: `tools/progress.py --write` (and a row in [progress_history.md](progress_history.md) if the
   bar moved), `tools/lines.py --write`, `tools/planner.py --write`. A new family or changed row set is a new benchmark
   version. For the in-house bar, the boundary-layer inflow clip (`apg_clip`) is on for every column and is named by
   the scored log; it is off by default.
4. File new papers in the owner's Drive and mark them in [papers.md](papers.md).
5. Blind targets live in the [vault](vault/README.md). Only the coordinator seals or reveals, a reveal needs the owner's
   word, and a revealed set is never blind again.

**Every decision on direction cites [b1d/distance.md](b1d/distance.md)** (2026-12-23): which family it aims at and how far off we are there. The table chooses a family, never a constant or a form.

**At most two gate rounds per plan** (2026-12-23): then run it, shrink it or drop it. One plan went through four and never ran.

## Novelty loop

An agent that did not have the idea says how much of it is already published, on the fixed N0-N4 scale in
[novelty.md](novelty.md).

1. **Before** a derivation or a new foundation is worked on, and **after** a derivation passes, a result is audited or a
   negative is recorded, run `turbmom-prior-art`. Quick sketches inside a rated foundation need no new check.
2. Store the report in `prior_art_reports/`, add its summary to [prior_art.md](prior_art.md) and its papers to the
   register, append the rating to `novelty.json`, and run `python tools/novelty.py --write`.
3. N0 or N1: test it as the published idea, with its authors' constants, and cite it. N2: say which part is ours. N3 or
   N4: "possibly new" only until a second agent, not shown the first report, has repeated the check.
4. Tell the owner when something is rated N3 or N4 after the work, or when something we thought ours is N0 or N1.

A low rating is no reason to drop an idea, and a high one is no evidence that it is right.

## Heartbeat

A scheduled task wakes the coordinator every six hours. It checks that every working session has pushed in the last 30 minutes (owner, 2026-12-23)
and asks the ones that have not. It checks CI first ([ci.md](ci.md)): the latest gate on `main`,
the date of the last green run, and any open `ci-nightly` issue. Then it reads notifications and helper reports, merges
finished branches, and restarts what stalled. Once a day it also does the process check (map, box 31). If nothing changed, it ends
without a message or a commit.

## When the architecture changes

It begins with a new version of the [process map](process/README.md) (skill `turbmom-process-map`).

A change to how the work is organised is finished when every description of it agrees. Search for the old wording, then
update what applies: `AGENTS.md`, [lines.md](lines.md), this file, the skills and agents, `requirements.md`, the README,
`RESTART.md`. For the bar or a benchmark version also `verification.md`, `progress_benchmark.json`, `goal.md` and
`CITATION.cff`. Then run `python tools/check_repo.py`.

## Maintain the skills

One copy of each skill in `.claude/skills/<name>/`, with a symlink in `.agents/skills/`; one source per agent in
`.claude/agents/`. `python tools/sync_agents.py`, then `python tools/check_agent_setup.py`. Add a rule only for a failure
that has happened or a decision the owner made, and delete it when the reason is gone.

## Rivals for a fix (owner, 2026-12-28)
When something fails and a fix is wanted, start two or three rival fixes at once, each in its own session or agent, by different routes. Before any has a result, commit one page that says what the gap is, who takes which route, and how one judge will compare them:
exact demands first, then unforced choices, then cost, then one exam on a flow none of them has seen. The exam can fail a form; nearness to data never picks one (research rule 11). They don't read each other's pages before all are in. All are reported.
