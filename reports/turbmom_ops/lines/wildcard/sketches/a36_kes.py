"""a36: sketch-lane kill test of backlog I23 (KES, kinematic eddy superposition, population from the exact stress),
auditioned as the published Perry-Marusic model (N1): the published type-A eddy, no shape tuning. Frozen text:
STATE.md section "a36". Screen-grade; no law is tested.

Eddy (Nickels & Marusic 2001, JFM 448, fig. 6b): two straight vortex rods from (x, y, z) = (0, -0.8, 0) and
(0, +0.8, 0) to the head (1, 0, 1), in units of the eddy height h. Gaussian cores (Biot-Savart factor 1 - exp(-d^2/rc^2)),
rc = 0.1 h, FIXED here before any run (the core radius is not given in the part of the paper read; not tuned).
Coordinates: x streamwise, y spanwise, z wall-normal. Walls at z = 0 and z = 2 delta. Images: own wall (z -> -z),
far wall (z -> 4 delta - z), and both second-order reflections; each reflection reverses the circulation.
Eddies are uniformly random in (x, y) (Campbell's theorem): I_ij(z; h) = int int u_i u_j dx dy over x in [-3.5h, 4.5h],
y in [-4h, 4h], dx = 0.05 h (native) and 0.025 h (resolution check); I_ij = 0 where both z/h and (2 delta - z)/h > 8.
Sizes: 30 log-spaced h from h_min = 100 nu/u_tau (Perry & Chong 1982) to 2 delta (the full gap; no per-flow choice).
Families: bottom wall W_j >= 0 on the grid; the top-wall family is the same population mapped by the flow's symmetry:
  channel (mirror z -> 2 delta - z): uw flips sign, normal stresses unchanged;
  Couette (rotation by pi about the spanwise axis): all of uu, vv, ww, uw unchanged.
Target: the exact Reynolds shear stress tau_R+ = tau_total+ - dU+/dy+, tau_total+ = 1 - y/delta (channel), 1 (Couette),
dU+/dy+ from the DNS mean (the Perry-Marusic route); fit points: 60 log-spaced y+ from 30 to delta.
Regularisations (both run; the verdict must agree): (a) parametric W_j = A for h_j <= H_c, 0 above (P_H ~ 1/h with a
cut), A >= 0 by least squares, H_c scanned over the grid; (b) Tikhonov on the second difference in ln h with W >= 0
(NNLS on the augmented system), lambda the largest on a log grid with relative rms residual <= 0.03 (else the smallest).
Readings (model R_ij interpolated in ln y):
  (i)  Couette/channel N/k, N = uu - ww_normal (here uu - zz), at the fact-54 matched points (Lee-Moser channel 1000,
       5200 against Lee-Moser Couette 500 both boxes; pairs |d(Sk/eps)| < 5%, |d(P/eps)| < 0.05, y+ >= 30,
       0.1 <= y/delta <= 0.95; DNS positions, model values); median over pairs. Pass: [1.4, 2.4].
  (ii) the same for vv/k (wall-normal). Pass: [0.45, 0.80].
  (iii) channel uu+ increment from Re_tau 1000 to 5200 at y/delta 0.2: model within +-40% of the DNS increment.
  (iv) Hoyas-Oberlack Couette 1974 against channel 1000/5200 at matched points (same pairing): model N/k ratio >= 1.4.
Kills (I23 dies if any): (i) < 1.3, or N/k <= 0 in either flow at the matched points; two or more of (i)-(iv) fail;
K-ill: the verdict differs between (a) and (b); K-fit: relative rms stress residual > 0.10 for any flow under either
regularisation; K-res: the verdict differs between dx 0.05 h and 0.025 h.
Run once, after the ACK: python3 reports/turbmom_ops/lines/wildcard/sketches/a36_kes.py
"""
import os, sys, time
import numpy as np
import scipy
from scipy.optimize import nnls

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../../.."))
D = os.path.join(ROOT, "data")
print(f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}")
RC = 0.1; NH = 30; HMIN = 100.0
NODES = (np.array([0.0, -0.8, 0.0]), np.array([1.0, 0.0, 1.0]), np.array([0.0, 0.8, 0.0]))


