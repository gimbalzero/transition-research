"""fp27: score LINSHAPE_FREEZE.md: linear-model predictions (fp26_blind_*.json) against the blind measured planes
(data/channel_spectra_shape/shape_measures_blind.csv, written by fp24 after the predictions were committed)."""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "..", "..", "..", "data", "channel_spectra_shape")
CASES = json.load(open(os.path.join(HERE, "fp26_cases.json")))
BASE = {"180": (64, 16), "2000": (128, 16)}
FINE = {"180": [(96, 16), (64, 32)], "2000": [(192, 16), (128, 32)]}
PLANES = {"180": [3, 4, 5, 6, 7], "2000": [3, 4, 5, 6, 7]}

meas = {(int(r["Re_tau"]), int(r["plane"]), r["quantity"]): r for r in csv.DictReader(open(os.path.join(D, "shape_measures_blind.csv")))}
load = lambda re, N, g: json.load(open(os.path.join(HERE, f"fp26_blind_Re{re}_N{N}_g{g}.json")))

print("fp27: stress-carrier shape, linearised equations (H1-H3) against blind spectra\n")
worst_conv, npass, nscored, worst_res = 0.0, 0, 0, 0.0
for re in ("180", "2000"):
    b = load(re, *BASE[re])
    fines = [load(re, *f) for f in FINE[re]]
    print(f"Re {re} (Re_tau {b['ret']:.0f}), base N {BASE[re][0]}, geometric set {BASE[re][1]}")
    print("   y+     a_uv pred  meas   err  |  m_uv pred  meas   err  | ok | -uv/vv pred meas | a_vv pred meas | m_vv pred meas")
    for k, (yp, r) in enumerate(zip(b["planes"], b["rows"])):
        for fn in fines:
            rf = fn["rows"][k]
            worst_conv = max(worst_conv, abs(rf["a_uv"] / r["a_uv"] - 1), abs(rf["m_uv"] / r["m_uv"] - 1))
        j = PLANES[re][k]
        mu, mv = meas[(int(re), j, "uv")], meas[(int(re), j, "vv")]
        ea = r["a_uv"] / float(mu["a"]) - 1
        em = r["m_uv"] / float(mu["m"]) - 1
        ok = abs(ea) <= 0.20 and abs(em) <= 0.20
        nscored += 1; npass += ok
        print(f"  {float(mu['y_plus']):5.1f}   {r['a_uv']:.3f}   {float(mu['a']):.3f} {100*ea:+5.0f}%  |  {r['m_uv']:5.2f}  {float(mu['m']):5.2f} {100*em:+5.0f}%  | "
              f"{'yes' if ok else 'no '} | {-r['uv_over_vv']:.3f} {-float(mu['profile_value'])/float(mv['profile_value']):.3f} | "
              f"{r['a_vv']:.3f} {float(mv['a']):.3f} | {r['m_vv']:5.2f} {float(mv['m']):5.2f}")
    worst_res = max([worst_res, b["lyap_residual"]] + [f["lyap_residual"] for f in fines])
    print(f"  Lyapunov residual {worst_res:.1e}\n")
print(f"Self-check 2 (resolution and wavenumber set): worst change in a_uv, m_uv {100*worst_conv:.2f}% (limit 2%): "
      f"{'PASS' if worst_conv <= 0.02 else 'FAIL'}")
print(f"Scored planes passing (both within 20%): {npass} of {nscored} (pass needs at least {int(0.8*nscored+0.999)})")
print(f"Self-check 3: Lyapunov residual {worst_res:.1e} (limit 1e-8): {'PASS' if worst_res < 1e-8 else 'FAIL'}")
ok = worst_res < 1e-8 and worst_conv <= 0.02 and npass >= 0.8 * nscored
print(f"\nVERDICT: {'PASS' if ok else 'FAIL'}")
