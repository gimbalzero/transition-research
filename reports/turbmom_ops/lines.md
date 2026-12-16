# Research lines: several foundations, one scoreboard

Adopted 2026-12-11 (owner decision). Until then one parent session dug into one family of rule (an algebraic mixing
length, Result 61). Seven derivations in a row came back negative (D38-D44) while the bar stayed at 45%. The project
now runs several independent **lines**, each built on a different foundation, competing on one scoreboard and sharing
all facts.

Machine-readable state: [lines.json](lines.json). Generated scoreboard: [scoreboard.md](scoreboard.md)
(`python tools/lines.py --write`). Goal and stopping rules: [goal.md](goal.md). Requirements every candidate rule must
meet: [requirements.md](requirements.md). What the benchmark covers: [coverage.md](coverage.md).

## Roles

| Role | Does | Never does |
|---|---|---|
| **Coordinator** (one session) | owns `main`, CI, the benchmark, the sealed held-out sets, verification, the judge and the scoreboard; merges shared facts; runs the strategy review; admits, benches and retires lines | propose physics; favour a line |
| **Line lead** (one session at a time per line, rotated) | pursues one foundation stated in its charter; keeps `lines/<id>/STATE.md`; may run one child session at a time | merge to `main`; edit the benchmark, the scorer, a vault or another line's files |
| **Scout** (`turbmom-scout`, isolated context) | fills the idea backlog with one-page charters from data anomalies, the negatives ledger, other fields and ideas from the owner or coordinator | run a line; judge |
| **Prior-art checker** (`turbmom-prior-art`) | before a derivation or an audition, and again after a conclusion, reports what the literature already says about the idea and about the failure it targets, and rates its novelty N0-N4 for the [novelty register](novelty.md) | propose physics; judge correctness |
| **Judge, discriminator, verifier** | unchanged ([orchestration.md](orchestration.md)); called by the coordinator for anything that reaches the scoreboard | |
| **Second-opinion judge** | a judge run on a different model family, see [second_opinion.md](second_opinion.md) | |

**Peers, not subordinates (owner setting, 2026-12-11).** The line leads are equal in
standing to the coordinator. Their sessions are rotated (see Session rotation below; the 2026-12-11 setting that they
are never archived was replaced by the owner on 2026-12-13). The coordinator does not direct a lead's physics and a lead may question the coordinator's reading of
a result, the scoreboard or the process, and may message another lead directly to share a fact, ask for a check or
propose a joint test. What stays separate is the duty, not the rank: one session (the coordinator) holds main, the
benchmark, the scorer, the vaults and the judge calls, so that no line marks its own work.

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

**Trial period (2026-12-11).** The structure on this page is frozen until each active line has three judged attempts.
Until then only faults are fixed (a rule that cannot be followed, a broken tool); roles, lanes, slots and stages are
not redesigned. At the end of the trial the strategy review judges the structure on what the lines produced.

## Compete on ideas, share facts

- Each line works on its own long-lived branch `line/<id>` and its own directory `reports/turbmom_ops/lines/<id>/`.
- **Shared at once, through the coordinator:** data directories, solver capabilities, verified reference-model
  numbers, and every judged negative (the ledger `discriminator/assumptions.md` and the derivation log). A line that
  rules something out tells the coordinator the same day; the coordinator merges it to `main` so no other line spends
  a session rediscovering it.
- **Not shared until judged:** a line's working ideas. Lines do not read each other's `STATE.md` drafts for ideas to
  copy; they read `main`.
- The scout is the only role that reads everything.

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
- number of fitted constants and of per-flow switches (both must be zero for a candidate, by the goal of
  2026-12-16; a rule with fitted constants is shown as a reference and cannot win);
- held-out result from the sealed set;
- judged attempts and the current run of negatives.

