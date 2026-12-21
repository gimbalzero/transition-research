"""B1D bands (SPEC section 5): rebuild bands.json and bands.md from rows.json and print every band and its parts.

The work is in tools/b1d_bands.py, which also sets the bands of rows.json.  No turbulence model is run.

    python validation/turbmom_b1d_bands.py          # output = validation/turbmom_b1d_bands.log
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_bands  # noqa: E402

b1d_bands.main()
