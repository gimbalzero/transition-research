"""fp31: score EDQNM_SHEAR_FREEZE.md: closure run(s) of fp29 against Rogers & Moin C128U, St 8, 10, 12, 14."""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DAT = os.path.join(HERE, "..", "..", "..", "data", "homogeneous_shear_rogers_moin1987", "hom23uU.dat")
S_RM = 28.284270
LIM = dict(b12=0.15, b11=0.20, b22=0.20, b33=0.30, P_eps=0.15, Sq2_eps=0.20)
ST = [8.0, 10.0, 12.0, 14.0]

rows = []
for line in open(DAT):
    v = line.split()
    if len(v) == 6:
        try:
            rows.append([float(x) for x in v])
        except ValueError:
            pass
rm = {}
for St, uu, vv, ww, uv, eps in rows:
    if St in rm:
        continue
    q2 = uu + vv + ww
    rm[St] = dict(b11=uu / q2 - 1 / 3, b22=vv / q2 - 1 / 3, b33=ww / q2 - 1 / 3, b12=uv / q2,
                  P_eps=-S_RM * uv / eps, Sq2_eps=S_RM * q2 / eps)

runs = sys.argv[1:] or ["fp29_run_N32.json"]
model = {}
for r in runs:
    d = json.load(open(os.path.join(HERE, r)))
    by = {round(x["St"], 6): x for x in d["rows"]}
    if not all(s in by for s in ST):
        print(f"{r}: incomplete (last St {max(by)})"); continue
    model[r] = {q: np.mean([by[s][q] for s in ST]) for q in LIM}
    model[r]["traj"] = by

print("fp31: constant-free EDQNM (lam from K_o = 1.72) against Rogers & Moin C128U, averages over St 8, 10, 12, 14\n")
meas = {q: np.mean([rm[s][q] for s in ST]) for q in LIM}
base = runs[0]
ok_all = True
print(f"  {'quantity':9s} {'model':>8s} {'DNS':>8s} {'error':>7s} {'limit':>6s}")
for q, lim in LIM.items():
    m = model[base][q]
    e = m / meas[q] - 1
    ok = abs(e) <= lim
    ok_all &= ok
    print(f"  {q:9s} {m:8.4f} {meas[q]:8.4f} {100*e:+6.1f}% {100*lim:5.0f}%  {'pass' if ok else 'FAIL'}")
print("\n  St trajectory (model / DNS):")
for s in sorted(rm):
    if s in model[base]["traj"]:
        x = model[base]["traj"][s]
        print(f"   St {s:4.1f}: b12 {x['b12']:+.3f}/{rm[s]['b12']:+.3f}  b11 {x['b11']:+.3f}/{rm[s]['b11']:+.3f}  "
              f"b22 {x['b22']:+.3f}/{rm[s]['b22']:+.3f}  b33 {x['b33']:+.3f}/{rm[s]['b33']:+.3f}  "
              f"P/eps {x['P_eps']:.2f}/{rm[s]['P_eps']:.2f}  Sq2/eps {x['Sq2_eps']:.2f}/{rm[s]['Sq2_eps']:.2f}")
if len(model) > 1:
    worst = max(abs(model[r][q] / model[base][q] - 1) for r in model if r != base for q in LIM)
    print(f"\nSelf-check 5 (convergence runs {', '.join(r for r in model if r != base)}): worst change {100*worst:.2f}% (limit 2%): "
          f"{'PASS' if worst <= 0.02 else 'FAIL'}")
else:
    print("\nSelf-check 5: convergence runs not available")
print("Self-check 3 failed (fp30_edqnm_checks.log): the frozen verdict is FAIL whatever the scored values.")
print(f"\nScored criteria: {'all six hold' if ok_all else 'not all hold'}.  VERDICT: FAIL as frozen (self-check 3)")
