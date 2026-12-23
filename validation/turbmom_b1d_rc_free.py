"""S-A-RC / SST-RC / SST-VRC on the free-shear similarity flows: is the factor exactly 1 (baseline_rc_free.md)?

The frozen free-shear source (b1d_free.py of 6b64fb3e) gives the discrete shear; nothing is solved, so no row is
opened: the profiles are manufactured.  PASS: the column's factor is exactly 1.0 at every node of every flow and model,
N is exactly 0 for arbitrary Da/Dt, and the control with normal strain added has N != 0."""
import importlib
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_rc  # noqa: E402

COMMIT = "6b64fb3e"


def contraction(a, dadt, e=0.0, dedt=0.0):
    """N = 2 W_ik S_jk DS_ij/Dt (no frame rotation) from matrices; e: a normal strain e, -e (the control)."""
    z = 0 * a
    matrix = lambda xx, xy, yx, yy: np.stack([np.stack([xx, xy], -1), np.stack([yx, yy], -1)], -2)
    S = matrix(z + e, a / 2, a / 2, z - e)
    W = matrix(z, a / 2, -a / 2, z)
    DS = matrix(z + dedt, dadt / 2, dadt / 2, z - dedt)
    return 2 * np.einsum("...ik,...jk,...ij->...", W, S, DS)


def main():
    rng = np.random.default_rng(1)
    with tempfile.TemporaryDirectory() as tmp:
        tar = subprocess.run(["git", "-C", str(ROOT), "archive", COMMIT, "src/turbmom"], check=True, capture_output=True)
        subprocess.run(["tar", "-x", "-C", tmp], input=tar.stdout, check=True)
        Path(f"{tmp}/src/turbmom").rename(f"{tmp}/src/turbmom_free")
        sys.path.insert(0, f"{tmp}/src")
        free = importlib.import_module("turbmom_free.b1d_free")
        print(f"free shear: the rotation/curvature factor on the shear of b1d_free.py at {COMMIT}, manufactured profiles")
        good = True
        for flow, (kind, m, r) in free.FLOWS.items():
            for model in b1d_rc.MODELS:
                layer = free.Layer(flow, model, 3.0, 200)
                x = layer.x
                if kind == "mixing":
                    f = r / (1 - r) + 0.5 * (1 + np.tanh(1.7 * x))
                else:
                    f = np.exp(-0.7 * x**2)
                S = np.abs(layer.central(f))                    # the source's strain rate and vorticity, both |f'|
                omega = 0.1 + np.exp(-x**2) if model == "sst" else None
                N = contraction(layer.central(f), rng.standard_normal(x.size))
                control = contraction(layer.central(f), rng.standard_normal(x.size), e=0.05, dedt=0.03)
                factor = b1d_rc.factor(model, S, S, N, omega)
                ok = bool(np.all(factor == 1.0) and np.all(N == 0.0) and np.any(control != 0.0))
                good &= ok
                print(f"{flow:11s} {model:4s} nodes {x.size} without shear {int(np.sum(S == 0))} "
                      f"max|factor - 1| {np.max(np.abs(factor - 1)):.1e} max|N| {np.max(np.abs(N)):.1e} "
                      f"control max|N| {np.max(np.abs(control)):.1e} {'PASS' if ok else 'FAIL'}")
    print("PASS" if good else "FAIL")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
