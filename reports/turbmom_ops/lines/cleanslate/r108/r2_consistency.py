"""R108 R2: the consistency measure E_noise on the committed data. Screen-grade. Writes r2_consistency.json.

Hills (29 Xiao cases, clusters CREST / MAIN, cluster bootstrap over alpha x L_x groups): per case and region
E_noise at s = 1 (base), the ratio s=2/s=1 on the cells both scored, every other y point, cell heights 0.1/0.2/0.3 H,
the cancellation ratio C and the coverage. Coleman B and C: the same with cell heights delta/7.5, /5, /3.3, the
committed Omega_z against V,x - U,y (rms difference / rms Omega per region; also printed for the opposite sign
convention, the smaller being read as the file's convention), and the upstream control (x < -2.5)
against the bubble (recirc + shear).
Frozen predictions (R108 section 4): truncation -> ratio 3-4; data inconsistency -> ratio 1 +- 0.3; rival L ->
Omega difference beyond the R1 truncation level; control -> E_noise(upstream x < -2.5) <= E_noise(bubble).
No stop rule.
"""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as CM  # noqa: E402
import coleman_columns as CC  # noqa: E402

sys.path.insert(0, os.path.join(CM.DATA, "periodic_hills_parameterized_xiao2020"))
import read_phx  # noqa: E402

NU_H = 1 / read_phx.RE


def key(r):
    return (r["j"], round(r["y1"], 9), round(r["y2"], 9))


def e_on(rows, keys, reg):
    sel = [r for r in rows if r["reg"] == reg and key(r) in keys and r["ok"]]
    if len(sel) < 5:
        return np.nan
    Is = np.array([r["Is"] for r in sel]); Iv = np.array([r["Iv"] for r in sel])
    return float(np.sqrt(np.mean((Is - Iv) ** 2)) / np.sqrt(np.mean(Is ** 2)))


def ratio_s(rows1, rows2, reg):
    k1 = {key(r) for r in rows1 if r["ok"]}
    k2 = {key(r) for r in rows2 if r["ok"]}
    common = k1 & k2
    e1, e2 = e_on(rows1, common, reg), e_on(rows2, common, reg)
    return e2 / e1 if np.isfinite(e1) and np.isfinite(e2) and e1 > 0 else np.nan


def hills():
    out = {}
    for name in read_phx.cases():
        cols = read_phx.case(name)["columns"]
        rec = {}
        P1 = CM.prepare(cols, 1, 1)
        rows = {h: CM.evaluate(P1, CM.hill_cells(P1, 1, h), NU_H, 1) for h in (0.1, 0.2, 0.3)}
        P2 = CM.prepare(cols, 2, 1)
        rows_s2 = CM.evaluate(P2, CM.hill_cells(P2, 2, 0.2), NU_H, 2)
        Py = CM.prepare(cols, 1, 2)
        rows_y = CM.evaluate(Py, CM.hill_cells(Py, 1, 0.2), NU_H, 1)
        for reg in ("shear", "recirc"):
            st = CM.region_stats(rows[0.2], reg)
            sty = CM.region_stats(rows_y, reg)
            if st is None:
                continue
            rec[reg] = dict(E=st["E"], C=st["C"], coverage=st["coverage"], n=st["n"],
                            ratio_s=ratio_s(rows[0.2], rows_s2, reg),
                            E_y=sty["E"] if sty else np.nan,
                            E_h01=(CM.region_stats(rows[0.1], reg) or {}).get("E", np.nan),
                            E_h03=(CM.region_stats(rows[0.3], reg) or {}).get("E", np.nan))
        out[name] = rec
    return out


