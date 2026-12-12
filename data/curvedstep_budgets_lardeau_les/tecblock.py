"""Minimal reader for single-zone ordered BLOCK Tecplot ASCII files (TMR LES budget and mean files).
read(path) -> (names, I, J, array of shape (nvar, J, I))."""
import re
import numpy as np

def read(path):
    names, I, J, data, started = [], None, None, [], False
    with open(path) as f:
        for line in f:
            s = line.strip()
            if not started:
                m = re.findall(r'"([^"]*)"', s)
                if s.lower().startswith("variables") or (s.startswith('"') and m):
                    names += m; continue
                mi = re.search(r"\bI=(\d+),\s*J=(\d+)", s)
                if mi: I, J = int(mi.group(1)), int(mi.group(2)); continue
                if I is not None and s and not s.startswith(("DT", "DATAPACKING", "STRANDID", "ZONE", "#", "SINGLE")) and re.match(r"^[-+0-9.]", s):
                    started = True
                else:
                    continue
            data.extend(float(v) for v in s.split())
    a = np.array(data)
    assert a.size == len(names) * I * J, (a.size, len(names), I, J)
    return names, I, J, a.reshape(len(names), J, I)
