"""Off-row check of the row runner with the real wall solver: tighter tolerance, channel flows (turbmom_b1d_runner_common.py)."""
import sys
from functools import partial
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_b1d_runner_common import every_grid, one_grid, run  # noqa: E402

if __name__ == "__main__":
    run("tighter tolerance, channel flows", partial(one_grid, 0), partial(every_grid, 0))
