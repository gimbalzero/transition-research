# How the work is organised

Goal and tiers: [goal.md](goal.md). Requirements for a rule: [requirements.md](requirements.md). Procedures:
[orchestration.md](orchestration.md). State of each foundation: [lines.json](lines.json), shown in the generated
[scoreboard.md](scoreboard.md).

## Roles

| Role | Does | Never does |
|---|---|---|
| **Coordinator** (one session) | owns `main`, CI, the benchmark, the sealed sets, verification and the scoreboard; chooses the work; may propose physics | judge its own or a helper's work |
| **Helper session** | one bounded task on its own branch, reported once with a commit | merge to `main`; edit the benchmark, the scorer, a vault, the goal or the rules |
| **Judge** | rules on derivations, reservations and results | propose physics or fixes |
| **Referee** | checks the judge on big calls, from its own reading first | overrule the judge |
| **Discriminator** | designs the runs that separate rival explanations; hunts for anomalies | run the decisive test; judge |
| **Prior-art checker** | says what is already published and rates novelty | judge correctness |
| **Inventor**, **scout** | propose ways past one named blocker; find anomalies and single new foundations | run a solver on a proposal; judge; kill their own ideas |
| **Seeder**, **grower**, **librarian**, **examiner** | the four roles of an [idea round](idea_rounds.md): bring, build up, look up, test | each other's part |
| **Verifier** | replays logs and tests at a pinned commit | edit results |

A **foundation** (or "line") is a kind of rule: algebraic length, marginal stability, non-local stress and so on. All
are benched at present. A foundation is picked up when it is the best next step, by a helper with one task. Older files
speak of "line leads"; that role no longer exists.

## Two lanes

| | Sketch lane | Claim lane |
|---|---|---|
| Purpose | find out quickly whether an idea is worth a derivation | establish a result |
| Rules | about two hours per idea; one cheap decisive test written before it is run | the loop in [orchestration.md](orchestration.md#paper-first-the-research-loop) |
| Numbers | marked **screen-grade**; never in a result, the README or the scoreboard | count only after verification PASS |
| Held-out data | never touched | only through the [vault rules](vault/README.md) |

Every foundation first reproduces the plane channel and the pipe (mean profile and friction); until then it stays in the
sketch lane. One that claims to predict the stresses also passes the paper screen in [entry_exam.md](entry_exam.md).

## Turnover

- **Two failed freezes or test designs in a row on one idea:** re-derive from the broken assumption, or close it.
- **Three judged negatives in a row on one foundation:** change it in kind, or bench it. A benched foundation keeps its
  branch and can return when new data, a new tool or a new derivation changes its odds.
- Every judged negative goes into the ledger ([assumptions.md](discriminator/assumptions.md)) and `lines.json` at once.

## Winning

A rule is ahead only when it holds on the sealed held-out set and on rows outside its calibration set, with one frozen
constant set ([goal.md](goal.md)). A rule that leads on the public rows is frozen, revealed against the sealed set on
the owner's word, re-implemented independently, attacked by the scout, and shown to an outside reader.

The scoreboard (`tools/lines.py`) shows, per rule: the benchmark score, rows attempted and passed, fitted constants,
switches (must be zero), the held-out result and judged attempts.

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

The ladder is a screen on the in-house solvers and predates the 1-D benchmark. 1-D claims are scored on B1D
([SPEC.md](b1d/SPEC.md)); from the 2-D stage on, SU2 scores and requirement R11 applies.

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

## Scout and backlog

For several new foundations at once, use an [idea round](idea_rounds.md) (skill `turbmom-idea-round`): growing and killing are done by different agents.

Run the scout when a new foundation is wanted. Charters go to [ideas/backlog.md](ideas/backlog.md), with ideas from the
owner and the coordinator marked by source. An idea is admitted by a prior-art check, then a sketch with one decisive
test, then a helper task when it is the best next step.

## Strategy review (reports to the owner unprompted)

While rules are being worked on, write a dated entry in [strategy_review.md](strategy_review.md) when a stage ends, when
an idea or foundation is closed, and otherwise about once a day. While rule work is paused there is nothing to review.

1. What moved since the last review: rows, held-out score, or a question settled?
2. How many judged negatives in a row, and what do they have in common?
3. Is the frame itself the problem: a wrong row or band, or a class of rule that cannot pass ([goal.md](goal.md))?
4. One recommendation.

Tell the owner in a few sentences when a verified result moves a score, when two reviews in a row show no movement, or
when the review recommends a change of direction. Being stuck is reported, never left to silence.
