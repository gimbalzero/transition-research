# Validation scripts that can turn a CI pool red (read 2026-12-23)

633 scripts in `validation/` with a committed log. Left out, being worked on: `turbmom_b1d_ke_second_floors`,
`turbmom_b1d_rsm_free_second`, `turbmom_b1d_rc_*`. The reading was static; only the suspects of (a) were run.

## (a) Exits or crashes when called without arguments

Suspects (every script that reads `sys.argv` or takes a required argument) read, and eight run with a 20 s limit.

| Script | Result |
|---|---|
| `turbmom_r113_f3_dev` | crashes (`IndexError`). An append-only development record, listed in `records.txt`, so never replayed: left as it is |

No other suspect fails at once. `turbmom_b1d_ssglrr_node_residual`, `_positivity` and `_solver_free_spec` were still
running at 20 s, as long runs; their later steps were not run. A script that fails without arguments for a reason that
reading `argv` does not show would not be found by this.

## (b) Wall times or dates in the log

`tools/verify_logs.py` drops every line matching "run time", "elapsed", "wall time", "(N s)", "seconds" or "_sec" from
both sides, so most timed lines cannot fail a replay.

Times the comparison does **not** drop:

| Script | Where | Action |
|---|---|---|
| `schuabb_nfactor`, `schuabb_pse` | `[91s]` at the end of data lines | fixed: to stderr; removed from the log, the rest of each line unchanged. Not replayed (hypersonic project, not in CI's pools) |
| `hlns_curv_check` | a time column inside a table | left: removing it changes the table. Not in CI's pools |
| `turbmom_r116_rescore` (launcher log) | per-job times | left: the launcher's own log; the script is in `long_jobs.txt` |
| `turbmom_r113_f3_dev` | dates and times | left: the development record above |

Also not a printed time but of the same kind: `turbmom_b1d_ke_status` calls a case "not finished" after 600 s of wall
time, so on a slower or faster machine a status line could differ.

Timed lines the comparison drops, left unchanged (a change would only make CI replay the script): `turbmom_apg_damping_r73`,
`apg_lagdamp_r81`, `apg_outer_r82`, `apg_outer_r84`, `convex_curvature`, `d78_channel`, `d81_k2c_pre`, `dedalus_wall1d`,
`flow3d_rans_check`, `flow3d_rans_fast_check`, `flow3d_shear_drive_check`, `outer_screen_r84`, `r103_couette_additivity`,
`r74_kwidth`, `r77_predict`,
`r88_bl_march`, `rotcurv_rule`, `selfsimilar_r86`, `su2_kw06_tmr`, `su2_source_check`, `su2_tmr_flatplate`. The list is from a pattern search of the logs, not a reading of each.

## (c) A child ending with `os._exit` without flushing

| Script | Before | Action |
|---|---|---|
| `turbmom_b1d_ssglrr_saved` | prints with `flush=True` before `os._exit` | none needed |
| `turbmom_b1d_ke_free_resume` | a deliberate kill; the parent ignores the killed child's output | flush added |
| `turbmom_sep_resume_check` | the same, two places | flush added |
