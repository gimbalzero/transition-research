"""TMR flat plate, SA, on the TMR 273x193 grid (split off from turbmom_rans2d_flatplate.py; long run)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import turbmom_rans2d_flatplate as F  # noqa: E402

if __name__ == "__main__":
    sys.argv = [sys.argv[0], "273"]
    F.main()
