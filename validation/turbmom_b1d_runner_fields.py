"""Off-row check of the row runner with the real wall solver: held-row fields (turbmom_b1d_runner_common.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_b1d_runner_common import fault_outside_solve, held_fields, shift_recomputed, run  # noqa: E402

if __name__ == "__main__":
    run("held-row fields", held_fields, shift_recomputed, fault_outside_solve)
