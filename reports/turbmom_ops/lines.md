# How the work is organised

Current setup, by owner decisions of 2026-12-15, 2026-12-16 and 2026-12-18. It replaces the four-slot competition adopted on
2026-12-11 (one lead session per line, a coordinator barred from proposing physics, a frozen trial period), which the
owner ended: it stalled on shared usage limits and produced no rule. What is kept from it is named below.

Goal and stopping rules: [goal.md](goal.md). Requirements every candidate rule must meet:
[requirements.md](requirements.md). What the benchmark covers: [coverage.md](coverage.md). Where every number in a
rule comes from: [constants.md](constants.md). Machine-readable state of the foundations: [lines.json](lines.json);
generated scoreboard: [scoreboard.md](scoreboard.md).

## Roles

| Role | Does | Never does |
|---|---|---|
| **Coordinator** (one session, autonomous) | owns `main`, CI, the benchmark, the sealed held-out sets, verification and the scoreboard; chooses what to work on, **may propose physics**, and hands derivations, runs and tooling to helper sessions | judge its own or a helper's work; skip the claim lane |
| **Helper session** (at most three at once, each with one bounded task and its own branch; models in `AGENTS.md`) | a paper derivation, a run, a tool, a literature audit; reports once, with a commit | merge to `main`; edit the benchmark, the scorer, a vault, the goal or the rules |
| **Judge, discriminator, verifier** (isolated contexts) | rule on every derivation, reservation and result ([orchestration.md](orchestration.md)) | propose physics or fixes |
| **Prior-art checker** (`turbmom-prior-art`) | reports what the literature already says and rates novelty N0-N4 for the [novelty register](novelty.md) | judge correctness |
| **Scout** (`turbmom-scout`, isolated context) | proposes new foundations as one-page charters for the backlog | run a line; judge |
| **Inventor** (`turbmom-inventor`, isolated context) | attacks one named blocker in the current work: candidate mechanisms, each with its kill screen | run a solver on a proposal; freeze; judge |
| **Referee** (`turbmom-referee`, isolated context) | checks the judge on big calls (bar moves, derivation passes before a freeze, PASS rows, a line killed); own reading first, then CONCUR / ADDITIONS / DISSENT | propose physics; overrule the judge |

**No one marks their own work.** This is the one separation that the old structure got right and that stays: whoever
proposes a rule never rules on it. Everything that reaches the scoreboard passes the judge in an isolated context and an
independent replay. (The earlier second-opinion judge from a different model family was removed by the owner on
2026-12-18; from the same day the referee checks the judge on big calls.)

**Foundations ("lines").** A foundation is a kind of rule (algebraic length, marginal stability, non-local stress,
statistical closure). `lines.json` records each one's attempts and judged negatives so that nothing learned is lost.
Foundations are worked on when they are the best next step, not in fixed slots. Where this page says "line lead",
read "the helper session working on that foundation".

**Session rotation (owner setting, 2026-12-13; replaces "permanent, pinned sessions").** A line lead is a role, not
a session. Every turn of a long session re-reads its whole context, so an old session is expensive however little it
does. The line's memory is its branch: `STATE.md` opens with a section **HANDOVER** of at most 60 lines (where the
line stands, what is closed with fact numbers, any open freeze or proposal with its SHA, the next step, pitfalls) that
a fresh session can work from without reading the rest. The coordinator rotates a lead (asks for the HANDOVER SHA,
archives the session, starts a fresh one on the same branch) when its context passes about 150k tokens, after every
third outcome, when a line is benched (archived, restarted only when unbenched), and whenever the owner asks. A fresh
lead reads `AGENTS.md`, its skill, its charter and HANDOVER, and opens older parts of `STATE.md` only for a named
question. The lead keeps HANDOVER current at every outcome, so a rotation never needs a long exchange. The same
applies to the coordinator: its hand-over is `RESTART.md`, and the owner can start a fresh coordinator from it.

**Message economy (owner setting, 2026-12-13).** Messages between sessions cost tokens on both sides, so the branch is
the record and a message is only a pointer to it. Send one only when the other side must act or decide: a freeze that
needs an acknowledgement, an outcome, a blocked state, a disclosed deviation, a fact another line needs now. One
message per event, at most about 120 words: the commit SHA, the verdict line verbatim, and what is asked. Details,
tables, caveats and paper rows go in `STATE.md` or the log on the branch, never in the message. No progress notes, no
acknowledgement of an acknowledgement, no restating what the commit says. Batch related events into one message. The
coordinator replies only with a ruling (ACK, conditions, or a refusal) and puts any long conditions in a file on main.
A freeze the coordinator has verified on the remote may be run without a second message unless the ack says otherwise.

## Compete on ideas, share facts

- Each line works on its own long-lived branch `line/<id>` and its own directory `reports/turbmom_ops/lines/<id>/`.
- **Shared at once, through the coordinator:** data directories, solver capabilities, verified reference-model
  numbers, and every judged negative (the ledger `discriminator/assumptions.md` and the derivation log). A line that
  rules something out tells the coordinator the same day; the coordinator merges it to `main` so no other line spends
  a session rediscovering it.
