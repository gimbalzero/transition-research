"""Evaluate the Hussein, Capp & George (1994) LDA/hot-wire curve fits (tables 4-5) on a grid of eta = r/(x-x0).
All quantities are normalised by the local centreline velocity Uc. Writes profiles_lda.csv and profiles_shw.csv."""
import numpy as np
from pathlib import Path
EVEN = {  # C0, C2, C4, C6, A   (p = [C0 + C2 eta^2 + C4 eta^4 + C6 eta^6] exp(-A eta^2))
 "L": {"U": (1.0, 12.12, 2815, 0, 111), "uu": (7.648e-2, 17.29, -484.5, 5.864e4, 156),
       "vv": (4.723e-2, 2.222, 0.5174, 0, 79), "ww": (4.900e-2, 2.316, 0.5745, 0, 73)},
 "HW": {"U": (1.0, -1.925, 0, 0, 63), "uu": (7.778e-2, 27.9, -2020, 4.30e5, 257),
        "vv": (5.457e-2, 0.355, -42.98, 0, 89), "ww": (5.78e-2, -1.71, 0.273, 0, 42)}}
ODD = {"L": {"uv": (0.55, -29.62, 1282, -1.898e4, 78)}, "HW": {"uv": (0.4375, -39.31, 155, 1.342e4, 90)}}

def ev(c, e):
    return (c[0] + c[1]*e**2 + c[2]*e**4 + c[3]*e**6) * np.exp(-c[4]*e**2)
def od(c, e):
    return (c[0]*e + c[1]*e**3 + c[2]*e**5 + c[3]*e**7) * np.exp(-c[4]*e**2)

eta = np.round(np.arange(0, 0.2501, 0.005), 4)
here = Path(__file__).parent
for probe, name in (("L", "lda"), ("HW", "shw")):
    U = ev(EVEN[probe]["U"], eta); uv = od(ODD[probe]["uv"], eta)
    k = 0.5*(ev(EVEN[probe]["uu"], eta) + ev(EVEN[probe]["vv"], eta) + ev(EVEN[probe]["ww"], eta))
    dU = np.gradient(U, eta)
    with np.errstate(divide="ignore", invalid="ignore"):
        nut = np.where(eta > 0.01, -uv/dU, np.nan)   # nu_t / (Uc (x - x0))
    hdr = "eta,U_Uc,uv_Uc2,uu_Uc2,vv_Uc2,ww_Uc2,k_Uc2,nut_over_Uc_x"
    rows = np.column_stack([eta, U, uv, ev(EVEN[probe]["uu"], eta), ev(EVEN[probe]["vv"], eta), ev(EVEN[probe]["ww"], eta), k, nut])
    np.savetxt(here / f"profiles_{name}.csv", rows, delimiter=",", header=hdr, comments="", fmt="%.6g")
    eh = eta[np.argmin(abs(U - 0.5))]
    print(name, "half-width eta ~", eh, " peak uv", uv.max().round(4), "at", eta[uv.argmax()], " nut(eta<0.1) mean", np.nanmean(nut[(eta > 0.02) & (eta < 0.1)]).round(4))
