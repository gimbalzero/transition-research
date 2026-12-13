"""I23c (SCREEN-GRADE; declared in ../../STATE.md "I23c declared"): full H-Pi rule, shear-layer part bounded between the
heights of U_min and U_max. L4 (per dU^2 S_p) primary, corrected L1 (x d_w/dU^3) secondary. One run: python i23c.py > i23c.out"""
import pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
src = (HERE / "i23.py").read_text(); exec(compile(src.split('print("I23: v\'2 budgets')[0], "i23_defs", "exec"))
GAIN = ("C", "P", "Pi", "T", "Dnu")

def frame(y, U, uv, vv, bud):          # replaces the I23 frame: bounded shear-layer part
    o = np.argsort(y); y, U, uv, vv = y[o], U[o], uv[o], vv[o]; bud = {k: v[o] for k, v in bud.items()}
    jm, jM = int(np.argmin(U)), int(np.argmax(U)); a, b = min(jm, jM), max(jm, jM)
    sel = (np.arange(len(y)) >= a) & (np.arange(len(y)) <= b)
    DU = U[jM] - U[jm]; Uy = np.gradient(U, y); jg = int(np.argmax(np.where(sel, np.abs(Uy), -np.inf))); dw = DU / abs(Uy[jg])
    jp = int(np.argmax(np.where(sel, -uv, -np.inf))); yp = y[jp]
    win = {}
    for w in WS:
        yy = np.linspace(yp - w * dw, yp + w * dw, 41); yy = yy[(yy >= y[0]) & (yy <= y[-1])]
        win[w] = {k: float(np.mean(np.interp(yy, y, v))) for k, v in bud.items()}
        win[w]["_Sp"] = abs(float(np.mean(np.interp(yy, y, Uy)))); win[w]["_vv"] = float(np.mean(np.interp(yy, y, vv)))
    return dict(win=win, DU=DU, dw=dw, yp=yp, ygrad=y[jg], off=(y[jg] - yp) / dw)

def norm(f, mode, w=0.1):
    W = f["win"][w]
    fac = 1.0 / (f["DU"]**2 * W["_Sp"]) if mode == "L4" else f["dw"] / f["DU"]**3
    return {k: W[k] * fac for k in W if not k.startswith("_")}

def spread(f, mode):
    vals = [norm(f, mode, w) for w in WS]
    return {k: max(v[k] for v in vals) - min(v[k] for v in vals) for k in vals[0]}

def rule(c, st, mode):
    t, u = norm(c, mode), norm(st, mode); sc, ss = spread(c, mode), spread(st, mode)
    floor = 2 * np.sqrt(sc["Pi"]**2 + ss["Pi"]**2 + u["R"]**2)
    Gc = sum(max(t[k], 0) for k in GAIN); Gs = sum(max(u[k], 0) for k in GAIN); dG = Gc - Gs
    share = {k: (max(t[k], 0) - max(u[k], 0)) / dG for k in GAIN} if dG > 0 else {k: np.nan for k in GAIN}
    ratio = t["Pi"] / u["Pi"]
    c1 = max(GAIN, key=lambda k: t[k]) == "Pi" and max(GAIN, key=lambda k: u[k]) == "Pi"
    c2 = ratio >= 1.2; c3 = dG > 0 and share["Pi"] >= 0.5
    k1 = ratio <= 1.0; k2 = abs(t["Pi"] - u["Pi"]) < floor; k3 = dG > 0 and any(share[k] > 0.5 for k in GAIN if k != "Pi")
    v = "H-Pi" if (c1 and c2 and c3) else ("KILL" if (k1 or k2 or k3) else "neither")
    tau_c = c["win"][0.1]["_vv"] / c["win"][0.1]["eps"]; tau_s = st["win"][0.1]["_vv"] / st["win"][0.1]["eps"]
    sc_ = c["win"][0.1]["_Sp"] if mode == "L4" else c["DU"] / c["dw"]; ss_ = st["win"][0.1]["_Sp"] if mode == "L4" else st["DU"] / st["dw"]
    print("    %s: Pi c|s %.4g|%.4g ratio %.2f floor %.3g | G c|s %.4g|%.4g dG %+.3g | shares %s | C1 %s C2 %s C3 %s | kills %s %s %s -> %s | tau ratio %.2f"
          % (mode, t["Pi"], u["Pi"], ratio, floor, Gc, Gs, dG, " ".join("%s %+.2f" % (k, share[k]) for k in GAIN), c1, c2, c3, k1, k2, k3, v, tau_c * sc_ / (tau_s * ss_)))
    return v

res = {}
for s, nnn in ((0.64, 360), (0.96, 411)):
    st = lmk(nnn); print("\n==== s = %.2f   LMK x/h %.0f: dU %.3f d_w %.3f max|Uy| offset %+.2f d_w%s  S_p %.3f  v'2/dU^2 %.4f"
                         % (s, st["x"], st["DU"], st["dw"], st["off"], "" if abs(st["off"]) <= 1 else " FLAG", st["win"][0.1]["_Sp"], st["win"][0.1]["_vv"] / st["DU"]**2))
    for cn, fn in (("curved step LES", curved), ("periodic hill LES", hill)):
        c = fn(s); W = c["win"][0.1]
        print("  %s x %.2f s %.3f: dU %.3f d_w %.3f max|Uy| offset %+.2f d_w%s  S_p %.3f  v'2/dU^2 %.4f  phi %.4g Dp %.4g (raw)"
              % (cn, c["x"], c["s"], c["DU"], c["dw"], c["off"], "" if abs(c["off"]) <= 1 else " FLAG", W["_Sp"], W["_vv"] / c["DU"]**2, W["phi"], W["Dp"]))
        for mode in ("L4", "L1"): res[(cn, s, mode)] = rule(c, st, mode)

print("\nVERDICT (L4 decides; L1 corrected secondary)")
overall = []
for cn in ("curved step LES", "periodic hill LES"):
    out = {}
    for mode in ("L4", "L1"):
        v = {res[(cn, s, mode)] for s in (0.64, 0.96)}; out[mode] = v.pop() if len(v) == 1 else "mixed"
    tag = "" if out["L4"] == out["L1"] else "  [normalisation-dependent: L1 %s]" % out["L1"]
    print("  %-18s L4 %s%s" % (cn, out["L4"], tag)); overall.append((out["L4"], out["L4"] == out["L1"]))
v = {o[0] for o in overall}
print("  OVERALL: %s%s" % (v.pop() if len(v) == 1 else "mixed between crest flows", "" if all(o[1] for o in overall) else " (normalisation-dependent)"))
print("Caveats: Re 5100 vs 13700/10595; crest eps22 is the budget remainder; LMK Pi not split (H-Pi is about Pi = phi + Dp).")
