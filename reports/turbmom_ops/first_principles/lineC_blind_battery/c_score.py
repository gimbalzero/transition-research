"""c_score: open the measured stresses of the blind battery and score the committed tables (c_tables.json) with
the criteria frozen in LOOPC2_FREEZE.md section 5 and the per-flow freezes LOOPC2 to LOOPC7. Changes nothing in the
tables. Line C sandbox, screen-grade. Exits 0 when the scoring completes; verdicts are in the output."""
import json
import os
import re
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "..", "..", "data", "agard_ar345_homogeneous")
NUM = r"[-+]?(\d+\.?\d*|\.\d+)([eEdD][-+]?\d+)?"


def table(path, ncol):
    rows = []
    for ln in open(path, errors="replace"):
        t = ln.split()
        if len(t) == ncol and all(re.fullmatch(NUM, x) for x in t):
            rows.append([float(x.replace("D", "E").replace("d", "e")) for x in t])
    return np.array(rows)

TAB = json.load(open(os.path.join(HERE, "c_tables.json")))
INP = json.load(open(os.path.join(HERE, "c_inputs.json")))
FLOOR, TOL = 0.133, 0.15
K4 = "K4 self-checks: PASS" in open(os.path.join(HERE, "c_predict.log")).read()
SUMMARY = []


def err(p, m):
    return np.abs(p - m) / np.maximum(np.abs(m), FLOOR)


def model(case, variant, grid, pick):
    t = np.array(TAB[case][variant][grid])
    return np.stack([f(t) for f in pick], 1)


def k2_change(dm, dp):
    if abs(dm) < 0.01:
        return abs(dp) < 0.02
    return bool(dm * dp > 0 and 0.5 <= dp / dm <= 2.0)


def score(label, case, variant, names, pick, meas, scored, responses, first, coord, extra_variants=(), k2_mode="change"):
    """meas: stations x quantities. responses: list of (name, function of a row-array -> series)."""
    mod, fine = model(case, variant, "base", pick), model(case, variant, "fine", pick)
    print(f"\n== {label}: {case}, rate '{variant}' ==")
    print("   station | measured " + " ".join(names) + " | model " + " ".join(names))
    for i in range(len(meas)):
        tag = " " if scored[i] else "*"
        print(f"  {coord[i]:8.3f}{tag}| " + " ".join(f"{v:+.4f}" for v in meas[i]) + " | " + " ".join(f"{v:+.4f}" for v in mod[i]))
    print("   (* not scored)")
    e = err(mod[scored], meas[scored]).mean(0)
    null = err(np.repeat(mod[:1], scored.sum(), 0), meas[scored]).mean(0)
    k1 = bool(np.all(e <= TOL))
    for n, a, b in zip(names, e, null):
        print(f"   K1 {n}: mean error {a:.1%} (limit 15%): {'PASS' if a <= TOL else 'FAIL'}   [no-response reference {b:.1%}]")
    for ev in extra_variants:
        ee = err(model(case, ev, "base", pick)[scored], meas[scored]).mean(0)
        print(f"      not scored, variant {ev}: " + " ".join(f"{n} {a:.1%}" for n, a in zip(names, ee)))
    k2 = True
    for rn, f in responses:
        sm, sp = f(meas), f(mod)
        if k2_mode == "change":
            dm, dp = sm[-1] - sm[first], sp[-1] - sp[first]
            good = k2_change(dm, dp)
            print(f"   K2 change of {rn} from station {coord[first]:.3f} to {coord[-1]:.3f}: measured {dm:+.4f}, model {dp:+.4f}: {'PASS' if good else 'FAIL'}")
        else:
            rm, rp = np.ptp(sm[scored]), np.ptp(sp[scored])
            cc = float(np.corrcoef(sm[scored], sp[scored])[0, 1])
            good = rp < 0.02 if rm < 0.01 else bool(0.5 <= rp / rm <= 2.0 and cc > 0.5)
            print(f"   K2 range of {rn} over the scored stations: measured {rm:.4f}, model {rp:.4f}, correlation {cc:+.2f}: {'PASS' if good else 'FAIL'}")
        k2 &= good
    c3 = float(np.max(np.abs(fine[scored] - mod[scored]) / np.maximum(np.abs(mod[scored]), FLOOR)))
    k3 = c3 < 0.02
    print(f"   K3 refined run changes scored values by at most {c3:.2%} (limit 2%): {'PASS' if k3 else 'FAIL'}")
    v = k1 and k2 and k3 and K4
    print(f"   VERDICT {case} '{variant}': {'PASS' if v else 'FAIL'}  (K1 {'ok' if k1 else 'fail'}, K2 {'ok' if k2 else 'fail'}, K3 {'ok' if k3 else 'fail'}, K4 {'ok' if K4 else 'fail'})")
    SUMMARY.append((label, case, variant, v, k1, k2, k3, e, names))
    return v, mod


R = lambda i, j, s=1.0: (lambda t: s * t[:, i, j])

