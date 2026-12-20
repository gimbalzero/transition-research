"""Derive per-case wall lines and bubble columns from the 29 parameterized periodic-hill DNS files (Xiao, Wu, Laizet &
Duan 2020; NASA TMR zip DNS_29_Periodic_Hills.zip, not committed: 1.2 GB, kept in data/sources/periodic_hills_xiao2020/).
Each file is a Cartesian 768 x J point grid (x fastest), immersed-boundary solid points all zero.
Per case (derived.npz, keys '<case>__<field>', plain float arrays):
  wall: x, y_wall (first fluid point per column), u_near (U interpolated at y_wall + 0.02 H, vertically; the first
        fluid point itself is unreliable at the immersed boundary), U_e (column maximum of U)
  regions: sign-change regions of u_near with flickers merged: negative or positive runs shorter than 0.05 H are
           absorbed into their neighbours; bubble = the first negative region starting at x > 0 (the first downward
           zero crossing after the crest) up to the next upward crossing; x_sep, x_reat by linear interpolation;
           x_prev_reat = the end of the last negative region before x_sep going backward around the period
  columns at x_sep + k L/20, k = 0..20 (nearest grid column; k = 0 is the separation column, k = 20 reattachment):
  y, U, V, uu, vv, ww, uv, dissipation (fluid points only).
Run with python -I from the repository root; untrusted input is parsed as numbers only.
Option --near (added 2026-12-19; derived.npz is then NOT rewritten, its arrays are recomputed and checked equal to the
committed file, and derived_near.npz is written instead), per case with a bubble, keys '<case>__<field>':
  Lx (period = I dx); p_near (p_mean interpolated at y_wall + 0.02 H, the u_near height; wall line, all x);
  up_columns  at x_sep - k L/20, k = 1..5 (nearest grid column, periodic wrap): [k, xi, x, y, U, V, uu, vv, ww, uv, diss, p]
  near_columns: every grid column with -dx <= xi <= 0.1 L + dx:                  [j, xi, x, y, U, V, uu, vv, ww, uv, diss, p]
  where xi = x_column - x_sep (signed periodic distance) and j counts the dense columns from 0 (fluid points only)."""