- **Not shared until judged:** a line's working ideas. Lines do not read each other's `STATE.md` drafts for ideas to
  copy; they read `main`.
- The scout is the only role that reads everything.

## Solver of record and dimensions (owner, 2026-12-18)

- (Owner, 2026-12-21: one dimension at a time. The 1-D set is scored with the verified 1-D solver, and SU2 scores rows from the 2-D stage on; see `benchmark_1d_design.md` section 20.) **SU2 is the solver of record for every row.** Our closures are compiled into SU2 built from source; the in-house
  solvers (1-D parallel, marching, similarity, `rans2d`, `flow3d`) are screening tools and cross-checks, and must
  reproduce SU2 on shared cases. The references on the scoreboard become SU2's own S-A, k-ω 2006 and SST (SST a reference by owner decision 2026-12-21).
- **Every rule and every row runs in 1-D, 2-D and 3-D**, plus whatever a row needs. A rule is written once as a
  tensor closure (R11). A 2-D or 3-D run of a flow that is 1-D on average must reproduce the 1-D answer: this
  dimension-consistency check is part of every claim.
- **Until the rows are re-set in SU2** and re-scored as a new benchmark version, the bar keeps the in-house v7 reading
  (v6's rows and bands, with each column's calibration and never-seen rows shown, owner decision 2026-12-19) and says
  that it is in-house.

## Two lanes inside each line

| | Sketch lane | Claim lane |
|---|---|---|
| Purpose | find out quickly whether an idea is worth a derivation | establish a result |
| Rules | time-boxed (two hours per idea by default); no derivation template; solvers may be run on a sketch; one cheap decisive test stated before it is run | the full paper-first loop: derivation, judge DERIVATION, discriminator DESIGN, frozen reservation, judge GATE, run, judge AUDIT, replay |
| Numbers | marked **screen-grade**; live in `lines/<id>/sketches/`; never on the scoreboard, never in the README, never cited as evidence | counted only after verification PASS |
| Held-out data | never touched | only through the vault rules |
| Record | a dated entry in `STATE.md`: idea, test, outcome, keep or drop | result and derivation files as today |

A sketch that survives becomes a derivation in the claim lane. Nothing skips the claim lane on its way to the
scoreboard. A sketch number that is later quoted as a result is an integrity failure.

## Scoreboard

One row per line and per reference model, generated from verified logs by `tools/lines.py`:

- benchmark score by the rule of the README bar (one frozen rule, families weighted equally);
- rows attempted and rows passed, so a young line is not mistaken for a failed one;
- number of fitted constants (fewer is better; each fitted once on declared calibration flows and frozen, goal of
  2026-12-18) and of per-flow switches (must be zero);
- held-out result from the sealed set;
- judged attempts and the current run of negatives.

**Entry exam.** A new line first reproduces the plane channel and the pipe (the wall rows) with its own foundation.
Until it does, it stays in the sketch lane.
Before that, and before any session is spent, a foundation passes the **standing screen** in [entry_exam.md](entry_exam.md) (adopted 2026-12-13): it returns its prediction for the Couette-over-channel normal-stress ratio at matched local state and the four stress ratios per flow, on paper or from a cheap script.

**Winning.** The public rows rank the lines. A line is ahead only when it also holds on the sealed held-out set,
which no line sees ([vault/README.md](vault/README.md)), and counts only rows outside its calibration set, with one
frozen constant set ([goal.md](goal.md)). Tuning toward the public rows is the main risk of a
competition; the held-out set, the constant count and the judge are the guards.

## Turnover

- **Two failed freezes or designs in a row on one idea:** stop and re-derive from the named broken assumption, or
  close the idea as a negative ([lessons.md](lessons.md)).
- **Three judged negatives in a row on the same foundation:** the foundation changes in kind (a new charter, not a
  patch) or goes to the bench.
- **Bench, not delete:** a benched foundation keeps its branch and state and can return when new data, a new tool or
  a new derivation changes its odds. The best-scoring rule stays on the scoreboard as the reference to beat.
- Foundations are ranked by what they taught (doors closed cleanly, tools and data produced, held-out performance),
  not by the public score alone.

## The test ladder (adopted 2026-12-16)

Status 2026-12-16: the first ladder (two baselines without near-wall damping) was NOT UPHELD by the judge and is
withdrawn ([report](judge/ladder_and_error_size_v1_audit.md)). The rebuilt ladder is UPHELD WITH LIMITS
([report](judge/ladder_rebuilt_audit.md)), and after its fixes the closing audit
([report](judge/instruments_closing_audit.md)) allows tiers 0a and 0b to be defined on it, within the limits stated
below.

A candidate climbs the cheapest step first. Every step has **one baseline to beat**: a textbook damped mixing length
(Van Driest damping, κ 0.41, A⁺ 26, outer cap 0.09 δ; in free shear a constant length across the layer with the
published per-flow constants), which shares no constant with the candidate and is registered as fitted
(`constants/baseline_textbook.json`). The rule, frozen in the script before its log: on the bar's rows, the candidate
beats the baseline on a step when it passes strictly more rows and its median miss on the rows both have is no larger;
a tie is "does not beat". A bare κy length is printed as a floor, and the fitted references beside it for scale;
neither takes part in the verdict. A candidate that does not beat the baseline has shown nothing (lesson of D76).

