"""D78 part 3b: the channel conditions at Re_tau 2000 (energy roots; modal signs at fixed kappa).
Runs turbmom_d78_channel.py with the argument 2000 (same code path). See that file and D78 section 5.
"""
import runpy
import sys
from pathlib import Path

sys.argv = [sys.argv[0], "2000"]
runpy.run_path(str(Path(__file__).resolve().parent / "turbmom_d78_channel.py"), run_name="__main__")
