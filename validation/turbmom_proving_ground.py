"""The proving ground on its example candidates (controls and published models).  No scored row, no score.
Every wall solve goes through tools/b1d_row_guard.py; its lines are printed for version 1."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import proving_ground as PG  # noqa: E402

print("""Superpipe and pipes near a row are off by default (coordinator, 2026-12-23).  Within 3% of a pipe row: none of the four
El Khoury pipes and none of the 12 Superpipe surveys, so the 3% rule removes no comparison held today.
Read before the switch existed, by the run logged at commit feaa0c3 and counted: its M was mixing length 20, version 1 24
(4 of them row profiles), k-epsilon 3, LRR-IP 3, LRR-QI 3, SSG 3, wrong dimension 20, frame dependent 23.  12 of each wall
candidate's readings were the Superpipe surveys.
""")
for name in ("mixing_length", "principle_c1", "ke_eddy_viscosity", "lrr_ip", "lrr_qi", "ssg", "bad_dimension", "frame_dependent"):
    PG.main([str(ROOT / f"tools/proving_ground_examples/{name}.py"), "--no-count"] + (["--guard", "--row-profiles"] if name == "principle_c1" else []))
    print("\n" + "=" * 100)
