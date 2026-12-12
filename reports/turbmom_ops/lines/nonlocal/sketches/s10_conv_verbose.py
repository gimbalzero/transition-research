"""Which stop-test term fails for the k-omega similarity plane jet (verbose prints it, S, xe, dN every 50 its)."""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[5]; sys.path.insert(0, str(ROOT / "src"))
from turbmom.sigma import similarity
similarity("plane_jet", closure="komega", n=1001, verbose=True)