import re, sys, zipfile
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
SRC = HERE.parents[0] / "sources" / "periodic_hills_xiao2020" / "dns29.zip"
NEAR = "--near" in sys.argv
out = {}; near = {}
z = zipfile.ZipFile(SRC)
for info in sorted(z.infolist(), key=lambda i: i.filename):
    if not info.filename.endswith(".dat"): continue
    name = info.filename.split("/")[-1][:-4]
    txt = z.read(info).decode()
    head = txt[:2000]; I = int(re.search(r"I=(\d+)", head).group(1)); J = int(re.search(r"J=(\d+)", head).group(1))
    a = np.array(txt.split("DT=(")[1].split(")", 1)[1].split(), dtype=np.float32).reshape(J, I, 15)
    x = a[0, :, 0].astype(float); y = a[:, 0, 1].astype(float)
    fluid = np.any(a[:, :, [2, 8, 9, 10]] != 0, axis=2)                  # (J, I)
    jw = np.argmax(fluid, axis=0)                                         # first fluid index per column
    yw = y[jw]; Ue = a[:, :, 2].max(axis=0).astype(float)
    un = np.array([np.interp(y[jw[i]] + 0.02, y, a[:, i, 2]) for i in range(I)])
    dx = x[1] - x[0]; neg = un < 0
    runs = []                                            # (sign, i0, i1)
    i = 0
    while i < I:
        j = i
        while j + 1 < I and neg[j + 1] == neg[i]: j += 1
        runs.append([bool(neg[i]), i, j]); i = j + 1
    changed = True
    while changed and len(runs) > 1:                     # absorb short runs (< 0.05 H) into their neighbours
        changed = False
        for q, r_ in enumerate(runs):
            if (r_[2] - r_[1] + 1) * dx < 0.05 and len(runs) > 1:
                if q > 0: runs[q - 1][2] = r_[2]
                else: runs[1][1] = r_[1]
                runs.pop(q); changed = True; break
        mer = [runs[0]]
        for r_ in runs[1:]:
            if r_[0] == mer[-1][0]: mer[-1][2] = r_[2]
            else: mer.append(r_)
        runs = mer
    negs = [r_ for r_ in runs if r_[0]]
    rec = dict(x=x, y_wall=yw, u_near=un, U_e=Ue, I=I, J=J, neg_regions=np.array([[x[r_[1]], x[r_[2]]] for r_ in negs]))
    first = next((r_ for r_ in negs if x[r_[1]] > 0), None)
    if first is not None:
        i0, i1 = first[1], first[2]
        xs = x[i0 - 1] + (0 - un[i0 - 1]) * dx / (un[i0] - un[i0 - 1]) if un[i0 - 1] > 0 else x[i0]
        xr = x[i1] + (0 - un[i1]) * dx / (un[i1 + 1] - un[i1]) if i1 + 1 < I and un[i1 + 1] > 0 else x[i1]
        prev = [r_ for r_ in negs if r_[2] < i0]
        xpr = x[prev[-1][2]] if prev else x[negs[-1][2]]     # backward around the period
        L = xr - xs; cols = []
        for k in range(21):
            ic = int(np.argmin(abs(x - (xs + k * L / 20)))); m = fluid[:, ic]
            cols.append(np.c_[np.full(m.sum(), x[ic]), y[m], a[m, ic][:, [2, 3, 8, 9, 10, 11, 6]]])
        rec.update(x_sep=xs, x_reat=xr, x_prev_reat=xpr, columns=np.array(cols, dtype=object))
        if NEAR:
            Lx = I * dx; xi_all = (x - xs + Lx / 2) % Lx - Lx / 2              # signed periodic distance from x_sep
            pn = np.array([np.interp(y[jw[i]] + 0.02, y, a[:, i, 5]) for i in range(I)])
            V8 = [2, 3, 8, 9, 10, 11, 6, 5]                                  # U V uu vv ww uv diss p
            def colrows(tag, ic):
                m = fluid[:, ic]; return np.c_[np.full(m.sum(), tag), np.full(m.sum(), xi_all[ic]), np.full(m.sum(), x[ic]), y[m], a[m, ic][:, V8]]
            up = [colrows(k, int(np.argmin(np.abs(xi_all + k * L / 20)))) for k in range(1, 6)]
            idx = np.where((xi_all >= -dx) & (xi_all <= 0.1 * L + dx))[0]; idx = idx[np.argsort(xi_all[idx])]
            nc = [colrows(j, ic) for j, ic in enumerate(idx)]
            near[name] = dict(Lx=Lx, p_near=pn, up_columns=np.concatenate(up).astype(np.float64), near_columns=np.concatenate(nc).astype(np.float64))
            near[name]["msg"] = (f"  near: Lx {Lx:.4f}; upstream xi {[round(float(u[0, 1]), 4) for u in up]}; {len(idx)} dense columns xi {xi_all[idx[0]]:+.4f}..{xi_all[idx[-1]]:+.4f} (0.1 L = {0.1 * L:.4f})")
    out[name] = rec
    print(f"{name}: I {I} J {J}; negative regions {np.round(rec['neg_regions'], 2).tolist()}; " + (f"bubble x {rec['x_sep']:.3f}..{rec['x_reat']:.3f}, previous reattachment {rec['x_prev_reat']:.3f}" if 'x_sep' in rec else "no separation"))
    if name in near: print(near[name].pop("msg"))
flat = {}
for name, r in out.items():
    for k_, v_ in r.items():
        if k_ == "columns":
            flat[f"{name}__columns"] = np.concatenate([np.c_[np.full(len(c), q), c] for q, c in enumerate(v_)]).astype(np.float64)
        else:
            flat[f"{name}__{k_}"] = np.asarray(v_, dtype=np.float64)
if not NEAR:
    np.savez_compressed(HERE / "derived.npz", **flat)  # plain arrays, no pickle
else:
    old = np.load(HERE / "derived.npz")
    same = set(old.files) == set(flat) and all(np.array_equal(old[k], flat[k]) for k in flat)
    print(f"derived.npz recomputed: {len(flat)} arrays, identical to the committed file: {same}")
    if not same: sys.exit("derived.npz arrays differ: refusing to write derived_near.npz")
    np.savez_compressed(HERE / "derived_near.npz", **{f"{n}__{k}": np.asarray(v, dtype=np.float64) for n, r in near.items() for k, v in r.items()})
# columns array: [k (0..20), x, y, U, V, uu, vv, ww, uv, dissipation]
