# Free-shear replays in progress (partial, delete when the replays are done)

Replays at 6b64fb3e with `tools/verify_logs.py`. Done and identical: exact, serr, mms, mms_limiters, mms2, mms3, mmsfine,
offrow, second_high_r, residual, residual_detail, rowlimit, residual_kw (at b4681024). Running: spec, compare, roundwake.

- `roundwake_cases.jsonl`: finished cases of the split sweep (one `case_I.json` per line; statuses only). A restart writes
  them back to a directory and runs the missing cases with `--case`, then `--join`.
- `finished_cases.txt`: names only. The spec and compare caches are not pushed: they hold values of scored rows, and a
  `verify_logs` replay solves everything again anyway.
- `lanes.sh.txt`, `rwlane.sh.txt`: the commands running now.
- `positivity.py.txt`: off-row positivity test, running; goes to `validation/` with its log.
