# Judge report (verbatim): closing re-audit of the test ladder and the constants registry, at 9a26fe8

Stored as returned by the judge on 2026-12-16. Earlier reports: [ladder_rebuilt_audit.md](ladder_rebuilt_audit.md),
[registry_reaudit.md](registry_reaudit.md).

JUDGE REPORT  mode=AUDIT (closing re-audit of two instruments)  item=A test ladder; B constants registry  commit=9a26fe8412eca263d31a4dc63ce28ab48ad40e8d

VERDICT A (ladder): UPHELD WITH LIMITS. Tiers 0a and 0b may now be defined on this ladder, subject to the wording limits below.
VERDICT B (registry): UPHELD WITH LIMITS.
Reason: every required fix is in place. The frozen rule text is byte-identical to 8936995, and the log reproduces. What remains is wording in three documents that claims more than the ladder or the tool supports.

WHAT I RAN
- verify_logs --jobs 2 validation/turbmom_ladder.py at 9a26fe8: OK, 5 min 17 s, pinned numpy 2.5.3 / scipy 1.18.1.
- The docstring and VERDICT_RULE block (everything above `CONV =`) has the same md5 at 8936995 and 9a26fe8, so the rule text is unchanged.
- In a scratch clone at 9a26fe8 (now deleted; main tree clean): constants --check, pytest tests/test_constants_registry.py (27 passed), and the counter-examples below.

ITEM A
A1. Fix 1 is done. lines.md:112-133, goal.md:52-53 and 60-66, and README.md:158-159 now describe one baseline.
    Stale "two throwaway baselines" text remains outside the files I named: AGENTS.md:131, orchestration.md:246, parent SKILL.md:17 and strategy_review.md:23.
    goal.md:43-45 (and requirements R9) still say a row whose score depends on the inflow by more than 2% "has not predicted that row". The ladder takes the inflow as a reading only (ladder.py:46-48), so nothing on the ladder enforces this.
A2. Fix 2 is done, using the "score as no value" option. The log reproduces umin_rel 1e-2 → 0.7246 and 1e-3 → 1.6944, and states the counterfactual threshold (≥5).
    - ARTEFACT (ladder.py:78-82) is a per-rule, per-row override set by hand after the log. It is disclosed in the script comment but not in the log legend.
    - It changes no current verdict: the Principle had no value on that row anyway.
    - It covers the baseline only. No mechanism flags a candidate row whose value is set by the floor.
A3. Fix 3 is stated, but the reading undercuts its own label. "At the bar's grid" the Principle gives 8/34, while the bar's count for the Principle is 12/34 (log:185-195). The reading therefore does not reproduce the bar, and the textbook's 18 is not shown to be like-for-like with S-A's 19. "No fitted reference reaches 23" is correct.
A4. Overclaims:
    - goal.md:66 ("on boundary layers the baseline passes more rows than any fitted reference") and lines.md:131 ("no fitted reference beats the baseline") are true only across different grids. By the ladder's own reading, the baseline gives 18 at the bar's grid, below S-A's 19.
    - lines.md:123 ("that the rule ... does not take [the slope] as input is shown by its registry"): the registry records a label. It does not verify a derivation (see B4).
A5. Fix 4: the verification.md row is present and labelled as a log replay in the coordinator's checkout. It cites b66afd2, but the log has changed since then. My replay at 9a26fe8 is OK.
    lines.md:110 still says tiers wait "once ... fixes 2 and 4" are done; it omits fix 1 and is now out of date.
A6. Fix 5 is done (baselines.py:20-21 and log:28-29). The change from strict to ≤ is explained (log:30-33).

ITEM B: counter-examples re-run
- `nut = 0.5 * nut` under `if lr is not None:` in sigma.march: caught ("literal not registered", plus a stale trace).
- Function-local `from .walljet import ym_interp` plus a call in sigma.length: caught. The same with an absolute import: caught as unresolvable.
- `SG.post` with 0.7 called from scorecard._job: caught (harness). A bare 0.7 inserted in _job is caught too.
- Stale trace: any edit to a traced file fails the check, with the file and its hashes named.
- kappa as derived with the root commit and D42: rejected (condition older than the D42 heading). Without a `derivation` field: rejected.
B1. Fixes 1, 2, 3, 4 and 7 hold as stated. harness.json registers umin_rel 1e-2 and remesh=True. The note on the separated family and the post-processing is present.
B2. The static check still has a hole. `importlib.import_module("turbmom.walljet").ym_interp(...)` inside sigma.length is not flagged statically; only the hash check stops it, and only until the trace is re-run. This contradicts constants.py:37-38 and constants.md ("a call it cannot resolve fails").
B3. Fix 6 is partial. I relabelled the textbook lam_w 0.09 (fitted, cited from memory) as derived with derivation=D77, condition 470599a, value 8936995, judge/D77_derivation.md, and prediction result README.md. _check_derived returned no errors.
    Nothing ties the derivation to the constant, and nothing ties the prediction file to a prediction. This limit is not stated in constants.md (ii) or goal.md:29.
B4. goal.md:23 still says "a registry of every number". constants.md ends with "not every number the rule uses".

TIERS 0a/0b: they may be defined now, with these limits:
- Beating the baseline is not a bar pass, not a win over S-A or k-ω, and does not show log-law production or independence from the inflow.
- A step-3 beat by one row (4 vs 3) is not distinguishable from the r = 0 artefact.
- Step-4 counts are tied to the ladder's grids.

REQUIRED FIXES
Must fix before use:
1. Correct goal.md:66 and lines.md:131 (cross-grid comparison) and lines.md:123 (registry as proof).
2. State the B3 limit in constants.md (ii) and goal.md:29.
Limits to state:
3. Note the 8-vs-12 mismatch (A3).
4. Disclose in the log legend that ARTEFACT was added after the first log and covers the baseline only.
5. Refresh the verification row to 9a26fe8 and update lines.md:110.
6. Correct the "call result" wording (B2).
7. Correct the stale two-baseline text in AGENTS.md, orchestration.md, the skill, and goal.md:43-45 against the ladder.

NOT CHECKED: a fresh-container replay; constants_trace re-run (about 10 min; the hash check covers staleness); the Escudier 0.09 source.
