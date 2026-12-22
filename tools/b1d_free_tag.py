"""The end of line 1 of every free-shear log: what made it (read by tools/b1d_adapter.py).

The hash of b1d_free.py, the names and values (repr) of the constants it takes from b1d.py (not b1d.py's hash: the rest
of that file is the wall solver), and the hash of the second code where a log uses it."""
import ast
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FREE = "src/turbmom/b1d_free.py"
SECOND = "src/turbmom/b1d_second_free.py"


def from_b1d():
    """the names b1d_free.py imports from b1d.py."""
    tree = ast.parse((ROOT / FREE).read_text(encoding="utf-8"))
    return [a.name for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module == "b1d"
            for a in node.names]


def tag(second=False):
    sys.path.insert(0, str(ROOT / "src"))
    from turbmom import b1d_free  # noqa: PLC0415

    def sha(name):
        return f"{name} sha256:{hashlib.sha256((ROOT / name).read_bytes()).hexdigest()}"

    parts = [sha(FREE), "b1d.py constants " + " ".join(f"{n}={getattr(b1d_free, n)!r}" for n in from_b1d())]
    return " [solver " + "; ".join(parts + ([sha(SECOND)] if second else [])) + "]"
