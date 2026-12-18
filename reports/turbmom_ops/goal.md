# The goal, what counts as done, and what counts as impossible

Adopted 2026-12-11. Until this date the goal ("one simple rule for every flow") had no threshold, no limit on
constants and no point at which a class of rule would be given up. This file fixes them. It changes only with the
owner's agreement and a dated note here.

## The claim being pursued

One statement of how turbulent eddies carry mean momentum, with **no fitted constants and one code path**, that
predicts the benchmark quantities of every flow family in [coverage.md](coverage.md) from geometry, fluid properties
and the driving force, with no per-flow switch and no validity window.

**No fitted constants (owner decision, 2026-12-16).** No number in the rule may be set by matching data, even once and
on one reference flow. Every coefficient must be derived (from the governing equations, an exact limit, an integral
constraint or a stated consistency condition) or computed dynamically from the flow's own state while it is solved.
Pure numbers that a derivation produces (π, 1/2, 3/4) are allowed; so is a derived number whose derivation passes the
judge.

**What counts as derived (2026-12-16).** A number, a threshold level or a structural choice counts as derived only
when (a) the condition that fixes it was committed before its value was known (the registry records both commits and
the check verifies their order), (b) the judge has passed the derivation, and (c) it has predicted something on a flow
it was not conditioned on. A condition picked afterwards because it lands on a fitted value is a fit. Every rule
carries a registry of the numbers and choices in its scanned code (not every number the rule could use; see below), each labelled exact, derived, measured, fitted, chosen or
numerical ([constants.md](constants.md), `tools/constants.py`). Limits found by the judge on 2026-12-16
([report](judge/error_size_and_registry_audit.md)), answered the same day; re-audit UPHELD WITH LIMITS ([report](judge/registry_reaudit.md)). What the check does: every numeric literal
other than 0 and 1 in the scanned units of the rule's code, recorder branches included, is registered by its place;
the constants' values are checked; the scorecard harness of path 'sigma' is registered separately (the Principle: 6
fitted as a lower bound, 26 chosen). It does not catch a number built without a literal, scan the validation
post-processing, trace the FULL configuration, or verify a derived label's verdict; and nothing in the check ties a derived entry's cited derivation to that
constant or its cited prediction to a prediction, so a derived label always needs the judge's own ruling on that entry
(closing audit, [report](judge/instruments_closing_audit.md)). The scoreboard shows three counts per rule: **fitted**, **measured** (a universal input taken
from experiment, such as κ) and **chosen** (a convention no derivation produced). The top goal needs all three to be
zero. A rule with zero fitted and one measured input is a real step and is shown as such; it is not the goal.

**Computed from the governing equations (owner ruling, 2026-12-16 about 22:35 UTC).** A number that the rule's own code computes by solving the Navier-Stokes equations on a canonical problem with no parameter (for example an exact solution of the equations, or a small resolved wall cell), with no number tuned to any data and every numerical setting (box, grid, time step, averaging time) shown converged, counts as derived, under conditions (a) to (c) above: the problem, its solver and the selection of the solution are committed before the value is known. A number read from a published simulation or experiment, a DNS table included, still counts as measured. A model coefficient set so that the model reproduces a statistic of one reference flow (for example β* set from the stress ratio and Sk/ε of homogeneous-shear DNS) is not read; it is set by matching, so it counts as fitted on a reference flow, even when the flow is canonical and parameter-free (owner ruling, 2026-12-18, on D82). The same holds when the statistic comes from our own simulation: the 2026-12-16 ruling covers a number that is itself the quantity in the rule (such as B), not a target that a model coefficient is tuned to reproduce (owner ruling, 2026-12-18, on D82 route c).

**Taken from published theory (owner ruling, 2026-12-16 about 23:45 UTC).** A number that a published theory derives from its own stated premises, with no matching to data, may be used. Three conditions apply.
1. The derivation is read and checked by us: a prior-art report that follows it step by step and finds no number set from data.
2. We verify that there is no other way: no derivation of our own from the governing equations, and no computation under the ruling above, is available for that number.
3. The theory stays open to question. Its premises are listed as closure assumptions, and a test of the rule may falsify them.

Only extremely fundamental results (for example exact symmetry, dimensional analysis, exact limits of the equations) are exempt from condition 3. Such a number is labelled chosen in the registry, with the source theory and the check named, until the registry tool has its own class for it. It never counts as derived.

