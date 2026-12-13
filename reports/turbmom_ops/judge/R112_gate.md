# Judge reports: R112 (gate)

## Report 1 (GATE, commit f4dcc0d, 2026-12-13)

JUDGE REPORT  mode=GATE  item=R112  commit=f4dcc0d
VERDICT: FROZEN WITH LIMITS
No label rule, threshold or grid is left to be chosen after outcomes, and the procedure matches R106's frozen text and code. But four places in the file are wrong or incomplete: the overall claim is already refuted by committed data, one control statement is false, two of the three NOT VERIFIED items do not hold as written, and the seen/blind split forks. These are text fixes. None of them blocks a run.

FINDINGS (most serious first)
1. The claim is refuted in advance, and the file does not say so (R112.md:38, 67-68). `validation/turbmom_scorecard_mlconv.log:7-9` names Result 52 itself: mixing layers 0.0631/0.0711/0.0721 become 0.0541/0.0613/0.0622 at n 2401 ("pass -> fail"). Line 34 gives "Result 52 mixing rows -3, 43/73 -> 40/73". So GRID-y on all three layers is certain. R52.md:147 also gives the round jet's 1.7% cycle, so CYCLE is near-certain. R106.md:64-66 stated its own claim was already refuted; R112's "Predictions: None stated as known" hides this.
2. The claim differs from R106's (R112.md:38). R106 requires every cell CONVERGED and no CLASSIFICATION CHANGES (R106.md:69-70, 181). R112 drops the second part. Fork: reading A (R112 text) lets the claim hold despite classification changes; reading B (R106 inherited) does not.
3. A false statement (R112.md:33-34). The text says "The MACHINE OR DRIFT check below decides" whether PRIMARY's extra keys reach r52. It cannot: the base-commit re-run uses the same PRIMARY configuration (`turbmom_r106_machine.py` CHILD, `cfg = dict(SC.FULL, **SC.KL_CFG, zpghi=True, mix_rm=True)`). A configuration effect would therefore show up as a MACHINE OR DRIFT note. By reading the code I found the question settled anyway:
   - `mix_rm` acts only on the sigma-path branch (scorecard.py:469, after the r52 return at 456-460).
   - `zpghi` adds an out-of-scope job.
   - The KL_CFG keys reach only `_job_ext`.
   - R106 R0 (PRIMARY) equals the unified JSON (FULL) bit for bit on all 69 Principle cells and on the 32 shared cells (I ran a JSON comparison).
4. NOT VERIFIED item, line 35: the loader does NOT read the unified layout. `turbmom_r106_R0.py committed()` reads `[...]["models"][col]["values"]`, while the unified JSON is `{col: {"values": ...}}` with no "models" key. `verdict.py committed_cells()` needs `COL_LOG["Result 52"]` set to the unified log; its header (unified.log:34) does contain "Result 52". An adapter is required.
5. NOT VERIFIED item, line 54: R109's reading S cannot be imported. `turbmom_r109_rescore.py` holds S only inside `main()`. `main()` hard-codes `VERDICT` to the R106 JSON, checks `FROZEN_S` (it would STOP for every R106 column), and writes R109's own log and JSON. Fork: re-implement S verbatim, or monkeypatch the module globals; the monkeypatch route risks overwriting R109's artefacts.
6. The harness cannot import R106's modules unchanged:
   - `run_common.write` writes `turbmom_r106_{name}.log/.json`.
   - `common.load` and `run_config` read R106's R0 (`has_solver` would then drop every Result 52 job).
   - `plan()` hard-codes the KKH alias for "Result 61".
   - `machine.py` hard-codes its column list.
   - Stop rule 2 (R112.md:63) catches R106 log changes only on replay; it does not catch overwrites.
7. The base commit forks. `C.BASE_COMMIT = c44ceff` is R106's base and predates the instrumentation, whereas R112 says "base-commit re-run" against its own base. Reading A re-runs at c44ceff, which tests the instrumentation. Reading B re-runs at R112's base, which is identical code, so stop rule 1 can never fire. `git diff c44ceff f4dcc0d -- src/` changes scorecard.py, unify.py and sigma.py.
8. The seen disclosure is incomplete or ambiguous:
   - I confirmed the 32 equal cells exactly: 23 parallel, 3 KKH fixed, plane jet, plane wake, 3 mixing layers, wake/jet ratio. That list is complete.
   - R106's own rule also makes the mlconv.json cells seen, and that file has `r52` entries. R112.md:80 lists only the * cells.
   - Not cited: mlconv's ready-made Result 52 rescoring (43/73 -> 40/73) and `turbmom_unify_entrain_mlgrid.log:3`.
   - Lines 76-79 call the refined values of the parallel and similarity rows NOT VERIFIED, while ruling 3 calls them "effectively seen". Fork: are those 25 cells in the seen list or blind? The file should list seen and blind cells by key (by my count, 34 and 34).
9. Some R106 controls are dropped without a statement:
   - the per-solver R0 check of the wall rows [gate 14];
   - the plane jet and plane wake against the g2 values of `r61_free_converged` (Result 52's R0 equals Result 61's there);
   - the round-jet cycle band.
   Each control should be stated as kept, adapted or dropped.
10. Ingredient count: no law, no new constant, no new switch. New items are the column adapter and the file prefix only.

CONDITIONS (text fixes before launch)
1. State that the claim is already refuted (mlconv.log:7-9, R52.md:147), and that the result is the per-cell classification.
2. Restore R106's claim wording, including no CLASSIFICATION CHANGES.
3. Replace line 33-34 with the code-reading and R0-equality argument; drop "MACHINE OR DRIFT decides it".
4. Name the base commit of the MACHINE re-run (c44ceff or R112's base).
5. Specify the committed-value adapter (unified JSON top-level column; COL_LOG set to the unified log).
6. Say that reading S is re-implemented verbatim from R109.md, not called through `main()`, and that a check against R109's committed counts is kept.
7. Require that every output is `turbmom_r112_*` and that all R106 read/write paths are redirected; add a stop if `git status` shows any change under `turbmom_r106_*` or `turbmom_r109_*`.
8. List seen and blind cells by key, citing mlconv.json/log, R52.md and the 32 equal cells.
9. List the R106 controls kept, adapted or dropped.

WHAT THE RESULT MAY CLAIM: per cell, R106's labels for Result 52, with seen and blind cells reported apart; S, N and V counts for display.
WHAT IT MAY NOT CLAIM: any finding from the mixing-layer or round-jet labels; blindness for the 32 equal cells or the * cells; a bar change or a ranking against audited columns; a node test of the argmax reads; anything about the wall jet, the separated rows or the held-out checks; any physics.

NOT CHECKED: whether the current code reproduces the unified JSON for Result 52's ZPG, APG and round-jet cells (that needs a solver run); verify_logs on the R106 and R109 logs (there is no R112 output yet); `reports/turbmom_ops/discriminator/R106_design.md` in detail.

Files: /home/user/transition-research/reports/turbmom_results/R112.md, /home/user/transition-research/validation/turbmom_r106_common.py, /home/user/transition-research/validation/turbmom_r106_run_common.py, /home/user/transition-research/validation/turbmom_r106_R0.py, /home/user/transition-research/validation/turbmom_r106_machine.py, /home/user/transition-research/validation/turbmom_r109_rescore.py, /home/user/transition-research/validation/turbmom_scorecard_mlconv.log
