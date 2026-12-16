"""D80 reading 2 (diagnostic, SCREEN-GRADE; never evidence): the k flux into the core, DNS against the pi-only closure.

    python validation/turbmom_d80_kflux_reading.py     # -> turbmom_d80_kflux_reading.log

Ledger assumption examined (closure of validation/turbmom_sketch_baumert.py): the turbulent + pressure flux of k is
gradient diffusion, F = -sigma* nu_t dk/dy with sigma* = 1.  From DNS alone (a priori, no solve): F_DNS = turbulent +
pressure flux of k (channel: tp-kbal plus the integral of p-diff from the wall; Couette: minus the integral of
Turbulent_Transport + Pressure_Transport from the wall), nu_t = -uv/(dU/dy), and sigma*_eff = F_DNS / (-nu_t dk/dy).
Also k+, eps+ and nu_t+ at the same points from the closure's own solution, to show which of k and eps is off.
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import komega, rans1d  # noqa: E402

PI = np.pi
ETA = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)


def load(f):
    return np.loadtxt([ln for ln in Path(f).read_text().splitlines() if ln.strip() and not ln.lstrip().startswith("%")])


def cumtrapz(f, y):
    return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(y))])


def channel(Re):
    d = ROOT / "data/channel_dns"
    pr = load(d / f"hoyas_jimenez_Re{Re}.prof"); kb = load(d / f"hoyas_jimenez_Re{Re}.bal.kbal")
    y, U = pr[:, 1], pr[:, 2]
    k = 0.5 * (pr[:, 3] ** 2 + pr[:, 4] ** 2 + pr[:, 5] ** 2)
    uv = pr[:, 10]
    yb = kb[:, 1]
    F = np.interp(y, yb, kb[:, 9] + cumtrapz(-kb[:, 6], yb) * 0.0)   # triple flux; pressure flux added below
    Fp = np.interp(y, yb, -cumtrapz(kb[:, 5], yb))                    # p-diff = -dFp/dy
    eps = -np.interp(y, yb, kb[:, 2])
    return dict(y=y, U=U, k=k, uv=uv, F=F + Fp, eps=eps, h=y[-1], geometry="channel", Re=float(Re))


def couette():
    d = ROOT / "data/couette_dns_lee_moser2018"
    m = load(d / "LM_Couette_R0500_100PI_mean_prof.txt"); f = load(d / "LM_Couette_R0500_100PI_vel_fluc_prof.txt")
    b = load(d / "LM_Couette_R0500_100PI_RSTE_k_prof.txt")
    y = m[:, 1]
    h = y[-1] / 2.0 if m[-1, 0] > 1.5 else y[-1]
    U = m[:, 2]; k = f[:, 8]; uv = f[:, 5]
    F = -cumtrapz(b[:, 3] + b[:, 6], b[:, 1])
    return dict(y=y, U=U, k=k, uv=uv, F=np.interp(y, b[:, 1], F), eps=np.abs(np.interp(y, b[:, 1], b[:, 7])), h=h,
                geometry="couette", Re=h)


def main():
    Lg = []

    def P(s=""):
        print(s, flush=True); Lg.append(s)

    komega.W06.clear()
    komega.W06.update(a=0.5, b=1.0 / PI**2, bs=1.0 / PI**2, s=1.0, ss=1.0, sd=0.0)
    P("D80 reading 2, DIAGNOSTIC, SCREEN-GRADE: never evidence.")
    P("sigma*_eff = DNS flux of k (turbulent + pressure) / (-nu_t dk/dy), nu_t = -uv/U' from DNS; the closure uses 1.")
    P("Columns 5-7: DNS / closure ratios of k, eps and nu_t at the same eta (closure solved on the n 1200 grid).")
    P("")
    for D in (channel(550), channel(2000), couette()):
        y, U, k, uv, F, eps, h = D["y"], D["U"], D["k"], D["uv"], D["F"], D["eps"], D["h"]
        dU = np.gradient(U, y); dk = np.gradient(k, y)
        nut = -uv / np.where(np.abs(dU) > 1e-12, dU, np.nan)
        s = komega.solve(D["geometry"], h, model="2006", yp=rans1d.grid(h, n=1200, yp_first=0.025))
        kc, wc = s["k"], s["w"]
        epc = kc * wc / PI**2
        P(f"## {D['geometry']} Re_tau {h:.0f}" + ("  (Couette: eta = y/h with h the half-gap; data Lee & Moser 2018)" if D["geometry"] == "couette" else
                                                  "  (data Hoyas & Jimenez)"))
        P("| eta | DNS flux of k (+) | -nu_t dk/dy (DNS) | sigma*_eff | k DNS/closure | eps DNS/closure | nu_t DNS/closure |")
        P("|---|---|---|---|---|---|---|")
        for e in ETA:
            yy = e * h
            fx = float(np.interp(yy, y, F)); g = float(np.interp(yy, y, -nut * dk))
            se = fx / g if abs(g) > 1e-9 else float("nan")
            P(f"| {e:.1f} | {fx:+.4f} | {g:+.4f} | {se:.2f} | {np.interp(yy, y, k) / np.interp(yy, s['yp'], kc):.2f} | "
              f"{np.interp(yy, y, eps) / np.interp(yy, s['yp'], epc):.2f} | "
              f"{np.interp(yy, y, nut) / np.interp(yy, s['yp'], kc / wc):.2f} |")
        P("")
    P("DIAGNOSTIC, SCREEN-GRADE: none of these numbers is evidence.")
    HERE.with_suffix(".log").write_text("\n".join(Lg) + "\n")


if __name__ == "__main__":
    main()
