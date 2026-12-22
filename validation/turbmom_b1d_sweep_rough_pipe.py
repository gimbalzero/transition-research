"""B1D off-row sweep, rough_pipe (turbmom_b1d_sweep_common.py)."""
from turbmom_b1d_sweep_common import main

# case 2 (r/k 15, Re_D 1013911) is a benchmark row and is left out
main("rough_pipe", ["rough_pipe"], indices=[i for i in range(12) if i != 2])
