"""The end of line 1 of every free-shear log: which solver files made it (read by tools/b1d_adapter.py)."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ("src/turbmom/b1d_free.py", "src/turbmom/b1d.py")          # b1d_free takes its constants from b1d.py
SECOND = "src/turbmom/b1d_second_free.py"


def tag(second=False):
    names = FILES + ((SECOND,) if second else ())
    return " [solver " + "; ".join(f"{n} sha256:{hashlib.sha256((ROOT / n).read_bytes()).hexdigest()}"
                                   for n in names) + "]"
