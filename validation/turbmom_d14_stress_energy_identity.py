"""Derivation D14 (reports/turbmom_derivations.md).  Identity: if stress = a1 k, then with P = stress x shear,
    C_mu = nu_t eps / k^2 = a1^2 / (P/eps).
Check with the measured integral quantities of Result 64 (table 2, central values) and Rodi's algebraic-stress
function C_mu = (2/3)(1-g)(c1-1+g x)/(c1-1+x)^2, x = P/eps, c1 1.8, g 0.6.  Numbers typed from R64.md."""
import numpy as np
R64 = {  # flow: (P/eps integral, C_mu proxy = M/(L_eps/L), L_eps/L, M = nu_t/(sqrt(k) L))
    "round wake, disk": (0.107, 0.56, 0.673, 0.376),
    "round wake, DNS": (0.285, 0.36, 0.749, 0.271),
    "plane wake": (0.675, 0.15, 1.29, 0.189),
    "plane jet": (0.795, 0.071, 1.625, 0.116),
    "round jet": (0.74, 0.087, 1.40, 0.121),
}
if __name__ == "__main__":
    c1, g = 1.8, 0.6
    print("flow                 P/eps   C_mu meas   Rodi ASM   a1 = sqrt(C_mu P/eps)   L_eps/L")
    a = []
    for nm, (x, cm, le, M) in R64.items():
        rodi = (2 / 3) * (1 - g) * (c1 - 1 + g * x) / (c1 - 1 + x) ** 2
        a1 = np.sqrt(cm * x); a.append(a1)
        print(f"{nm:20s} {x:5.3f}    {cm:5.3f}      {rodi:5.3f}        {a1:5.3f}              {le:5.3f}")
    cms = [v[1] for v in R64.values()]; les = [v[2] for v in R64.values()]; Ms = [v[3] for v in R64.values()]
    print(f"\nspread (max/min):  C_mu {max(cms)/min(cms):.1f}   nu_t/(sqrt(k) L) {max(Ms)/min(Ms):.2f}   "
          f"L_eps/L {max(les)/min(les):.2f}   a1 {max(a)/min(a):.2f}")
    print("wall flows for comparison (D5, D6, D9): a1 0.22-0.29 (channel, pipe, boundary layer), 0.18-0.20 (Couette)")
