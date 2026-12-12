# R108 scripts (line `cleanslate`)

Committed before the GATE. **None has been run on DNS data or on R1's manufactured fields.** Only a crash test of the
code paths was run, on a fake uniform layout with arbitrary smooth fields; no statistic from it was used.

Run order after the GATE, once each, with the pinned packages, from this directory with the directory on the path
(`python -I -c "import sys,runpy; sys.path.insert(0,'.'); runpy.run_path('<script>', run_name='__main__')"`):

1. `r1_manufactured.py` writes `r1_manufactured.json`. If it prints STOP, nothing else runs.
2. `r2_consistency.py` writes `r2_consistency.json`.
3. `r3_code_to_code.py` writes `r3_code_to_code.json`.
4. `controls.py`
5. `summary.py` gives the floor F, the gradeability classes and the nulls.

Supporting modules: `common.py` (identity, cells, region rules, bootstrap) and `coleman_columns.py` (Coleman loader).
The tool is `../torque_score/` at 0dd679c.