def load(p):
    rows = []
    for line in open(p, encoding="utf-8", errors="replace"):
        if line.lstrip()[:1] in ("%", "#") or not line.strip():
            continue
        try:
            rows.append([float(x) for x in line.split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def seg(P, A, B, G):
    r0 = B - A; r1 = P - A; r2 = P - B
    c = np.cross(r1, r2); c2 = np.einsum("...i,...i", c, c)
    n1 = np.linalg.norm(r1, axis=-1); n2 = np.linalg.norm(r2, axis=-1)
    dot = np.einsum("...i,i", r1, r0) / n1 - np.einsum("...i,i", r2, r0) / n2
    d2 = c2 / np.dot(r0, r0)
    f = G / (4 * np.pi) * dot / np.where(c2 > 1e-30, c2, 1e-30) * (1 - np.exp(-d2 / RC ** 2))
    return c * f[..., None]


def systems(gap):
    """Vortex systems in units of h for an eddy of height 1 in a gap of height gap (= 2 delta / h): (nodes, sign)."""
    a, b, c = NODES
    def refl(p, z0):
        q = p.copy(); q[2] = 2 * z0 - q[2]; return q
    out = [((a, b, c), 1.0), (tuple(refl(p, 0.0) for p in (a, b, c)), -1.0), (tuple(refl(p, gap) for p in (a, b, c)), -1.0)]
    out.append((tuple(refl(refl(p, 0.0), gap) for p in (a, b, c)), 1.0))
    out.append((tuple(refl(refl(p, gap), 0.0) for p in (a, b, c)), 1.0))
    return out


def kernel(zs_over_h, gap, dx):
    x = np.arange(-3.5, 4.5, dx); y = np.arange(-4.0, 4.0, dx); X, Y = np.meshgrid(x, y, indexing="ij")
    sy = systems(gap); out = np.zeros((len(zs_over_h), 4))   # uu, vv(span), zz(normal), uz
    for i, z in enumerate(zs_over_h):
        if z > 8 and (gap - z) > 8:
            continue
        P = np.stack([X, Y, np.full_like(X, z)], -1); u = np.zeros_like(P)
        for (n0, n1, n2), s in sy:
            u += seg(P, n0, n1, s) + seg(P, n1, n2, s)
        w = dx * dx
        out[i] = [np.sum(u[..., 0] ** 2) * w, np.sum(u[..., 1] ** 2) * w, np.sum(u[..., 2] ** 2) * w, np.sum(u[..., 0] * u[..., 2]) * w]
    return out


def flow_kernels(ret, z, dx):
    """K[j, i, c]: bottom-family intensity for size h_j at heights z (wall units), with h^2 area scaling folded in."""
    hs = np.exp(np.linspace(np.log(HMIN), np.log(2 * ret), NH)); gap = 2 * ret
    K = np.zeros((NH, len(z), 4))
    for j, h in enumerate(hs):
        K[j] = kernel(z / h, gap / h, dx)    # velocity ~ 1/h and area ~ h^2 cancel: unit-circulation weights absorb u_h^2 h^2
    return hs, K


def model_stress(K, W, z, ret, kind):
    zb = np.concatenate([z, 2 * ret - z])
    R = np.einsum("j,jic->ic", W, K)          # bottom family on zb
    n = len(z); Rb, Rt = R[:n], R[n:]
    sgn = np.array([1, 1, 1, -1.0]) if kind == "channel" else np.array([1, 1, 1, 1.0])
    return Rb + sgn * Rt                       # on z (lower half)


def fit(K, z, ret, kind, target, mode):
    n = len(z)
    sgn = -1.0 if kind == "channel" else 1.0
    A = -(K[:, :n, 3] + sgn * K[:, n:, 3]).T   # -R12 per unit weight, rows = fit points
    if mode == "a":
        best = None
        for c in range(1, NH + 1):
            col = A[:, :c].sum(1); amp = max(np.dot(col, target) / np.dot(col, col), 0.0)
            res = np.sqrt(np.mean((amp * col - target) ** 2)) / np.sqrt(np.mean(target ** 2))
            if best is None or res < best[0]:
                best = (res, c, amp)
        W = np.zeros(NH); W[:best[1]] = best[2]; return W, best[0], f"H_c index {best[1]}/{NH}"
    D2 = np.diff(np.eye(NH), 2, axis=0); scale = np.linalg.norm(A) ** 2
    sol = None
    for lam in np.logspace(2, -8, 41):
        W, _ = nnls(np.vstack([A, np.sqrt(lam * scale) * D2]), np.concatenate([target, np.zeros(NH - 2)]))
        res = np.sqrt(np.mean((A @ W - target) ** 2)) / np.sqrt(np.mean(target ** 2))
        if res <= 0.03:
            sol = (W, res, f"lambda {lam:.1e}"); break
    if sol is None:
        sol = (W, res, f"lambda {lam:.1e} (smallest; residual above 0.03)")
    return sol


def dns(kind, name):
    if name.startswith("ch"):
        re_ = int(name[2:]); pre = os.path.join(D, f"wall_budget_dns/channel_lee_moser/LM_Channel_{re_}_")
        m, f, b = load(pre + "mean_prof.dat"), load(pre + "vel_fluc_prof.dat"), load(pre + "RSTE_k_prof.dat")
        return dict(ret=float(m[-1, 1] / m[-1, 0]), eta=m[:, 0], yp=m[:, 1], dU=m[:, 3], uu=f[:, 2], vv=f[:, 3], ww=f[:, 4], uv=f[:, 5], k=f[:, 8], eps=np.abs(b[:, 7]))
    if name.startswith("lmcou"):
        pre = os.path.join(D, f"couette_dns_lee_moser2018/LM_Couette_R0500_{name[5:]}_")
        m, f, b = load(pre + "mean_prof.txt"), load(pre + "vel_fluc_prof.txt"), load(pre + "RSTE_k_prof.txt")
        return dict(ret=float(m[-1, 1] / m[-1, 0]), eta=m[:, 0], yp=m[:, 1], dU=m[:, 3], uu=f[:, 2], vv=f[:, 3], ww=f[:, 4], uv=f[:, 5], k=f[:, 8], eps=np.abs(b[:, 7]))
    m = load(os.path.join(D, "couette_dns/Cou2000.16pi.avg.txt")); lo = m[:, 0] <= 1.0 + 1e-9; m = m[lo]
    bud = {c: load(os.path.join(D, f"couette_budget_hoyas2024/Cou2000.16pi6pi.{c}.txt")) for c in ("uu", "vv", "ww")}
    yb = bud["uu"][:, 0]; E = -0.5 * sum(bud[c][:, 2] for c in bud); sel = yb <= 1.0 + 1e-9
    eps = np.interp(m[:, 0], yb[sel], E[sel])
    uu, vv, ww = m[:, 3] ** 2, m[:, 4] ** 2, m[:, 5] ** 2
    return dict(ret=float(m[-1, 1] / m[-1, 0]), eta=m[:, 0], yp=m[:, 1], dU=m[:, 7], uu=uu, vv=vv, ww=ww, uv=m[:, 6], k=(uu + vv + ww) / 2, eps=eps)


def pairs(A, B):
    """fact-54 pairing: DNS positions (y/delta) in A and B with |d(Sk/eps)| < 5% and |d(P/eps)| < 0.05."""
    def pts(d):
        s = (d["eta"] >= 0.1) & (d["eta"] <= 0.95) & (d["yp"] >= 30)
        return d["eta"][s], np.abs(d["dU"][s] * d["k"][s] / d["eps"][s]), np.abs(-d["uv"][s] * d["dU"][s] / d["eps"][s])
    ea, sa, pa = pts(A); eb, sb, pb = pts(B); out = []
    for i in range(len(ea)):
        for j in range(len(eb)):
            if abs(sa[i] / sb[j] - 1) < 0.05 and abs(pa[i] - pb[j]) < 0.05:
                out.append((ea[i], eb[j]))
    return np.array(out)


def interp_ln(z, R, zq):
    return np.array([np.interp(np.log(zq), np.log(z), R[:, c]) for c in range(R.shape[1])]).T


def run(dx):
    names = {"ch1000": "channel", "ch5200": "channel", "lmcou020PI": "Couette", "lmcou100PI": "Couette", "ho1974": "Couette"}
    data = {n: dns(k, n) for n, k in names.items()}
    kern = {}
    for ret in sorted({round(d["ret"]) for d in data.values()}):
        t = time.time(); z = np.exp(np.linspace(np.log(30.0), np.log(ret), 60)); zb = np.concatenate([z, 2 * ret - z])
        kern[ret] = (z, flow_kernels(ret, zb, dx)); print(f"  kernels Re_tau {ret}: {time.time() - t:.0f} s")
    out = {}
    for mode in ("a", "b"):
        M = {}
        for n, kind in names.items():
            d = data[n]; ret = round(d["ret"]); z, (hs, K) = kern[ret]
            tot = (1 - z / d["ret"]) if kind == "channel" else np.ones_like(z)
            target = tot - np.interp(z, d["yp"], d["dU"])
            W, res, info = fit(K, z, ret, kind, target, mode)
            R = model_stress(K, W, z, ret, kind)
            M[n] = dict(z=z, R=R, res=res, info=info, ret=d["ret"])
            print(f"  [{mode}] {n:11} fit residual {res:.3f} ({info}); model -uv+ at y/delta 0.2 {np.interp(0.2 * d['ret'], z, -R[:, 3]):.3f}")
        def val(n, eta):
            m = M[n]; R = interp_ln(m["z"], m["R"], eta * m["ret"]); uu, vv, zz = R[:, 0], R[:, 1], R[:, 2]; k = (uu + vv + zz) / 2
            return (uu - zz) / k, zz / k
        rN, rV, neg = [], [], False
        for cc in ("ch1000", "ch5200"):
            for cu in ("lmcou020PI", "lmcou100PI"):
                P = pairs(data[cc], data[cu])
                if len(P):
                    nc, vc = val(cc, P[:, 0]); nu, vu = val(cu, P[:, 1]); neg |= bool(np.any(nc <= 0) or np.any(nu <= 0))
                    rN += list(nu / nc); rV += list(vu / vc)
        ri, rii = float(np.median(rN)) if rN else np.nan, float(np.median(rV)) if rV else np.nan
        uu_m = {n: interp_ln(M[n]["z"], M[n]["R"], np.array([0.2 * M[n]["ret"]]))[0, 0] for n in ("ch1000", "ch5200")}
        uu_d = {n: np.interp(0.2, data[n]["eta"], data[n]["uu"]) for n in ("ch1000", "ch5200")}
        inc_m, inc_d = uu_m["ch5200"] - uu_m["ch1000"], uu_d["ch5200"] - uu_d["ch1000"]
        rIV = []
        for cc in ("ch1000", "ch5200"):
            P = pairs(data[cc], data["ho1974"])
            if len(P):
                nc, _ = val(cc, P[:, 0]); nu, _ = val("ho1974", P[:, 1]); rIV += list(nu / nc)
        riv = float(np.median(rIV)) if rIV else np.nan
        t_i = 1.4 <= ri <= 2.4; t_ii = 0.45 <= rii <= 0.80; t_iii = abs(inc_m / inc_d - 1) <= 0.40 if inc_d != 0 else False; t_iv = riv >= 1.4
        fails = [not t_i, not t_ii, not t_iii, not t_iv]
        dead_fit = any(m["res"] > 0.10 for m in M.values())
        dies = (not np.isfinite(ri)) or ri < 1.3 or neg or sum(fails) >= 2 or dead_fit
        print(f"  [{mode}] (i) N/k ratio {ri:.3f} (n {len(rN)}) {'pass' if t_i else 'FAIL'} | (ii) vv/k ratio {rii:.3f} {'pass' if t_ii else 'FAIL'} | "
              f"(iii) uu+ increment model {inc_m:+.3f} DNS {inc_d:+.3f} {'pass' if t_iii else 'FAIL'} | (iv) HO N/k ratio {riv:.3f} (n {len(rIV)}) {'pass' if t_iv else 'FAIL'}")
        print(f"  [{mode}] N/k <= 0 at matched points: {neg}; K-fit (residual > 0.10): {dead_fit}; -> {'DIES' if dies else 'survives'}")
        out[mode] = dies
    return out


res = {}
for dx, lab in ((0.05, "native dx 0.05 h"), (0.025, "check dx 0.025 h")):
    print(f"\n=== {lab} ===")
    res[dx] = run(dx)
k_ill = (res[0.05]["a"] != res[0.05]["b"]) or (res[0.025]["a"] != res[0.025]["b"])
k_res = res[0.05] != res[0.025]
dies = any(res[0.05].values()) or any(res[0.025].values()) or k_ill or k_res
print(f"\n  K-ill (a vs b): {'TRIGGERED' if k_ill else 'clear'}; K-res (dx): {'TRIGGERED' if k_res else 'clear'}")
print(f"\nFROZEN-RULE VERDICT: I23 (KES, published Perry-Marusic eddy) {'DIES' if dies else 'SURVIVES the kill test'} "
      f"(native a/b {res[0.05]['a']}/{res[0.05]['b']}, check a/b {res[0.025]['a']}/{res[0.025]['b']}, K-ill {k_ill}, K-res {k_res})")
