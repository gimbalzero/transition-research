# Second opinion: a judge from a different model family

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
