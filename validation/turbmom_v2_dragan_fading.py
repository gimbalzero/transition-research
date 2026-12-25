"""Dragan's fading rates (ideas/round_3/dragan/predictions.md): the Kolmogorov constant each gives in isotropic EDQNM,
and what B1 does when a mean shear or a turning is added. Paper check; no flow data, no solve of a flow."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "reports/turbmom_ops/first_principles"))
from fp28_edqnm_iso import flux_constant  # noqa: E402

K36 = flux_constant(0.36)[0] ** (-2 / 3)
print(f"check: K(0.36) = {K36:.3f} (fp28.log: 1.397)")
K = lambda lam: K36 * (lam / 0.36) ** (2 / 3)


def show(name, lam):
    print(f"  {name:52s} lambda {lam:.4f}   K {K(lam):.2f}")


print("A: lambda = mu / (int_0^k p^2 E)^0.5")
a1 = np.sqrt(2 / 15)
show("A1 root mean square, e-fold (as written)", a1)
show("A1 mean modulus instead of root mean square", a1 * np.sqrt(2 / np.pi))
show("A1 doubling instead of e-fold", a1 / np.log(2))
g = lambda w: (w - 1 + np.exp(-w)) / w**2 if w > 1e-4 else 0.5 - w / 6
I = quad(lambda u: u ** (1 / 3) * g(u ** (2 / 3)), 0, 1)[0]
show("A2 neighbours fade at their own rate", np.sqrt(16 / 45 * I))
full = flux_constant(a1)[0] ** (-2 / 3)
print(f"  direct flux integral at A1's lambda: K {full:.3f}")
for c in (0.5, 2.0):
    show(f"A1 with the cut at {c} k", a1 * c ** (2 / 3))


def gradients(n, seed):
    """Gaussian isotropic traceless velocity gradients with <S:S> = 1 (and <W:W> = 1)."""
    rng = np.random.default_rng(seed)
    d = np.eye(3)
    C = (4 * np.einsum("ik,jl->ijkl", d, d) - np.einsum("ij,kl->ijkl", d, d)
         - np.einsum("il,jk->ijkl", d, d)) * 2 / 30
    w, v = np.linalg.eigh(C.reshape(9, 9))
    M = v * np.sqrt(np.clip(w, 0, None))
    return (rng.standard_normal((n, 9)) @ M.T).reshape(n, 3, 3)


a = gradients(400000, 1)
S = 0.5 * (a + a.transpose(0, 2, 1))
print(f"sample check: <S:S> {np.mean((S**2).sum((1, 2))):.3f} (1), <S11^2> {np.mean(S[:, 0, 0]**2):.4f} "
      f"({2/15:.4f}), largest trace {np.abs(np.trace(a, axis1=1, axis2=2)).max():.1e}")


def rates(mean):
    r = np.maximum(np.linalg.eigvals(a + mean).real.max(1), 0)
    return r.mean(), np.sqrt((r**2).mean())


b_mean, b_rms = rates(np.zeros((3, 3)))
print("B1: lambda = largest real eigenvalue of the neighbours' gradient")
show("B1 mean (as written)", b_mean)
show("B1 root mean square", b_rms)
print("B1 with a mean flow added, in units of the neighbours' (S:S)^0.5; rate over the rate without")
for x in (0.5, 1.0, 2.0, 4.0):
    shear = np.array([[0, x, 0], [0, 0, 0], [0, 0, 0]])
    turn = np.array([[0, -x, 0], [x, 0, 0], [0, 0, 0]])
    print(f"  {x:3.1f}: plain shear dU/dy {rates(shear)[0] / b_mean:.3f}   turning rate {rates(turn)[0] / b_mean:.3f}")