# ---- ONERA transverse flows (laboratory axes; x1 = duct axis) ----
on_names = ["u2/q2", "v2/q2", "w2/q2", "vw/q2"]
on_pick = [R(0, 0), R(1, 1), R(2, 2), R(1, 2)]
for label, case, variants, resp, mode in (
        ("LOOPC2 transverse plane strain", "HOM05", [("E", ["E_iso"])], [("vw/q2", lambda a: a[:, 3]), ("u2/q2", lambda a: a[:, 0])], "change"),
        ("LOOPC3 transverse shear", "HOM20", [("E", ["E_iso"]), ("S", ["S_iso"])], [("vw/q2", lambda a: a[:, 3]), ("(w2-v2)/q2", lambda a: a[:, 2] - a[:, 1])], "change"),
        ("LOOPC4 rotation-dominated plane strain", "HOM14", [("E", ["E_iso"])], [("vw/q2", lambda a: a[:, 3]), ("(w2-v2)/q2", lambda a: a[:, 2] - a[:, 1])], "range")):
    d = table(os.path.join(DATA, case, case.lower() + "a.dat"), 11)
    meas = d[:, 3:7] / (d[:, 3] + d[:, 4] + d[:, 5])[:, None]
    scored = np.arange(len(d)) >= 1
    for v, extra in variants:
        score(label, case, v, on_names, on_pick, meas, scored, resp, 0, np.array(INP[case]["x"]), extra, mode)

# ---- HOM12: axisymmetric contraction, without and with rotation ----
last = {}
for c in "abcd":
    d = table(os.path.join(DATA, "HOM12", f"hom12{c}.dat"), 8)
    meas = (d[:, 4] / d[:, 6])[:, None]
    scored = np.arange(len(d)) >= 1
    v, mod = score("LOOPC5 axisymmetric contraction" + (" with rotation" if c in "bd" else ""), "HOM12" + c, "E", ["u2/q2"], [R(0, 0)],
                   meas, scored, [("u2/q2", lambda a: a[:, 0])], 0, np.array(INP["HOM12" + c]["x"]), ["E_iso"])
    last[c] = (meas[-1, 0], mod[-1, 0], v)
k2r = True
for duct, (a, b) in (("duct 1", "ab"), ("duct 2", "cd")):
    dm, dp = last[b][0] - last[a][0], last[b][1] - last[a][1]
    good = k2_change(dm, dp)
    k2r &= good
    print(f"   K2r {duct}: u2/q2 at the last station, rotating minus non-rotating: measured {dm:+.4f}, model {dp:+.4f}: {'PASS' if good else 'FAIL'}")
vC5 = all(last[c][2] for c in "abcd") and k2r
print(f"   VERDICT LOOPC5 (all four configurations and K2r): {'PASS' if vC5 else 'FAIL'}; without rotation (a, c): "
      f"{'PASS' if last['a'][2] and last['c'][2] else 'FAIL'}; with rotation (b, d): {'PASS' if last['b'][2] and last['d'][2] else 'FAIL'}; K2r {'ok' if k2r else 'fail'}")

# ---- DNS shear from isotropy ----
sh_names = ["uu/q2", "vv/q2", "ww/q2", "-uv/q2"]
sh_pick = [R(0, 0), R(1, 1), R(2, 2), R(0, 1, -1.0)]
sh_resp = [("-uv/q2", lambda a: a[:, 3]), ("uu/q2", lambda a: a[:, 0])]
d = table(os.path.join(DATA, "HOM24", "velocity.dat"), 8)
m24 = np.stack([d[:, 3] + 1 / 3, d[:, 4] + 1 / 3, 1 / 3 - d[:, 3] - d[:, 4], -d[:, 5]], 1)
rows = []
for b in open(os.path.join(DATA, "HOM25", "moonlee.dat"), errors="replace").read().split("FIELD ID")[1:]:
    L = b.splitlines()
    if not any(ln.strip() == "Ui,j" for ln in L):
        continue
    i = next(j for j, ln in enumerate(L) if ln.strip() == "Rij")
    r = [float(x) for x in L[i + 1].split()]
    q2 = r[0] + r[3] + r[5]
    rows.append([r[0] / q2, r[3] / q2, r[5] / q2, -r[1] / q2])
m25 = np.array(rows)
shear_v = {}
for case, meas in (("HOM24", m24), ("HOM25", m25)):
    St = np.array(INP[case]["St"])
    for v in ("E", "S"):
        shear_v[(case, v)] = score("LOOPC6 shear from isotropy", case, v, sh_names, sh_pick, meas, St > 0, sh_resp, 0, St)[0]
for v in ("E", "S"):
    print(f"   VERDICT LOOPC6 rate '{v}' (both simulations): {'PASS' if shear_v[('HOM24', v)] and shear_v[('HOM25', v)] else 'FAIL'}")

# ---- HOM26: developed shear through a contraction ----
con_names = ["u1u1/q2", "u2u2/q2", "u3u3/q2", "-u1u2/q2"]
con_resp = [("-u1u2/q2", lambda a: a[:, 3]), ("(u1u1-u2u2)/q2", lambda a: a[:, 0] - a[:, 1])]
con_v = {}
for c in "ab":
    d = table(os.path.join(DATA, "HOM26", f"hom26{c}.dat"), 7)
    meas = d[:, 3:7] / d[:, 3:6].sum(1)[:, None]
    scored = d[:, 0] >= 7.6
    for v in ("C", "L"):
        con_v[(c, v)] = score("LOOPC7 shear through a contraction", "HOM26" + c, v, con_names, sh_pick, meas, scored, con_resp,
                              int(np.argmax(scored)), d[:, 0])[0]
for v in ("C", "L"):
    print(f"   VERDICT LOOPC7 rate '{v}' (both cases): {'PASS' if con_v[('a', v)] and con_v[('b', v)] else 'FAIL'}")

print("\n== summary (K1 mean errors per quantity) ==")
for label, case, variant, v, k1, k2, k3, e, names in SUMMARY:
    print(f"   {case:7s} {variant:2s} {'PASS' if v else 'FAIL'}  K1 {'ok  ' if k1 else 'fail'} K2 {'ok  ' if k2 else 'fail'} K3 {'ok  ' if k3 else 'fail'} | " + " ".join(f"{n} {a:.0%}" for n, a in zip(names, e)))
