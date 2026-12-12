"""Audition 3 (screen-grade): where F(e_hat) acts, against the measured round-jet nu_t (HCG 1994 LDA fits, committed).
Model shape with the uniform base: nu_t/nu_t(r_half) = F(e_hat(xi))/F(e_hat(1)), e from the MEASURED profile with
S = 0.094 (HCG): round jet e = 2 S |f - xi p|/p, xi = eta/eta_half. Data: nu_t = -uv/(dU/deta) from the fits."""
import numpy as np
d = np.genfromtxt("../../../../../data/round_jet_hcg1994/profiles_lda.csv", delimiter=",", names=True)
eta, f, uv = d["eta"], d["U_Uc"], d["uv_Uc2"]
eh = np.interp(0.5, f[::-1], eta[::-1]); xi = eta / eh; S = 0.094
p = -np.gradient(f, xi)
nut = np.where(p > 1e-6, uv / np.maximum(p, 1e-12), np.nan)   # in units of Uc r_half
e = 2 * S * np.abs(f - xi * p) / np.maximum(p, 1e-12); ehat = e / np.sqrt(1 + e * e)
i1 = np.argmin(np.abs(xi - 1))
print(f"eta_half {eh:.4f}")
print(" xi    nu_t/nu_t(1) data   model a=4   a=6   a=12   (uniform base x F(e_hat); screen-grade)")
for x in (0.2, 0.3, 0.5, 0.7, 1.0, 1.3, 1.6, 1.9):
    j = np.argmin(np.abs(xi - x)); row = [f"{x:4.1f}  {nut[j]/nut[i1]:8.3f}          "]
    for a in (4, 6, 12):
        F = 1 / (1 + a * ehat); row.append(f"{F[j]/F[i1]:6.3f}")
    print("  ".join(row))
