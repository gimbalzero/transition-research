"""Rough-wall option: first code (src/turbmom/b1d_rough.py) against the second, independent one, output by output.
Reads the second code's committed log and solves with the first.  Limit 0.02% (b1d/rough_equations.md section 4)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_rough_first import CASES, R  # noqa: E402

NAMES = {"U_b+": "Ub_plus", "U_c+": "Uc_plus", "U_band+": "Uband_plus", "lambda": "lambda", "tau1/|tau2|": "tau_ratio",
         "U_b/sqrt(Gh)": "Ub", "C_f": "Cf", "C_f,i": "Cf_inner", "C_f,o": "Cf_outer"}
text = (Path(__file__).parent / "turbmom_rough_second.log").read_text()
sets = {"sand": {}, "fully rough": {}}
for line in text.splitlines():
    if m := re.match(r"case\s+(\d+)\s", line):
        i = int(m[1])
        which = "fully rough" if i in sets["sand"] else "sand"
        sets[which][i] = {}
    elif (m := re.match(r"\s+(\S+)\s+coarse \S+\s+fine (\S+)", line)) and m[1] in NAMES:
        sets[which][i][NAMES[m[1]]] = float(m[2])
for which, law in (("sand", R.sand), ("fully rough", R.fully_rough)):
    worst, count = 0.0, 0
    for i, second in sets[which].items():
        first = R.solve(dict(CASES[i - 1], row_flow="rough_wall"), 6400, law=law, form="shift")[0]
        for q, v in second.items():
            count += 1
            worst = max(worst, abs(first[q] / v - 1))
    print(f"{which} law: {len(sets[which])} cases, {count} outputs, largest relative difference {worst:.1e} "
          f"(limit 2e-4): {'agree' if count and worst < 2e-4 else 'NOT SHOWN'}")
