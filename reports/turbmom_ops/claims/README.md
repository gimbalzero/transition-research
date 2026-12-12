# Claims files: what is proved, what is assumed, what was predicted

**Purpose.** Requirement R11 asks that a rule be checked end to end by machine. A derivation in prose mixes three
things: statements that follow exactly from the equations, closure assumptions, and predictions. A claims file lists
them separately, and `tools/check_claims.py` checks each against committed evidence on every push. The
[index](index.md) shows, per derivation, how much a machine checks and how much still rests on a written proof.

**What the checker does and does not establish.** It checks that:
- every cited Lean theorem exists, in a file with no `sorry`, `axiom` or `admit` (CI compiles the files);
- every cited log line exists and its number is inside the stated bound;
- every prediction was in the named file at its freeze commit, and its outcome agrees with the logged number.

It does not check that a statement in words says the same thing as its evidence. That remains the judge's job. A
paper proof is listed as not machine-checked until someone formalises it.

## Format

One file per derivation or note: `reports/turbmom_ops/claims/<id>.json`.

```json
{"id": "D48", "source": "reports/turbmom_derivations.md#D48", "claims": [ ... ]}
```

Each claim has `id`, `kind`, `statement`, and the fields its kind needs:

| Kind | Meaning | Required | Counts as machine-checked |
|---|---|---|---|
| `exact`, proof `lean` | A theorem in a committed Lean file | `lean: {file, theorem}` | Yes |
| `exact`, proof `symbolic` | A symbolic identity printed by a committed script | `evidence` | Yes |
| `exact`, proof `numeric` | A numerical witness for an exact statement | `evidence` | No: it supports, it does not prove |
| `exact`, proof `paper` | A written proof only | nothing | No |
| `assumption` | A closure assumption or calibrated constant | nothing; evidence is refused | No |
| `observation` | A fact read from committed data | `evidence` | Yes |
| `prediction` | A number frozen before the test | `frozen_at`, `frozen_file`, `frozen_contains`, `pass`, `outcome` | Yes, once tested |

**Evidence** is a list of `{log, match, bound}`:
- `log` is a committed log with its script beside it, so the log is reproducible.
- `match` is a regular expression with a group named `v`; `{NUM}` stands for a number.
- The bound is `min`, `max`, `equals` (with `tol`) or `text`. Every match must satisfy it.
- `count` fixes the number of matches. Without it, at least one is required.

**Lean trust.** A theorem proved with `native_decide` trusts the Lean compiler as well as the kernel. The claim must
declare `"trust": "compiler"`, and the index marks it.

**Predictions.** `frozen_at` is the full commit at which `frozen_file` contained the text `frozen_contains`; that
commit must be an ancestor of HEAD. `outcome` is `pass`, `fail`, `untested` or `withdrawn`. For `pass` and `fail`
the evidence must give a number, and the checker recomputes the outcome from the `pass` band.

## Rules

- From 2026-12-12, every new derivation that goes to the judge in DERIVATION mode has a claims file, and the judge
  checks that the file's kinds match the derivation's own ledger (exact, assumed, calibrated, predicted).
- A statement moves from `paper` to `lean` or `symbolic` only when the evidence is committed. Nothing is upgraded
  by rewording.
- Screen-grade (sketch-lane) numbers never appear in a claims file.
- Older derivations are back-filled as they are next used. The pilots are D48, D52 and the wake_proof notes.

## Commands

```
python tools/check_claims.py            # check; exit 1 on any failure or a stale index
python tools/check_claims.py --write    # regenerate index.md
python tools/check_claims.py --lean     # also compile every cited Lean file (Lean 4.19.0)
```
