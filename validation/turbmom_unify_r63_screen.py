"""Result 63, closed-form screen of the committed rule (run before the rule was committed; one candidate only).

With nu_t uniform in a front-owned region the similarity profiles are known in closed form (plane jet sech^2,
plane / round wake Gaussian, round jet (1 + (sqrt2 - 1) xi^2)^-2). The rule's amplitude nu_R = <l sqrt|tau|>_Omega
(Result 61's local length; geometric W in lambda_E; production-site tau_o and r*; volume mean over the stress
region, r dr in axisymmetric flows) is evaluated on them and S solved from S = K nu_R. Truncation of the profile at
the virtual front is ignored (f there is below 0.01).

    .venv/bin/python -I validation/turbmom_unify_r63_screen.py  -> stdout (= .log), a few seconds
"""
import numpy as np
from scipy.optimize import brentq

KAPPA, P, Q, BETA = 0.401, 0.639, 0.352, 0.3906038890506286
A_RJ = np.sqrt(2.0) - 1.0
AL = np.arccosh(np.sqrt(2.0))                         # sech^2(AL) = 1/2


def shape(kind, xi):
    """f, stress shape w, K = S/nu_hat, f', v_E(S, x01) for the uniform-nu similarity solution."""
    if kind == "plane_jet":
        f = 1 / np.cosh(AL * xi) ** 2; F = np.tanh(AL * xi) / AL
        return f, F * f / 2, 4 * AL**2, -2 * AL * f * np.tanh(AL * xi), lambda S, x: S * np.interp(x, xi, F) / 2
    if kind == "round_jet":
        f = 1 / (1 + A_RJ * xi**2) ** 2; G = xi**2 / (2 * (1 + A_RJ * xi**2))
        return f, G * f / xi, 8 * A_RJ, -4 * A_RJ * xi / (1 + A_RJ * xi**2) ** 3, lambda S, x: S * np.interp(x, xi, G) / x
    f = np.exp(-np.log(2) * xi**2)
    return f, xi * f, 2 * np.log(2), -2 * np.log(2) * xi * f, lambda S, x: S * x


if __name__ == "__main__":
    print("Result 63 screen: uniform nu_t = <l sqrt|tau|> over the front-owned stress region, closed-form profiles")
    print(f"{'flow':11s} {'S':>7s} {'nu_R/(Uc y12)':>13s} {'x01':>5s} {'lamE/x01':>8s} {'r*':>5s} {'nu_R/(u_m y12)':>14s}")
    res = {}
    for kind in ("plane_jet", "round_jet", "plane_wake", "round_wake"):
        xi = np.linspace(1e-6, 8, 80001); f, w, K, fp, vE = shape(kind, xi)
        axi = kind in ("round_jet", "round_wake"); wgt = xi if axi else np.ones_like(xi)
        x01 = xi[np.argmax(f < 0.01)]; ins = xi < x01
        ks = int(np.argmax(wgt * w * np.abs(fp) * ins)); w_o, rs = w[ks], xi[ks]; wmax = w[ins].max()

        def nu_R(S):
            um = np.sqrt(S * wmax); lamE = BETA * vE(S, x01) * x01 / um; Yv = x01 + lamE
            om = (Yv + xi) / (2 * Yv); curv = (xi / rs) ** Q if axi else 1.0
            nl = KAPPA * curv * (Yv - xi) * np.minimum((w / w_o) ** P, om) * np.sqrt(S * w)
            return np.trapezoid((nl * wgt)[ins], xi[ins]) / np.trapezoid(wgt[ins], xi[ins]), lamE
        S = brentq(lambda s: s - K * nu_R(s)[0], 1e-4, 5.0)
        nu, lamE = nu_R(S); res[kind] = S
        print(f"{kind:11s} {S:7.4f} {nu:13.5f} {x01:5.2f} {lamE/x01:8.3f} {(rs if axi else np.nan):5.2f} {nu/np.sqrt(S*wmax):14.3f}")
    print(f"wake/plane jet {res['plane_wake']/res['plane_jet']:.3f}  round/plane jet {res['round_jet']/res['plane_jet']:.3f}"
          f"  round/plane wake {res['round_wake']/res['plane_wake']:.3f}")
