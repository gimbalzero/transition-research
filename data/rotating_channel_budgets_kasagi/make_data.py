"""Extract mean flow, Reynolds stresses and stress budgets from five files of the Kasagi laboratory DNS database.

Run from the repository root:  python -I data/rotating_channel_budgets_kasagi/make_data.py
Reads data/sources/kasagi/<code> (not committed; download from https://thtlab.jp/DNS/<code>). Writes one CSV per case
and wall (gitignored: the source reserves its rights), and prints the consistency checks (committed as make_data.log).

Each CSV is one wall's half of the channel in that wall's local frame: y is the distance from the wall, v points into
the fluid, so <uv> is negative near both walls of a channel whose velocity rises from each wall. Units are those of
the source file (wall units of that wall, or of the mean friction velocity for CH122_RT.WL5; see the README).
"""
import hashlib
import html
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "sources" / "kasagi"
NUMROW = re.compile(r"^\s*[-+]?\d*\.?\d+([DE][-+]?\d+)?([\t ]+[-+]?\d*\.?\d+([DE][-+]?\d+)?){2,}\s*$")
TERMS = ["P", "R", "PS", "PD", "TD", "VD", "D", "res"]
COMPS = ["uu", "vv", "ww", "uv"]
NAMES = {"prod": "P", "r_prod": "R", "p&s_corr": "PS", "p_strain": "PS", "p_diff": "PD", "pres_diff": "PD",
         "t_diff": "TD", "turb_diff": "TD", "v_diff": "VD", "visc_diff": "VD", "diss": "D", "residual": "res",
         "rediual": "res"}


def text(path):
    t = path.read_bytes().decode("latin-1").replace("\r\n", "\n").replace("\r", "\n")
    return html.unescape(re.sub(r"<(?=[a-zA-Z/!])[^>]*>", "", t))


def blocks(t):
    """[(heading lines before the block, column names, array)] of the numeric tables."""
    out, heads, cols, rows = [], [], [], []
    for line in t.split("\n") + [""]:
        if NUMROW.match(line):
            rows.append([float(v.replace("D", "E")) for v in line.split()])
            continue
        if rows:
            n = max(map(len, rows))
            out.append((heads, cols, np.array([r for r in rows if len(r) == n])))
            rows, heads = [], []
        if line.strip():
            heads.append(line.strip())
            if re.search(r"(^|\s)(y\+|y/delta)(\s|$)", line):
                cols = re.sub(r"R_\s+Prod", "R_Prod", line.lstrip("# ")).split()
    return out


def col(block, name):
    return block[2][:, [c.lower() for c in block[1]].index(name)]


def budget_table(block, n):
    out = {k: np.zeros(n) for k in TERMS}
    for j, c in enumerate(block[1]):
        if c.lower() in NAMES:
            out[NAMES[c.lower()]] = block[2][:, j]
    return out


def two_sided(code):
    """CH1221RT.WL1: every table twice, (a) in pressure-wall units from that wall, (b) suction."""
    B = blocks(text(SRC / code))
    means = [b for b in B if {"u_mean+", "u_rms+"} <= {c.lower() for c in b[1]}]
    shear = [b for b in B if "-uv+" in [c.lower() for c in b[1]]]
    buds = [b for b in B if "diss" in [c.lower() for c in b[1]] and "v_diff" in [c.lower() for c in b[1]]][:8]
    out = {}
    for side, (m, s) in enumerate(zip(means, shear)):
        wall = "pressure" if side == 0 else "suction"
        yp = col(m, "y+")
        half = yp.max() / 2
        d = dict(y_d=yp / half, yp=yp, U=col(m, "u_mean+"), uu=col(m, "u_rms+")**2, vv=col(m, "v_rms+")**2,
                 ww=col(m, "w_rms+")**2, uv=-col(s, "-uv+"))
        order = np.argsort(yp)
        d = {k: v[order] for k, v in d.items()}
        for i, c in enumerate(COMPS):
            b = buds[2 * i + side]
            row = np.argsort(b[2][:, 0])
            assert np.allclose(b[2][row, 0], yp[order], rtol=2e-3, atol=2e-2), (code, c, side)
            for k, v in budget_table(b, len(yp)).items():
                d[c + "_" + k] = v[row]
        out[wall] = d
    return out


