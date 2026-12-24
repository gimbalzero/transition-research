"""Off-row check of the row runner with the real wall solver: sink flow, doubled domain on one grid (turbmom_b1d_runner_common.py)."""
import sys
from functools import partial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_b1d_runner_common import one_grid, run  # noqa: E402

if __name__ == "__main__":
    run("sink flow, doubled domain on one grid", partial(one_grid, 3))
