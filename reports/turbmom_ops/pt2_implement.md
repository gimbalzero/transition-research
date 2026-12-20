# principle-pt2 implementation (helper session `claude/pt2-implement`)

Engineering only, no new physics, no fitting, frozen set `principle-c1`. Rule: D87 (`reports/turbmom_derivations.md`,
§12-§15 over §4); judge `judge/D87_derivation_rev2.md`, referee `referee/D87.md`. Held-out P87c rows (step, cylinder,
NACA 4412, hill, hump) are NOT run here. Does not touch `reports/turbmom_ops/v8/` or the v8 tools.

## Plan and state (updated at each milestone)
| # | item | state |
|---|---|---|
| 1 | shared evaluator `src/turbmom/pt2.py` (+ `pt2_fields.py`, `tests/test_pt2_field_operator.py`) | done: 10 tests reproduce the D87 `.log` (W1, W2, R2f, W3, W4, W4b) as text |
| 2 | rans2d closure option | open |
| 3 | SU2 patch `tools/su2_patches/0003-principle-pt2.patch`, build `/opt/su2pt2` | patch written and applies on 0001+0002; build running |
| 4 | cross-check channel Re_tau 550 and ZPG plate (scripts + logs) | open |

## Scope notes (stated, not chosen)
- 3-D: D87 §10/§14.2 define 3-D only as a definition and ran nothing. Implemented: the 3x3 conditioning g (E87.2) and
  the reduction of a z-extruded state to its 2-D section; a general 3-D chord/foot evaluation is not implemented.
- Sampling: `Field(sampler="uniform")` is the check script's fixed step (used to reproduce its log);
  `sampler="mesh"` is D87 §12.6 (grid-line crossings plus the midpoint of each piece, Q1) and is the one used on
  SU2 meshes (the fixed step would need ~10^6 samples per chord at y1+ = 0.5).