def full_channel(code):
    """CH122_RT.WL5: one set of tables over the whole channel in units of the mean friction velocity."""
    B = blocks(text(SRC / code))
    mean = next(b for b in B if "u_mean+" in [c.lower() for c in b[1]])
    rms = next(b for b in B if "u_rms+" in [c.lower() for c in b[1]])
    shear = next(b for b in B if "uv+" in [c.lower() for c in b[1]])
    buds = [b for b in B if "diss" in [c.lower() for c in b[1]] and "v_diff" in [c.lower() for c in b[1]]][:4]
    yp = col(mean, "y+")
    half = yp.max() / 2
    out = {}
    for wall, dist in (("A", yp), ("B", yp.max() - yp)):
        order = np.argsort(dist)
        uv = col(shear, "uv+")[order]
        near = (dist[order] > 5) & (dist[order] < 30)
        sign = -1.0 if uv[near].mean() > 0 else 1.0
        d = dict(y_d=dist[order] / half, yp=dist[order], U=col(mean, "u_mean+")[order],
                 uu=col(rms, "u_rms+")[order]**2, vv=col(rms, "v_rms+")[order]**2,
                 ww=col(rms, "w_rms+")[order]**2, uv=sign * uv)
        for c, b in zip(COMPS, buds):
            for k, v in budget_table(b, len(yp)).items():
                d[c + "_" + k] = v[order]
        out[wall] = d
    # The budget tables are not in the units of the stress tables: budget / identity is one constant everywhere.
    ratios = []
    for d in out.values():
        band = (d["yp"] > 5) & (d["yp"] < 250)
        ratios += list((d["uu_P"] / (-2 * d["uv"] * np.gradient(d["U"], d["yp"])))[band])
    c_unit = float(np.median(ratios))
    print("  CH122_RT.WL5 budget tables / (-2uv dU/dy): median %.4f, 10th to 90th percentile %.4f to %.4f; "
          "budgets divided by the median" % (c_unit, np.percentile(ratios, 10), np.percentile(ratios, 90)))
    for d in out.values():
        for c in COMPS:
            for k in TERMS:
                d[c + "_" + k] = d[c + "_" + k] / c_unit
    return out


def plane(code):
    """CH12__PG.WL7, WL8: non-rotating channel, half channel, wall units."""
    B = blocks(text(SRC / code))
    mean = next(b for b in B if "u_mean" in [c.lower() for c in b[1]])
    rms = next(b for b in B if "u_rms" in [c.lower() for c in b[1]])
    shear = next(b for b in B if "-uv" in [c.lower() for c in b[1]])
    buds = [b for b in B if "diss" in [c.lower() for c in b[1]]][:4]
    d = dict(y_d=col(mean, "y/delta"), yp=col(mean, "y+"), U=col(mean, "u_mean"), uu=col(rms, "u_rms")**2,
             vv=col(rms, "v_rms")**2, ww=col(rms, "w_rms")**2, uv=-col(shear, "-uv"))
    for c, b in zip(COMPS, buds):
        for k, v in budget_table(b, len(d["yp"])).items():
            d[c + "_" + k] = v
    return {"wall": d}


def local_uv_budget(d):
    """The uv budget's sign is not always that of the wall's frame; fix it by its production, -vv dU/dy."""
    band = (d["y_d"] > 0.08) & (d["y_d"] < 0.35)
    flip = np.sum((d["uv_P"] * -d["vv"] * np.gradient(d["U"], d["yp"]))[band]) < 0
    if flip:
        for k in TERMS:
            d["uv_" + k] = -d["uv_" + k]
    return flip


def write(case, wall, d):
    keep = d["y_d"] <= 1.0 + 1e-6
    order = np.argsort(d["y_d"][keep])
    names = ["y_d", "yp", "U", "uu", "vv", "ww", "uv"] + [c + "_" + k for c in COMPS for k in TERMS]
    a = np.stack([np.asarray(d[n])[keep][order] for n in names], axis=1)
    path = HERE / ("%s_%s.csv" % (case, wall))
    np.savetxt(path, a, delimiter=",", header=",".join(names), comments="", fmt="%.6g")
    return {n: a[:, i] for i, n in enumerate(names)}