A rule that uses fitted constants (the Principle: κ 0.401, A 25.2, p 0.639, q 0.352, c 1.118 and the damping exponent
1/2, each fitted once on a reference flow) and the standard models (S-A, k-ω) are **references**: they are scored and shown, labelled with
their number of fitted constants, but cannot reach tier 1 or above. A constant-free rule that scores below a fitted one
still counts as progress.

"Simple" is measured, not felt: the registry counts (fitted, measured, chosen), the number of closure assumptions,
the number of transported fields, and whether each term follows from the governing equations or is a closure
assumption (the derivation template separates them).

**Inputs.** Geometry, fluid properties and the driving force. Where a benchmark row starts a marched layer from a
measured inflow profile, the row is run from two inflow stations and the difference is reported; a rule whose score
depends on the inflow by more than 2% has not predicted that row. (The ladder prints the second inflow as a reading
only; this rule is applied in the claim lane, at the audit of a result.)

## Tiers of success

| Tier | Condition | What may be said |
|---|---|---|
| 0, where we are | no constant-free rule scored yet; best rule with fitted constants 39.2% (up to 42.2%; the Principle, 6 fitted) on benchmark v6 (reading of Result 116, shown by owner decision 2026-12-18 with 541 of 542 replay jobs identical), against the standard models k-ω 37.6% and S-A 30.5% (both with fitted constants) scored by the same code and rules; held-out 1/8 on Result 61's own eight held-out checks (not re-read); the sealed set of nine has not been revealed | "a benchmark and a ledger of judged negatives; no unifying rule yet" |
| 0a, a constant-free rule exists | a rule with zero fitted constants passes the judge (DERIVATION), runs the wall step of the test ladder ([lines.md](lines.md)) with every value converged, and beats the textbook baseline there by the ladder's frozen rule | "a rule with no fitted constants for pipes and channels", with its measured and chosen counts and its error size |
| 0b, constant-free across families | the same rule beats the textbook baseline on the wall, free-shear and boundary-layer steps of the ladder, verified in the claim lane | "a rule with no fitted constants across wall, free-shear and boundary-layer flows", with its error size beside the fitted references |
| 1, better than the standard models everywhere | one rule **with zero fitted constants** ahead of both reference models in **every** family, and on the sealed held-out set | "one rule that beats the standard one- and two-equation models across the tested families" |
| 2, a working unification | at least 80% of rows in every family, at least 6 of 9 on the sealed held-out set (`heldout1`, nine targets), zero fitted constants, no per-flow switch, second-opinion judge agrees | "one rule for the tested families", with the families named |
| 3, the stated goal | tier 2 at 95%, held on a second sealed set drawn from flow classes added after the rule was frozen, and checked by an outside researcher | "one rule for every flow tested", with the coverage table attached |

No tier permits the words "all flows" or "turbulence is solved". The coverage table says which classes are tested.

**Limit on tiers 0a and 0b (2026-12-16).** The first ladder's two baselines had no near-wall damping, so any rule
with a sublayer correction beat both; the judge did not uphold it and it is withdrawn
([report](judge/ladder_and_error_size_v1_audit.md)). The rebuilt ladder has one baseline to beat, a textbook damped
mixing length with textbook constants and nothing shared with the candidate, on the bar's rows, with its rule frozen
before its log; the judge upheld it with limits ([report](judge/ladder_rebuilt_audit.md)). After its fixes the closing audit allows
the tiers to be defined on it ([report](judge/instruments_closing_audit.md)), with these limits: beating the baseline
is not a bar pass and not a win over the standard models; it does not show that the rule produces the log law or is
independent of the inflow; counts are tied to the ladder's grids; a one-row win on the free-shear step is not
distinguishable from an artefact in the baseline. On boundary layers a candidate needs 23 of 34 rows, which no fitted
reference reaches.

**Two scores, one bar.** The bar counts rows inside the measured band and does not change. Beside it, the error-size
score ([error_size.md](error_size.md), `tools/error_size.py`) says how far outside the band each rule is, in units of
the band's half-width, so that a rule that is close is not scored like one that is nonsense. Tiers are decided by the
bar; the error size is reported with every claim. The bands and the thresholds 80% and 95% are this project's own
choices ([coverage.md](coverage.md)). Tier 2's 80% in the separated family needs four of five rows, and two of them
(the airfoil and the cylinder) cannot be run by any solver here yet: until they can, tier 2 is out of reach for every
rule, and the family's score is reported with that stated.

## Impossibility results are deliverables

