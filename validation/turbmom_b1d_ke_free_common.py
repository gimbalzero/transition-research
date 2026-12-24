"""Load the frozen free-shear solver and its Launder-Sharma extension.

turbmom.b1d_free lives on the branch of the free-shear solver.  Until it is merged, set B1D_FREE_ROOT to a checkout of
that branch; afterwards nothing is needed."""
import hashlib
import importlib.util
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FREE_ROOT = Path(os.environ.get("B1D_FREE_ROOT", ROOT)).resolve()
sys.path.insert(0, str(FREE_ROOT / "src"))
from turbmom import b1d_free as free  # noqa: E402

spec = importlib.util.spec_from_file_location("turbmom.b1d_ke_free", ROOT / "src" / "turbmom" / "b1d_ke_free.py")
ke = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = ke
spec.loader.exec_module(ke)


def tag():
    files = [FREE_ROOT / "src/turbmom/b1d_free.py", ROOT / "src/turbmom/b1d_ke_free.py"]
    return " [solver " + "; ".join(f"src/turbmom/{f.name} sha256:{hashlib.sha256(f.read_bytes()).hexdigest()[:16]}"
                                   for f in files) + "]"