1. Paper derivation with its constants registry ([constants.md](constants.md)), then the judge (DERIVATION).
2. Wall flows (channel, pipe, Couette; the bar's 26 rows): seconds. The log-law slope and intercept the rule gives are
   printed as a reading only. Whether the rule produces the slope or takes it as input is recorded as a label in its
   registry and is ruled on by the judge in DERIVATION mode; the ladder does not test it.
3. Jets, wakes and mixing layers (the bar's 11 rows): seconds to minutes.
4. Boundary layers (the bar's 34 rows): minutes. A second inflow station is run as a reading only.
5. The 2-D separated flows (requirement R11): only for a rule that survives steps 2-4.

The ladder is a screen on the in-house solvers. A rule that climbs it is then set up in SU2 and run in 1-D, 2-D and
3-D with the dimension-consistency check before any claim (see "Solver of record and dimensions").

What a step shows and does not: "beats the textbook baseline on step N" means more rows passed than that baseline on
the bar's rows at the ladder's grids. It is not a bar pass and not a win over S-A or k-ω; it does not show that the
rule produces the log law or that its answer is independent of the inflow (both are readings only). Counts are tied to
the ladder's grids: the baseline passes 22 boundary-layer rows there and 18 in the ladder's reading at the bar's grid,
and that reading does not reproduce the bar exactly (it gives the Principle 8 where the bar counts 12), so the
baseline's 18 is not shown to be like-for-like with the bar's S-A 19. What is firm: by the frozen rule a candidate
needs 23 of 34 on step 4, and no fitted reference reaches that. A step-3 win by one row cannot be told apart from the
baseline's r = 0 mixing-layer artefact (scored as no value for the baseline only; a candidate row set by the same
floor is not flagged).

**Ladder v2 (owner decision 2026-12-20; [gate](judge/ladder_v2_gate.md)).** A row whose value is not reproducible
across machine classes is scored "no value" for every rule, the textbook baseline included, and its value is not
printed (`MACHINE` in the script). A row enters when, for at least one rule the ladder runs, on the ladder's own recipe,
its primary value differs by more than 2% between two tested classes (AVX-512 and AVX2) or one of its two-grid marks
differs between them; evidence from a committed script comes first, and a row leaves only by a further versioned
change. One row is listed: the wall-jet y_m/y_½ (3.2-3.4% between classes; evidence in
`nightly_drift/ladder_wj/`). Step 3 therefore scores 10 of its 11 rows for every rule. v2 was adopted after both
classes' step-3 outcomes were known; its entry removes a row the baseline fails, so it can only hurt a candidate.

Steps 2-4 are `validation/turbmom_ladder.py`. They are screens in the sketch lane until the rule is frozen and the
claim lane's reservation, gate, audit and replay are done; only then does a number reach the scoreboard.

## When a rule pulls ahead

A rule that leads on the public rows is frozen, revealed against the sealed held-out set, sent to an outside reader, and
attacked: an independent re-implementation, rows outside its coverage, and the scout
hunting for the flow on which it should fail. Until it survives that, work on at least one other foundation
continues.

## Scout and backlog

The scout runs at every strategy review and whenever a foundation is benched. It writes charters to
[ideas/backlog.md](ideas/backlog.md). Sources: anomalies in committed data that no active line explains; the
negatives ledger read as constraints on what can still work; fields outside turbulence modelling; ideas from the
owner and the coordinator (added at any time, marked with their source).

Admission of a backlog idea: prior-art check with a novelty rating ([novelty loop](orchestration.md#novelty-loop)), then a sketch-lane **audition** (about two hours, one cheap decisive
test declared first), then a helper session when it is the best next step.

## Strategy review (reports to the owner unprompted)

At every second heartbeat the coordinator writes a dated entry in [strategy_review.md](strategy_review.md):

1. Did any line move the bar or the held-out score since the last review?
2. Judged negatives in a row, per line and overall.
3. Which lines are due for a change of foundation, the bench, or displacement.
4. Is the frame itself the problem: are the benchmark rows and bands right; does the evidence now suggest that no
   rule of some class can pass (see [goal.md](goal.md), impossibility results)?
5. One recommendation.

**The owner is told, in a few sentences, when:** a result is verified that moves the bar or the held-out score; or
no line has moved either for two reviews; or the review recommends a change of direction, a retirement, or a change
to the goal or the benchmark. Silence is not allowed to mean "stuck".

## What a line lead may change

Its own branch and directory; new files under `validation/`, `src/turbmom/` behind options, `data/`; entries in the
derivation log and the ledger through a coordinator merge. Defaults stay unchanged, as before. The benchmark, the
scorer (`tools/progress.py`, `tools/lines.py`), the vault, `AGENTS.md`, the skills and the agents change only through
the coordinator.
