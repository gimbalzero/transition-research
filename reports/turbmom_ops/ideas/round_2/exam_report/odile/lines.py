"""W1, W2, W6 for one card, two codes: the examiner's law and search (mine, n and 2n) and the card script through starter.at_bulk.
usage: lines.py card [constant|handed] [upper=H]"""
import json
import os
import sys
from pathlib import Path

import numpy as np

from common import LIMIT, LINE, flows, laws, my_at_bulk, script_law, starter, states

card = int(sys.argv[1])
const = None if len(sys.argv) < 3 or sys.argv[2] == "handed" else float(sys.argv[2])
F = flows()
for name, limit in LIMIT.items():
    kind, Re, Ub, Reb = F[name]
    row = [f"LINE card {card} const {const or 'handed'} {LINE[name]} {name}"]
    for who in ("mine", "mine2n", "script"):
        try:
            if who == "script":
                r = starter.at_bulk(kind, Reb, Re, limit, script_law(card, kind, const))
                if "friction_error" in r:
                    r = dict(state="inside", err=r["friction_error"])
                elif "too low" in r["state"]:
                    r = dict(state="above")
                elif "too high" in r["state"]:
                    r = dict(state="below")
                else:
                    r = dict(state=r["state"])
            else:
                r = my_at_bulk(kind, Reb, Re, limit, laws.law(card, kind, const), 8000 if who == "mine2n" else 4000)
        except Exception as e:
            row.append(f"{who}: NOT RUN {type(e).__name__}")
            continue
        if r["state"] == "inside":
            extra = f" (2nd quad {100 * r['err2']:+.4f})" if "err2" in r else ""
            row.append(f"{who}: {100 * r['err']:+.4f}% {states(r['err'], limit)}{extra}")
        elif r["state"] in ("above", "below"):
            sign = "-" if r["state"] == "above" else "+"
            row.append(f"{who}: dead beyond {sign}{100 * limit + 0.3:.1f}%")
        else:
            row.append(f"{who}: {r['state']}")
    print(" | ".join(row), flush=True)
