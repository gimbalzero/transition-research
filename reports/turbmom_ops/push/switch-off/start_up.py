"""The plan's start-up run alone (nothing switched, no reading): python start_up.py GRID OUTDIR.  Same call as in run_switch.py, which then finds it done."""
import sys
from pathlib import Path
import run_switch as r
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); r.lib("float"); sys.exit(r.one(sys.argv[1], out, "spin", {}, (), {}, 0, 40, None) != "done")