**Entry exam.** A new line first reproduces the plane channel and the pipe (the wall rows) with its own foundation.
Until it does, it stays in the sketch lane.
Before that, and before any session is spent, a foundation passes the **standing screen** in [entry_exam.md](entry_exam.md) (adopted 2026-12-13): it returns its prediction for the Couette-over-channel normal-stress ratio at matched local state and the four stress ratios per flow, on paper or from a cheap script.

**Winning.** The public rows rank the lines. A line is ahead only when it also holds on the sealed held-out set,
which no line sees ([vault/README.md](vault/README.md)), and uses no fitted constant ([goal.md](goal.md)). Tuning toward the public rows is the main risk of a
competition; the held-out set, the constant count and the judge are the guards.

## Turnover

- There are **four active slots** (the shared usage limit does not carry more: seven concurrent sessions stalled
  each other on 2026-12-11).
- **Minimum tenure:** a line gets three judged attempts before it can be displaced.
- **Three judged negatives in a row on the same foundation:** the line changes its foundation (a new charter, judged
  by the coordinator as different in kind, not a patch) or goes to the bench.
- **Bench, not delete:** a benched line keeps its branch and state and can return when new data or a new tool changes
  its odds. A line holding the best score stays on the scoreboard as the score to beat even when benched.
- **Fork:** if a sketch shows promise outside the line's charter, it goes to the backlog as its own charter and
  competes for a slot; the parent line stays on its charter.
- Lines are ranked for displacement by what they taught (doors closed cleanly, tools and data produced, held-out
  performance), not by the public score alone.

## When one line pulls ahead

The lines are not closed when one looks promising. The 46% of Result 61 looked promising, and digging only there is
how the project got stuck. Attention shifts in stages, each tied to evidence that has passed the claim lane, and the
other lines change role from competitor to adversary as the leader gets closer.

| Stage | Evidence (verified, judged) | What the leader gets | What the other lines do |
|---|---|---|---|
| **Promising** | entry exam passed and one positive result in the claim lane | first place in the judge and verification queue; may run two children | carry on unchanged |
| **Leading** | beats the best score on the scoreboard with fewer or equal constants | about half of the child-session budget; a sealed held-out reveal is prepared | carry on; one line is named **challenger** and spends half its time designing the rows and data on which the leader should fail |
| **Closing** | meets the public-row thresholds of tier 2 in [goal.md](goal.md) | the rule is frozen; sealed held-out reveal; second-opinion judge; outside reader | pause their own foundations for a fixed period (three working days by default) and attack: independent re-implementation, rows outside its coverage, the scout hunts flow classes it has not seen |
| **Survived** | holds on the sealed set and through the attack period | becomes the incumbent; work moves to tier 3 and to new flow classes | benched with their state kept; one independent line and the scout keep running |
| **Did not survive** | fails the sealed set or an attack finds a row it cannot pass | back to its own line with the failure named | resume where they paused; what they learned attacking is in the ledger |

Rules that hold at every stage:

- Resources move by child sessions, not by removing lead seats: every active line keeps its lead.
- Until a rule has survived, **at least one line on a different foundation and the scout keep running**. They are
  the insurance against the leader being wrong and the source of the attack.
- A line's judged negatives and tools are shared whether it is ahead or behind; a benched line's work stays in the
  ledger and the requirements list, so nothing learned is lost when a line stops.
- The coordinator decides the stage from the scoreboard and records it in the strategy review; a stage change is one
  of the things the owner is told about.

## Scout and backlog

The scout runs at every strategy review and whenever a slot opens. It writes charters to
[ideas/backlog.md](ideas/backlog.md). Sources: anomalies in committed data that no active line explains; the
negatives ledger read as constraints on what can still work; fields outside turbulence modelling; ideas from the
owner and the coordinator (added at any time, marked with their source).

Admission of a backlog idea: prior-art check with a novelty rating ([novelty loop](orchestration.md#novelty-loop)), then a sketch-lane **audition** (about two hours, one cheap decisive
test declared first), then a slot if one is free or a line is due for displacement.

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
