# WIP notes for the registry fixes (judge required fixes 1-4)

Work in progress, check not yet green. `scope.py` holds the scan list and the registered exclusions (to be moved into
`principle.json`); `dump.py` prints every literal site with them (`.venv/bin/python reports/turbmom_ops/constants/wip/dump.py`
after fixing its scratch path); `sites.txt` is the current dump (124 sites). `../principle_path.json` is the committed
path trace (tools/constants_trace.py, 50 functions). Still to do: classify each site in principle.json, structural
choices (finding 4), not_scanned list for the harness, tests, constants.md, goal.md wording.
