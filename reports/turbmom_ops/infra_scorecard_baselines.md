# Infra task (assigned 2026-12-11): one scorecard with baselines for the current candidates

Branch `research/turbmom-infra-scorecard`. Assigned by the parent. Not a numbered result.

## Why
Both judge audits (judge/R95_audit.md, judge/R97_audit.md) found results with no standard-model baseline on their
rows and no complete table for the current candidates. The rule in orchestration.md#judge now requires every
decisive criterion to include rows the standard models fail; that needs one table that shows them.

## Task
1. Extend `src/turbmom/scorecard.py` (defaults and existing rows bit-identical; existing published numbers must
   reproduce) so that it can score the K-series: Result 74 constants, K1 (Result 96) and K2 (Result 97, both
   Φ readings, with the outer cap left as an explicit parameter since none is adopted), using the options already
   on main (`klwidth` const/share/eps_cap/wfac, `klbl` wall="klwidth", `sigma.similarity` kl options).
2. Add rows that are missing and needed: high-Re boundary layer at Re_θ 15000/27000/50000 against the Result 95
   target (`data/bl_zpg_oilfilm_nagib2007`), plane Couette at all scorecard Re_τ, the co-flow mixing layers, the
   wall jet, the plane wake marched and similarity.
3. Run the baselines already in the scorecard (k-ω 2006, Spalart–Allmaras if present, the principle) on every row,
   including the new ones, so each row shows which standard model fails it.
4. One command, one committed log: `validation/turbmom_scorecard_k.py` + `.log` (replayable by
   `tools/verify_logs.py`; two grids within 2% where the solver allows; `--jobs` sized to 4 CPUs).
5. A short markdown summary `reports/turbmom_results/scorecard_k.md`: per row, target and spread, each model's value,
   pass/fail, and a column "discriminating" = rows that k-ω 2006 fails.
No new physics, no constant changes. Report to the parent session when done or blocked.