def checks(case, wall, d, omega_wall, flipped):
    """Identities the columns must satisfy, over 0.08 < y/delta < 0.35 (relative to the largest value there)."""
    y, yp = d["y_d"], d["yp"]
    band = (y > 0.08) & (y < 0.35)

    def off(a, ref):
        return np.abs(a - ref)[band].max() / np.abs(ref[band]).max()

    dU = np.gradient(d["U"], yp)
    scale = np.abs(d["uu_D"][band]).mean()
    res = max(np.abs(sum(d[c + "_" + k] for k in TERMS[:-1]))[band].max() for c in COMPS) / scale
    line = ("  %-4s %-9s y+ half %6.1f | sum of terms %.3f of dissipation | production uu %.3f, uv %.3f"
            % (case, wall, yp[-1], res, off(-2 * d["uv"] * dU, d["uu_P"]), off(-d["vv"] * dU, d["uv_P"])))
    if omega_wall:
        om = np.median(d["uu_R"][band] / (4 * d["uv"][band]))
        line += (" | Omega+ %+.5f from uu (flow conditions %+.5f) | rotation vv %.3f, uv %.3f"
                 % (om, abs(omega_wall) * np.sign(om), off(-4 * om * d["uv"], d["vv_R"]),
                    off(-2 * om * (d["uu"] - d["vv"]), d["uv_R"])))
    print(line + (" | uv budget sign reversed in the file" if flipped else ""))


if __name__ == "__main__":
    print("sources (sha256):")
    for code in ("CH1221RT.WL1", "CH122_RT.WL4", "CH122_RT.WL5", "CH12__PG.WL7", "CH12__PG.WL8"):
        print("  %-14s %s" % (code, hashlib.sha256((SRC / code).read_bytes()).hexdigest()))
    # CH122_RT.WL4 is not used: its -uv+ column is the same under both wall normalisations and does not match
    # the production in its own uu budget.
    B = blocks(text(SRC / "CH122_RT.WL4"))
    mean = [b for b in B if "u_rms+" in [c.lower() for c in b[1]]][0]                  # (b), u_tau_p
    shear = [b for b in B if "-uv+" in [c.lower() for c in b[1]]]
    bud = next(b for b in B if {"diss", "r_prod"} <= {c.lower() for c in b[1]})          # uu budget (a), u_tau_p
    order = np.argsort(col(mean, "y+"))
    yp, U, uv = col(mean, "y+")[order], col(mean, "u_mean+")[order], col(shear[0], "-uv+")[order]
    at = np.array([10.0, 20.0, 30.0])
    made = np.interp(at, yp, 2 * np.abs(uv) * np.gradient(U, yp))
    print("CH122_RT.WL4 rejected: -uv+ identical in (e) and (f): %s; 2|uv| dU/dy over the uu budget's production at "
          "y+ 10, 20, 30 from the pressure wall: %s"
          % (np.array_equal(col(shear[0], "-uv+"), col(shear[1], "-uv+")),
             " ".join("%.2f" % v for v in made / np.interp(at, bud[2][:, 0], col(bud, "prod")))))
    print("checks over 0.08 < y/delta < 0.35:")
    # (case, reader, code, Re_tau of the mean friction velocity, Ro_tau)
    for case, fn, code, ret, rot in (("WL1", two_sided, "CH1221RT.WL1", 150.0, 2.5),
                                     ("WL5", full_channel, "CH122_RT.WL5", 295.5, 2.5),
                                     ("WL7", plane, "CH12__PG.WL7", 150.479, 0.0),
                                     ("WL8", plane, "CH12__PG.WL8", 297.899, 0.0)):
        for wall, d in fn(code).items():
            flipped = local_uv_budget(d)
            if case == "WL5":                                   # walls named from the data: the weaker one is stable
                wall = "pressure" if d["vv"][d["y_d"] < 0.5].max() > 0.7 else "suction"
            data = write(case, wall, d)
            ratio = 1.0 if case == "WL5" else data["yp"][-1] / ret          # u_tau of this file's units / u_tau*
            checks(case, wall, data, 0.5 * rot / ret / ratio**2, flipped)   # Omega nu / u^2, Ro_tau = 2 Omega h/u_tau*
