"""HUNT #1 follow-up 2: Couette k-diffusion anomaly on tabulated Lee-Moser budgets at Re_tau 501 (data only).

Pre-registered in reports/turbmom_ops/discriminator/hunt_k_diffusion.md ("Follow-up 2").
(a) y+(P - eps): LM 100pi and 20pi against Pirozzoli-509's digitised excess_507.csv.
(b) r = q_GD/q_meas (= sigma_eff), q integrated from the centre (q(h) = 0), with q_meas from the tabulated
    turbulent + pressure transport and, separately, from the residual -(P - eps) (the route used on Pirozzoli).
    q_GD = -nu_t dk/dy, nu_t = |uv|/(dU/dy). Same construction as turbmom_hunt1_couette_ho2000.py.
Run: python validation/turbmom_hunt1_couette_lm501.py
"""
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
LM = ROOT / "data" / "couette_dns_lee_moser2018"
PIR = ROOT / "data" / "wall_budget_dns" / "couette_pirozzoli" / "excess_507.csv"
PIR_R = {0.6: 1.37, 0.7: 1.74, 0.8: 2.15, 0.9: 2.32, 0.95: 2.55}   # turbmom_hunt1_cou.log:32-36 (y/h 0.69 -> 0.7)
ST = (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95)
LINES = []


def out(s=""):
    print(s)
    LINES.append(s)


def cumint_from_centre(y, t):
    """q(y) = int_y^h t dy' with q(h) = 0; y ascending, last point extended flat to the centre."""
    seg = 0.5 * (t[1:] + t[:-1]) * np.diff(y)
    return np.concatenate([np.cumsum(seg[::-1])[::-1], [0.0]])


def case(box, stride=1):
    f = lambda kind: LM / f"LM_Couette_R0500_{box}_{kind}_prof.txt"
    m = np.loadtxt(f("mean"), comments="%")[::stride]
    fl = np.loadtxt(f("vel_fluc"), comments="%")[::stride]
    b = np.loadtxt(f("RSTE_k"), comments="%")[::stride]
    yh, yp, dU = m[:, 0], m[:, 1], m[:, 3]
    k, uv = fl[:, 8], fl[:, 5]
    P, Tt, Pt, E = b[:, 2], b[:, 3], b[:, 6], b[:, 7]
    ret = yp[-1] / yh[-1]
    yc = np.append(yp, ret)                               # extend to the centre
    def ext(a):
        return np.append(a, a[-1])
    q_tab = cumint_from_centre(yc, ext(Tt + Pt))[:-1]
    q_res = cumint_from_centre(yc, ext(-(P - E)))[:-1]
    nut = np.abs(uv) / dU
    q_gd = -nut * np.gradient(k, yp)
    return dict(yh=yh, yp=yp, P=P, E=E, q_tab=q_tab, q_res=q_res, q_gd=q_gd, k=k, ret=ret)


def main():
    out("HUNT #1 follow-up 2: Couette k-diffusion on Lee-Moser tabulated budgets, Re_tau 501")
    pir = np.loadtxt(PIR, delimiter=",", skiprows=1)
    for box in ("100PI", "020PI"):
        c = case(box)
        out(f"\nLM {box}: Re_tau {c['ret']:.1f}")
        out("(a) y+(P - eps): LM vs Pirozzoli-509 digitised (interpolated at the LM y+ of each station)")
        out(" y/h    y+     LM           Pirozzoli    ratio")
        for s in ST:
            yp = np.interp(s, c["yh"], c["yp"])
            lm = yp * np.interp(s, c["yh"], c["P"] - c["E"])
            pz = np.interp(yp * 509.0 / c["ret"], pir[:, 0], pir[:, 1])  # same y/h on Pirozzoli's grid
            out(f" {s:4.2f} {yp:6.1f}  {lm:+.4e}  {pz:+.4e}  {pz / lm if lm else float('nan'):6.2f}")
        out("(b) r = q_GD / q_meas (sigma_k = 1 needs r = 1), flux from the centre")
        out(" y/h    q_GD        q_tab       q_resid     r_tab  r_resid  Pirozzoli-509 r (digitised route)")
        for s in ST:
            g, qt, qr = (np.interp(s, c["yh"], c[x]) for x in ("q_gd", "q_tab", "q_res"))
            pr = PIR_R.get(s)
            out(f" {s:4.2f}  {g:+.3e}  {qt:+.3e}  {qr:+.3e}  {g / qt:5.2f}  {g / qr:5.2f}   "
                + (f"{pr:.2f}" if pr else "-"))
    out("\nResolution check (100PI, every second data point): r_tab at the same stations, change vs full grid")
    a, h = case("100PI"), case("100PI", 2)
    worst = 0.0
    for s in ST:
        r1 = np.interp(s, a["yh"], a["q_gd"]) / np.interp(s, a["yh"], a["q_tab"])
        r2 = np.interp(s, h["yh"], h["q_gd"]) / np.interp(s, h["yh"], h["q_tab"])
        worst = max(worst, abs(r2 / r1 - 1))
        out(f" {s:4.2f}  full {r1:5.2f}  stride-2 {r2:5.2f}  change {100 * (r2 / r1 - 1):+5.1f}%")
    out(f"max change {100 * worst:.1f}% (2% rule)")
    Path(__file__).with_suffix(".log").write_text("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
