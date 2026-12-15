# The goal, what counts as done, and what counts as impossible

Adopted 2026-12-11. Until this date the goal ("one simple rule for every flow") had no threshold, no limit on
constants and no point at which a class of rule would be given up. This file fixes them. It changes only with the
owner's agreement and a dated note here.

## The claim being pursued

One statement of how turbulent eddies carry mean momentum, with **one set of constants and one code path**, that
predicts the benchmark quantities of every flow family in [coverage.md](coverage.md) from geometry, fluid properties
and the driving force, with no per-flow switch and no validity window.

"Simple" is measured, not felt: the number of calibrated constants, the number of transported fields, and whether
each term follows from the governing equations or is a closure assumption (the derivation template separates them).

## Tiers of success

| Tier | Condition | What may be said |
|---|---|---|
| 0, where we are | best single rule about 30% on benchmark v4 (audited reading, Result 109; 45% before the numerics audit), held-out 1/8 (not re-read), reference models 21-26% as first scored; 36.9% (k-ω) and 32.7% (S-A) after the yardstick check of Result 113 (provisional), with our rules at 30.5-32.6% under the same audit | "a benchmark and a ledger of judged negatives; no unifying rule yet" |
| 1, better than the standard models everywhere | one rule ahead of both reference models in **every** family, and on the sealed held-out set | "one rule that beats the standard one- and two-equation models across the tested families" |
| 2, a working unification | at least 80% of rows in every family, at least 6 of 9 on a sealed held-out set, at most 7 calibrated constants, no per-flow switch, second-opinion judge agrees | "one rule for the tested families", with the families named |
| 3, the stated goal | tier 2 at 95%, held on a second sealed set drawn from flow classes added after the rule was frozen, and checked by an outside researcher | "one rule for every flow tested", with the coverage table attached |

No tier permits the words "all flows" or "turbulence is solved". The coverage table says which classes are tested.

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
- The **goal as worded**: at a strategy review, if two full rotations of the four slots have produced no tier-1 rule
  and at least one impossibility result, the coordinator recommends to the owner a narrower goal (named families) or
  a different kind of object (for example a rule with one transported field). The owner decides.

## What is publishable now (independent of finding the rule)

1. **The benchmark.** 76 rows in four families with measured ranges, the scoring rule, the two-resolution check and
   a commit-reveal held-out set; standard models at 21-26% as first scored and 33-37% after the yardstick check (Result 113, provisional), the best single rule at about 30% (audited reading, Result 109; 30.5-32.6% under Result 113). No rule is ahead of the standard models.
2. **The ledger of judged negatives.** Which assumptions break where, each with its data-only test and judge report.
3. **The wall-flow rule** with its held-out geometries, stated with its limits.

Before any of it is submitted: the prior-art pass over the negatives ([prior_art.md](prior_art.md)), the second
opinion ([second_opinion.md](second_opinion.md)), and one outside reader ([external_review_brief.md](external_review_brief.md)).
