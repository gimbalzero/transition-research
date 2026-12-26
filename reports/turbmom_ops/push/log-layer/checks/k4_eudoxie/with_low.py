"""Runs a check script with Exchange's option `low` on, the script itself unchanged.  usage: with_low.py script args..."""
import functools
import os
import runpy
import sys

script = os.path.abspath(sys.argv[1])
sys.path[:0] = [os.path.dirname(script), __file__.rsplit("/reports/", 1)[0] + "/src"]
import turbmom.loglayer as L  # noqa: E402

L.Exchange = functools.partial(L.Exchange, low=True)
sys.argv = sys.argv[1:]
runpy.run_path(script, run_name="__main__")
