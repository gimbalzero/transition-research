"""The proving ground on its example candidates (controls and published models).  No scored row, no score.
Every wall solve goes through tools/b1d_row_guard.py; its lines are printed for version 1."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import proving_ground as PG  # noqa: E402

for name in ("mixing_length", "principle_c1", "ke_eddy_viscosity", "lrr_ip", "lrr_qi", "ssg", "bad_dimension", "frame_dependent"):
    PG.main([str(ROOT / f"tools/proving_ground_examples/{name}.py"), "--no-count"] + (["--guard", "--row-profiles"] if name == "principle_c1" else []))
    print("\n" + "=" * 100)
