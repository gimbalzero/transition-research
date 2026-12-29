"""How strong must a uniform random ride be before the pair closure visibly fails?  A hand estimate, no closure is run (../exam_22.md, section 3).
Pairs count a ride as forgetting: each of the three memories gets f(x) = J1(2x)/x, x = k w tau, w^2 = u'^2 + V^2 (Kraichnan's constant random ride).
Share of the exchange kept at time t:  r = int_0^t f^3(k w(V) tau) dtau / int_0^t f^3(k w(0) tau) dtau, equal sides k.
Energy: ln E falls by viscosity and by what the exchange adds; that added part, taken from pairs and linear motion without a ride (endless_box.md 8b), is multiplied by r.
Assumed: equal-sided trios of one size, u' constant over a memory, only the size of the exchange changes and not its shape."""
import numpy as np
from scipy.special import j1

t = np.array([0, 0.4, 0.8, 1.2, 1.6])
pairs, linear = np.array([1, 0.7416, 0.5163, 0.3620, 0.2634]), np.array([1, 0.7738, 0.6133, 0.4958, 0.4075])
extra = np.diff(np.log(linear / pairs))


def kept(V, u2, tt, k):
    tau = np.linspace(1e-9, tt, 4001)
    I = [np.trapezoid(np.divide(j1(2 * k * w * tau), k * w * tau) ** 3, tau) for w in (np.sqrt(u2 + V * V), np.sqrt(u2))]
    return I[0] / I[1]


mid, u2 = (t[1:] + t[:-1]) / 2, np.sqrt(pairs[1:] * pairs[:-1])
print("ratio of energy with ride to energy without, pair closure (exact answer: 1), at t = .4 .8 1.2 1.6")
for k in (2.0, 3.0, 5.0):
    for V in (0.5, 1.0, 2.0, 3.0):
        r = np.array([kept(V, b, a, k) for a, b in zip(mid, u2)])
        print(f"k {k:.0f}  V {V:.1f}  exchange kept " + " ".join(f"{x:.2f}" for x in r) + "   ratio " + " ".join(f"{x:.3f}" for x in np.exp(np.cumsum((1 - r) * extra))))
