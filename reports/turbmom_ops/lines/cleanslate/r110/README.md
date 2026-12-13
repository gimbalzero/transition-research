# r110: code-to-code floor for torque jumps on the standard hill (R110, line cleanslate)

Screen-grade. Reservation: `../R110_reservation.md`. Not run before the GATE. Order: Q1 then Q2, each once, from the
repository root, with the pinned packages:

    python3 -I -c "import sys,runpy; sys.path.insert(0,'.'); runpy.run_path('reports/turbmom_ops/lines/cleanslate/r110/q1_truncation.py', run_name='__main__')" > reports/turbmom_ops/lines/cleanslate/r110/q1_truncation.log
    python3 -I -c "import sys,runpy; sys.path.insert(0,'.'); runpy.run_path('reports/turbmom_ops/lines/cleanslate/r110/q2_code_to_code.py', run_name='__main__')" > reports/turbmom_ops/lines/cleanslate/r110/q2_code_to_code.log

Reuses `../r108/common.py` and `../r108/r1_manufactured.py` unchanged (frozen at 6805b23). If Q1 gives NaN in a region
(fewer than 5 cells), F there is E_cc alone and the log says so.