If the evidence says a **class** of rule cannot pass a stated set of rows, that is a result, and a line may pursue it
on purpose. It must be stated as a claim about a defined class (for example "any eddy viscosity that is a local
algebraic function of wall distance, local shear and one edge constant"), list the rows it cannot pass together, and
rest on an argument that covers the class, not on the failure of the members tried. The existing negatives are worded
"of the forms examined"; turning one into a class statement needs its own derivation and judge review.

D44 (one free-shear constant cannot serve seven rows) and D39-D43 (no wall owns the separated shear layer) are the
first candidates.

## When to stop a class, a line, or the project

- A **line**: the turnover rules in [lines.md](lines.md).
- A **class of rule**: when an impossibility result for it passes the judge, no line may start on that class again
  without new data that breaks a premise of the result.
- The **goal as worded**: at a strategy review, if three foundations in a row have been benched with no rule reaching tier 0a,
  or an impossibility result for constant-free rules of a stated class passes the judge, the coordinator recommends to the owner a narrower goal (named families) or
  a different kind of object (for example a rule with one transported field). The owner decides.

## What is publishable now (independent of finding the rule)

1. **The benchmark.** 76 rows in four families with measured ranges, the scoring rule, the two-resolution check and
   a commit-reveal held-out set; standard models at 30-38% in the reading of Result 116, the best single rule at 39% (up to 42%) under the same reading, ahead of k-ω by about two cells only. Every rule scored still uses fitted constants.
2. **The ledger of judged negatives.** Which assumptions break where, each with its data-only test and judge report.
3. **The Principle as a fitted reference**, with its component-by-component novelty audit
   ([report](prior_art_reports/novelty_audit_principle.md)): most parts are published; the free-shear extension and
   the single constant set are not found elsewhere (unconfirmed until a second model family checks).

Before any of it is submitted: the prior-art pass over the negatives ([prior_art.md](prior_art.md)), the second
opinion ([second_opinion.md](second_opinion.md)), and one outside reader ([external_review_brief.md](external_review_brief.md)).

## Dated changes

- **2026-12-16 (owner).** The goal is now zero fitted constants (section "The claim being pursued"). Tiers 1-3
  require a constant-free rule; the earlier limit of "at most 7 calibrated constants" is withdrawn. Rules with fitted
  constants, ours included, become labelled references. First work under the new goal: D77, a paper-only derivation of
  p, q and c (then κ and A) from the governing equations.
- **2026-12-16 (owner, second change the same day).** After a review of this file for rules that work against the
  goal: the definition of "derived" and the constants registry; fitted, measured and chosen counts on the scoreboard
  (κ may be carried as a labelled measured input, which is a step and not the goal); tiers 0a and 0b for early
  constant-free progress; the error-size score beside the bar; the two-inflow check; the test ladder with baselines,
  with the 2-D requirement R11 and the stress-ratio entry exam applied by stage rather than at entry; the stop rule
  reworded for the current organisation ([lines.md](lines.md)); stale lines corrected.
- **2026-12-16, about 22:35 UTC (owner ruling).** After the day's search found no formula for the smooth-wall offset B (backlog facts 57 to 61): a number our own code computes by solving the governing equations on a parameter-free canonical problem, converged and untuned, counts as derived; published simulation tables stay measured (paragraph "Computed from the governing equations").
- **2026-12-16, about 23:45 UTC (owner ruling).** Numbers from a published theory, derived from its premises and not from data, may be used if we check the derivation, verify that no other way is available, and keep the theory open to question; only extremely fundamental results are exempt from question (paragraph "Taken from published theory").
- **2026-12-18, about 04:40 UTC (owner ruling).** Asked on D82 (host constants from homogeneous-shear DNS): a model coefficient set so that the model reproduces a published DNS statistic of one canonical flow is fitting on a reference flow, not measured (paragraph "Computed from the governing equations").
- **2026-12-18, about 05:20 UTC (owner ruling and change of direction).** Route (c) of D82 (our own code computes a canonical statistic and a coefficient is set to match it) is fitting too. Consequence accepted: no k-ω-type host can be constant-free (D80; D82 S1: a stationary-shear state forces β = αβ*, log-layer κ = 0), so D81 on its host stays screen-grade, and new work targets models in which those coefficients do not exist, the flow computing what they stood for.
- **2026-12-18, about 21:30 UTC (owner decisions).** The "where we are" row moves to the Result 116 reading, shown before the last of its 542 replay jobs finished (the other 541 identical). The requirement of a second judge from a different model family is removed: the judge, discriminator, prior-art and verifier agents are the review (second_opinion.md keeps the record of past second opinions).