def coleman(case):
    cols, nu, (xcf, cf, d995) = CC.load(case)
    out = {}
    P1 = CM.prepare(cols, 1, 1)
    res = {}
    for frac in (7.5, 5, 3.3):
        cells, (xsep, xre) = CM.coleman_cells(P1, 1, frac, xcf, cf, d995)
        res[frac] = CM.evaluate(P1, cells, nu, 1)
    P2 = CM.prepare(cols, 2, 1)
    c2, _ = CM.coleman_cells(P2, 2, 5, xcf, cf, d995)
    rows_s2 = CM.evaluate(P2, c2, nu, 2)
    Py = CM.prepare(cols, 1, 2)
    cy, _ = CM.coleman_cells(Py, 1, 5, xcf, cf, d995)
    rows_y = CM.evaluate(Py, cy, nu, 1)
    base = res[5]
    for reg in ("upstream", "recirc", "shear", "recovery"):
        st = CM.region_stats(base, reg)
        if st is None:
            continue
        # Omega check on the cell-centre column points inside the region's cells
        d_om, om = [], []
        for r in base:
            if r["reg"] != reg:
                continue
            c = P1[r["j"] + 1]
            m = (c["y"] >= r["y1"]) & (c["y"] <= r["y2"]) & np.isfinite(c["Om"])
            d_om.append(cols[r["j"] + 1]["Omega_z"][::1][m] - c["Om"][m]); om.append(c["Om"][m])
        d_om, om = np.concatenate(d_om), np.concatenate(om)
        out[reg] = dict(E=st["E"], C=st["C"], coverage=st["coverage"], n=st["n"], ratio_s=ratio_s(base, rows_s2, reg),
                        E_y=(CM.region_stats(rows_y, reg) or {}).get("E", np.nan),
                        E_h75=(CM.region_stats(res[7.5], reg) or {}).get("E", np.nan),
                        E_h33=(CM.region_stats(res[3.3], reg) or {}).get("E", np.nan),
                        omega_check=float(np.sqrt(np.mean(d_om ** 2)) / np.sqrt(np.mean(om ** 2))),
                        omega_check_flipped=float(np.sqrt(np.mean((d_om + 2 * om) ** 2)) / np.sqrt(np.mean(om ** 2))))
    up = CM.region_stats(base, "upstream", select=lambda r: r["xc"] < -2.5)
    bub = [r for r in base if r["reg"] in ("recirc", "shear")]
    for r in bub:
        r["reg"] = "bubble"
    bb = CM.region_stats(bub, "bubble")
    out["control"] = dict(E_upstream_xlt_m2p5=up["E"] if up else np.nan, E_bubble=bb["E"] if bb else np.nan)
    out["x_sep_reat"] = [float(xsep), float(xre)]
    return out


def main():
    sys.path.insert(0, os.path.join(HERE, os.pardir, "sketches"))
    import cs_data as cd
    print(cd.header())
    print("# R108 R2: consistency measure E_noise (stress route against mean-vorticity route) on the committed data")
    H = hills()
    cl = CM.hill_clusters(list(H))
    for cname, names in cl.items():
        for reg in ("shear", "recirc"):
            byg = {}
            for n in names:
                if reg in H[n] and np.isfinite(H[n][reg]["E"]):
                    byg.setdefault(CM.hill_group(n), []).append(H[n][reg]["E"])
            med, lo, hi = CM.bootstrap_median(byg)
            g = lambda k: float(np.nanmedian([H[n][reg][k] for n in names if reg in H[n]])) if any(reg in H[n] for n in names) else np.nan
            print(f"hills {cname} {reg}: cases {sum(len(v) for v in byg.values())}, groups {len(byg)}; E_noise median {med:.3f} "
                  f"[95% {lo:.3f}, {hi:.3f}]; ratio s2/s1 {g('ratio_s'):.2f}; E(ystep 2) {g('E_y'):.3f}; "
                  f"E(h 0.1/0.2/0.3) {g('E_h01'):.3f}/{med:.3f}/{g('E_h03'):.3f}; C {g('C'):.1f}; coverage {g('coverage'):.2f}")
    Cres = {c: coleman(c) for c in ("B", "C")}
    for c, rr in Cres.items():
        print(f"Coleman {c}: x_sep, x_reat {rr['x_sep_reat']}")
        for reg in ("upstream", "recirc", "shear", "recovery"):
            if reg in rr:
                q = rr[reg]
                print(f"  {reg}: E_noise {q['E']:.3f}; ratio s2/s1 {q['ratio_s']:.2f}; E(ystep 2) {q['E_y']:.3f}; "
                      f"E(delta/7.5, /5, /3.3) {q['E_h75']:.3f}/{q['E']:.3f}/{q['E_h33']:.3f}; C {q['C']:.1f}; "
                      f"coverage {q['coverage']:.2f}; Omega check {q['omega_check']:.4f} "
                      f"(if the file's sign convention were -(V,x - U,y): {q['omega_check_flipped']:.4f}; the smaller is "
                      f"read as the convention)")
        ctl = rr["control"]
        print(f"  control: E_noise upstream x<-2.5 {ctl['E_upstream_xlt_m2p5']:.3f} vs bubble {ctl['E_bubble']:.3f} -> "
              + ("as expected" if ctl['E_upstream_xlt_m2p5'] <= ctl['E_bubble'] else "FLAGGED (method artefact)"))
    with open(os.path.join(HERE, "r2_consistency.json"), "w") as fh:
        json.dump(dict(hills=H, coleman=Cres), fh, indent=1, default=float)


if __name__ == "__main__":
    main()
