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
sets = {"sand": {}, "fully rough": {}, "revision 2": {}}
which = "sand"
for line in text.splitlines():
    if line.startswith("Fully rough law"):
        which = "fully rough"
    elif line.startswith("Revision 2"):
        which = "revision 2"
    if m := re.match(r"case\s+(\d+)\s", line):
        i = int(m[1])
        sets[which][i] = {}
    elif (m := re.match(r"\s+(\S+)\s+coarse \S+\s+fine (\S+)", line)) and m[1] in NAMES:
        sets[which][i][NAMES[m[1]]] = float(m[2])
for which, law, form in (("sand", R.sand, "shift"), ("fully rough", R.fully_rough, "shift"),
                         ("revision 2", R.fully_rough, "origin")):
    worst, count = 0.0, 0
    for i, second in sets[which].items():
        first = R.solve(dict(CASES[i - 1], row_flow="screen" if law is R.sand else "rough_wall"), 6400, law=law, form=form)[0]
        for q, v in second.items():
            count += 1
            worst = max(worst, abs(first[q] / v - 1))
    print(f"{which} " + ("form: " if form == "origin" else "law: ") + f"{len(sets[which])} cases, {count} outputs, largest relative difference {worst:.1e} "
          f"(limit 2e-4): {'agree' if count and worst < 2e-4 else 'NOT SHOWN'}")
