# Claims files: what is stated as exact, conditional, assumed, observed and predicted

**Purpose.** Requirement R11 asks that a rule be checked end to end by machine. A derivation in prose mixes
statements that follow exactly from the equations, statements that follow from closure assumptions, the assumptions
themselves, data readings and predictions. A claims file lists them separately, and `tools/check_claims.py` checks
the declared evidence of each on every push. The [index](index.md) shows the rows per derivation.

**What this layer is, and is not** (after the judge's audit, [claims_layer_audit.md](../judge/claims_layer_audit.md),
which did not uphold the first version's guarantee, nor the second version's Lean check; this is the third):

- It is a ledger with mechanical checks on the evidence. The kinds are declared by the file's author.
- The tool checks that:
  - each cited log line exists, with a non-empty script beside it, and its value is inside a finite bound;
  - each cited Lean file stays inside a plain dialect (import `Std` only; no commands, macros, syntax extensions,
    attributes, meta-programming, `axiom` or `sorry`), so that it cannot change what Lean prints about it;
  - each cited name is a theorem declared by that file, and its axioms, as Lean reports them after a random marker
    the file cannot know, are only the three standard ones (plus the compiler-trust axiom when declared);
  - each prediction's text, including the bounds of its band, was in the named file at its freeze commit; the result
    log was last changed after that commit (a later touch is enough to pass, so this does not date the run); and the
    outcome agrees with the logged number and a finite band.
- The tool cannot check that:
  - a statement in words says what its evidence shows;
  - a Lean statement is the one the derivation needs (a theorem can be trivial, or carry a false hypothesis);
  - a log line labelled an observation is a data reading and not a model output;
  - a file lists every load-bearing statement of its derivation;
  - a prediction was blind (commit order is checked; when a script was run is not).
- Those checks are the judge's. A file's `coverage` is `partial`, with what is missing, until a judge report
  under `reports/turbmom_ops/judge/` carries the line `CLAIMS COVERAGE: FULL <id>`. No pilot has reached that.
- The row counts are not a measure of how much of a derivation is proved. A main theorem is often one `paper` row.

## Format

One file per derivation or note: `reports/turbmom_ops/claims/<id>.json`.

```json
{"id": "D48", "source": "reports/turbmom_derivations.md#D48",
 "coverage": {"status": "partial", "missing": "..."},
 "claims": [ ... ]}
```

Each claim has `id`, `kind`, `statement`, and the fields its kind needs:

| Kind | Meaning | Required |
|---|---|---|
| `exact` | Follows from the governing equations with no modelling | `proof` |
| `conditional` | Follows from the assumptions named in `under` | `proof`, `under` (ids of assumptions in the file) |
| `assumption` | A closure assumption or a calibrated constant | nothing; evidence is refused |
| `observation` | A number read from committed data | `data` (paths under `data/`), `evidence` |
| `prediction` | A number frozen before the test | `frozen_at`, `frozen_file`, `frozen_contains`, `pass`, `outcome` |

`proof` is one of:

| Proof | Evidence | Standing |
|---|---|---|
| `lean` | `lean: {file, theorem}`, the fully qualified theorem name | Compiled by Lean inside the plain dialect, axioms read from Lean; the statement's relevance is not checked |
| `symbolic` | `text` evidence `"0"` or `"True"`: an exact residual or identity printed by a committed script | Checked by the script's symbolic algebra; that the line is a symbolic result is the author's declaration |
| `numeric` | numeric evidence | A witness: it supports, it does not prove |
| `paper` | none | A written proof, checked by the judge only |

**Evidence** is a list of `{log, match, bound}`:
- `log` is a tracked file, given by its path inside the repository, with its script beside it.
- `match` is a regular expression with a group named `v`, at least four literal characters, and no alternation
  or optional group outside `v`; `{NUM}` stands for a number.
- The bound is `text`, or finite `min`, `max` or `equals` (with `tol`). Every match must satisfy it.
- `count` fixes the number of matches. Without it, at least one is required.

**Lean trust.** A theorem that depends on the compiler-trust axiom (`native_decide`, directly or through a helper)
must declare `"trust": "compiler"`; the index marks it. Any other non-standard axiom fails. Compiler trust is weaker than kernel checking.

**Predictions.** `frozen_at` is the full commit at which `frozen_file` contained `frozen_contains` (at least 20
characters, including each bound of the pass band as written). `outcome` is `pass`, `fail`, `untested` or `withdrawn`. A shallow clone
fails the check.

## Rules

- From 2026-12-12, every new derivation that goes to the judge in DERIVATION mode has a claims file. The judge
  checks the kinds against the derivation's own ledger and rules on coverage.
- A statement moves from `paper` to `lean` or `symbolic` only when the evidence is committed.
- Screen-grade (sketch-lane) numbers never appear in a claims file.
- Older derivations are back-filled as they are next used. The pilots are D48, D52 and the wake_proof notes; all
  three are `partial`.

## Commands

```
python tools/check_claims.py            # check; exit 1 on any failure or a stale index
python tools/check_claims.py --write    # regenerate index.md
python tools/check_claims.py --lean     # also compile cited Lean files and read each theorem's axioms (Lean 4.19.0)
```

**Known limit of the CI job.** The Lean toolchain version is pinned; the elan installer script is not.
