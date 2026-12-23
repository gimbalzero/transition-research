"""The proving ground on its controls and published models: development run (exact checks) and evaluation of each.
No scored row, no score.  The register written here is a temporary one, so that a replay adds nothing to the committed
register; the same controls stand in that one once, entered when they were first run."""
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
import proving_ground as PG  # noqa: E402

register = str(Path(tempfile.mkdtemp()) / "register.csv")
for name in ("mixing_length", "principle_c1", "ke_eddy_viscosity", "lrr_ip", "lrr_qi", "ssg", "bad_dimension", "frame_dependent"):
    path = str(ROOT / f"tools/proving_ground_examples/{name}.py")
    PG.main([path, "--register", register, "--short"])
    print()
    PG.main(["evaluate", path, "--register", register] + (["--row-profiles", "--guard"] if name == "principle_c1" else []))
    print("\n" + "=" * 100)
