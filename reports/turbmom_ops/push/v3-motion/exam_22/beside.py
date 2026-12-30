"""Beside the verdict, no word in it (../exam_22.md, section 6): V = 3, bands, and what the carriers give away.   python beside.py VALUES.json"""
import json
import sys

v = json.load(open(sys.argv[1]))
i = (40, 60)
# band energy 1.5 to 10 per component, R0, t = .8 and 1.2, from push/kaneda-shear/programs/logs/exam at 362b2bd4b
E = {"form": {0: (0.44955860, 0.29070052), 1: (0.45457878, 0.29758640), 3: (0.49411727, 0.35315242)},
     "pairs": {0: (0.47666036, 0.32594589), 1: (0.51376364, 0.37785304), 3: (0.56274788, 0.44125880)},
     "bare": {0: (0.44535544, 0.28317401), 1: (0.45038644, 0.29013984), 3: (0.49002771, 0.34626117)}}
pc = lambda x: " ".join(f"{100 * a:+6.1f}" for a in x)
for V in (1, 3):
    d = v[f"rho_V{V}"]
    print(f"V = {V}: draws rho - 1 {pc([x - 1 for x in d])}  (e {pc(v[f'e_V{V}'])})   per cent, t = .8 1.2")
    for c in E:
        r = [E[c][V][j] / E[c][0][j] for j in (0, 1)]
        print(f"   {c:5s} rho - 1 {pc([x - 1 for x in r])} | off the draws' rho {pc([a / b - 1 for a, b in zip(r, d)])} | raw miss with carriers {pc([1.5 * E[c][V][j] / v[f'E_1.50_10.00_V{V}'][i[j]] - 1 for j in (0, 1)])}")
    for b in ("1.50_4.00", "4.00_7.00", "7.00_10.00"):
        print(f"   draws, band {b}: rho - 1 {pc([v[f'E_{b}_V{V}'][j] / v[f'E_{b}_V0'][j] - 1 for j in i])}")
