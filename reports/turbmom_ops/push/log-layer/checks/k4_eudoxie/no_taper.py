"""Diagnostic only, not the program: runs a check with option `low` and with the taper `Pairs.top` set to 1.  usage: no_taper.py script args..."""
import functools
import os
import runpy
import sys

import numpy as np

script = os.path.abspath(sys.argv[1])
sys.path[:0] = [os.path.dirname(script), __file__.rsplit("/reports/", 1)[0] + "/src"]
import turbmom.loglayer as L  # noqa: E402

init = L.Pairs.__init__


def plain(self, *a, **k):
    init(self, *a, **k)
    self.top = np.ones_like(self.top)


L.Pairs.__init__ = plain
L.Exchange = functools.partial(L.Exchange, low=True)
sys.argv = sys.argv[1:]
runpy.run_path(script, run_name="__main__")
