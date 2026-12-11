"""TMR backward-facing step, SA, on TMR grid level 2 (2 levels below the finest; about 1 h on one core).

Same set-up as turbmom_rans2d_backstep.py; split off so the two coarser levels verify quickly.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import turbmom_rans2d_backstep as B  # noqa: E402

if __name__ == "__main__":
    sys.argv = [sys.argv[0], "2"]
    B.main()
