# Second opinion: a judge from a different model family (RULE REMOVED 2026-12-18)

**Removed by the owner on 2026-12-18 (about 21:30 UTC).** No result needs a judge from a different model family any
more. Review is the judge, discriminator, prior-art and verifier agents of this repository, each in its own isolated
context. This file is kept as the record of the second opinions already given (D84 and others below); where one of
them was stricter, its reading still stands for that item.

Adopted 2026-12-11. Every judge, verifier, screener and discriminator in this project has so far been an agent of
one model family. They can share blind spots: a derivation, its judge and its auditor may all miss the same error.

## Rule

- A result that would **move the bar, pass a held-out check, or state an impossibility result** is not recorded as
  verified until a judge run on a **different model family** has reviewed the same commit with the same agent
  instructions (`.codex/agents/turbmom-judge.toml` is byte-identical to `.claude/agents/turbmom-judge.md`).
- At each strategy review, one judged negative chosen at random from the period gets the same second review.
- The second report is stored verbatim beside the first as `judge/<item>_second.md`. Where the two disagree, the
  stricter reading stands until the disagreement is resolved in writing.

## How it is run

The coordinator session cannot start the other runtime. The owner starts a session of it on the repository with the
prompt "MODE, item and commit" exactly as given to the first judge, or schedules one. Until a second opinion exists
for an item, its verification row says `second opinion: pending`.

## Outside human review

Model agreement is not expert agreement. The benchmark, the scoring rule and the ledger of negatives go to at least
one turbulence researcher before anything is submitted: [external_review_brief.md](external_review_brief.md).

## Ready-to-paste prompt (for the owner, in the other runtime)

Open the repository in the other runtime on branch `main` and paste:

> You are the second-opinion judge for the turbmom project. Read `AGENTS.md`, then
> `.codex/agents/turbmom-judge.toml` and follow its instructions exactly. You never propose physics or fixes.
> Do not read `reports/turbmom_ops/judge/` before you have written your own report: your value is that you are
> independent of the first judge.
> Item 1: mode DERIVATION, derivation D44 in `reports/turbmom_derivations.md`, at the current head of `main`
> (give the commit you read in your report). Item 2: mode DERIVATION, derivation D43, same commit.
> For each item write your report to `reports/turbmom_ops/judge/<item>_second_opinion.md`, then read the first
> judge's report in the same directory and add a short section "Differences from the first judge". Commit on a
> branch `second-opinion/<date>` and push that branch only; do not push to `main`.

The coordinator merges the branch, records the outcome in the verification table and, where the two judges differ,
treats the stricter reading as the standing one until the difference is resolved.

## Assignment (owner decision, 2026-12-11)

The other runtime (Codex) is the standing second-opinion judge. Its first task (D44, then D43, DERIVATION mode,
reports on branch `codex/second-opinion-2026-12-11`) was posted in `#transition-research` at about 18:00 UTC.
Its queue after that: D45 when it exists, and any result that would move the bar or pass a held-out check. It acts
when the owner runs it; until its report exists an item is "judged, second opinion pending".

## Owner waivers

- **2026-12-18 (owner):** no second opinion for R115/R116. When the R116 replay passes, the bar switch goes ahead on
  the first judge's audits alone; the scoreboard and README mark it "second opinion waived by the owner".

## Record

| Item | First judge | Second opinion | Standing reading |
|---|---|---|---|
| D44 | SOUND WITH LIMITS (27e3848) | SOUND WITH LIMITS (b37f7d0) | The scoped negative T1 stands. T3 constrains alternatives only along the Result 61 solution branch, not a re-solved alternative. The logged secant is not the fixed-shape gain of E3. |
| D43 | SOUND WITH LIMITS (2195184) | SOUND WITH LIMITS (b37f7d0) | The x/H 32 excess stands. E2's log limit also needs small viscous shear and a small pressure-gradient term; E3's check covers the convective term only; the first S-a clause mixes two stress normalisations (it did not fire). |
| D46 | SOUND WITH LIMITS (eb2b436) | SOUND WITH LIMITS (02d1c8f, `judge/D46_second_opinion.md`) | The reduction of the wake/plane-jet row stands within its domain: closures whose full equations and boundary conditions reduce under A1, and, for the claim of independence from an overall coefficient, closures whose two rates scale alike with it. The E3 line of the check log prints +∂ᵧτ where the stated convention gives −∂ᵧτ (the magnitude identity is unaffected); corrected at 925c244. The O(U_s/U∞) statement is an order of terms, not an error bound on S. |
| D47 | SOUND WITH LIMITS (report 3) | SOUND WITH LIMITS (3f3ab4a, `judge/D47_second_opinion.md`) | The class statement holds for a unique positive intensity root (A2 must read strictly monotone) and S > 0. The F1 example gives κ = √2 only on a formal branch: besides the zero-flux exclusion found by the first judge, on that branch q⁺² ∝ (y⁺)^½ near the wall, incompatible with no-slip fluctuations, so F1 is no physical wall-to-overlap solution. |
| R109 | UPHELD WITH LIMITS | UPHELD WITH LIMITS (9605cd2) | Retrospective eligible ranking only. 149 rule-3 cells in 121 groups or single entries. |
| D45 | SOUND WITH LIMITS | SOUND WITH LIMITS (b0c43c6) | Strict bounds per solution. Composite Lipschitz condition governs. |
| D48 | SOUND WITH LIMITS | UNSOUND for unrestricted §10 (7d779c8) | Jet ordering stands with limits. Identical equations alone give equal sets, not equal selected rates. Replay incomplete. |
| D51 | SOUND WITH LIMITS | SOUND WITH LIMITS (7d779c8) | Conditional on the continuation hypothesis W, axis A and monotonicity M. |
| D54 | SOUND WITH LIMITS | SOUND WITH LIMITS (83db171) | Aligned exact inputs only. PARTIAL, no class exclusion. |
| D84 | SOUND WITH LIMITS (rev1-rev3, ab0bd63; rev3 file re-stored 2026-12-18, see note) | UNSOUND (27d037d, `judge/D84_second_opinion.md`, at 2ad9b01) | UNSOUND stands (stricter reading). Kept: the overlap scaling (κ² proportional to the length-scale diffusion coefficient) and discrete non-uniqueness on the solved grids. Not kept: an open interval of wall solutions, joint satisfaction of L84 (W3 gives v² ~ y², not y⁴; decay exponent 5/2, not 3/2; frame indifference unproved), and any class-wide impossibility. |
