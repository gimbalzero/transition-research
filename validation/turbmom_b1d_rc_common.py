"""Shared by the S-A-RC / SST-RC checks (reports/turbmom_ops/b1d/baseline_rc.md): the verification cases, the guard
that none of them is a row, and the published tensor formula evaluated with matrices (not the solver's closed form)."""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

CASES = {
    "rotating_channel": dict(flow="rotating_channel", Re_b=20000, Ro=1.0, utau=0.05),
    "rotating_channel_low": dict(flow="rotating_channel", Re_b=10000, Ro=0.3, utau=0.055),
    "rotating_pipe": dict(flow="rotating_pipe", Re_b=50000, N=0.7, utau=0.05),
    "rotating_pipe_high": dict(flow="rotating_pipe", Re_b=20000, N=2.5, utau=0.05),
    "curved_channel": dict(flow="curved_channel", Re_b=30000, R=5.0, utau=0.055),
    "curved_channel_weak": dict(flow="curved_channel", Re_b=15000, R=8.0, utau=0.055),
    "published": dict(flow="rotating_channel", Re_b=2900, Ro=0.5, utau=0.06),
}


def assert_not_a_row(case):
    """refuse a case within 2 % of a frozen row's inputs in every number."""
    frozen = json.loads((ROOT / "reports/turbmom_ops/b1d/frozen_inputs.json").read_text())["wall"]
    mine = {("r_c_over_H" if k == "R" else k): v for k, v in case.items() if k not in ("flow", "utau")}
    for row in frozen:
        if row["flow"] != case["flow"]:
            continue
        other = row["inputs"]
        if set(other) != set(mine):
            raise SystemExit(f"cannot compare {case} with the frozen row {row}")
        if all(abs(mine[k] - other[k]) <= 0.02 * abs(other[k]) for k in mine):
            raise SystemExit(f"{case} is a row: refused")


for _c in CASES.values():
    assert_not_a_row(_c)

J = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])          # matrix of e_z x


def tensors(shape, dtype, grad, turn, Om):
    """S, w (with the frame term) and N from the published definitions.  grad: {(i, j): du_i/dx_j} in the local basis;
    turn: rate at which that basis turns about e_z along the path (u_theta / r); Om: frame rotation about e_z."""
    L = np.zeros(shape + (3, 3), dtype)
    for (i, j), v in grad.items():
        L[..., i, j] = v
    Lt = np.swapaxes(L, -1, -2)
    S = 0.5 * (L + Lt)
    w = 0.5 * (L - Lt) + Om * J                        # eps_mji Om_m is J_ij Om for a rotation about e_z
    path = turn[..., None, None] * (J @ S - S @ J)
    frame = (Om * J) @ S - S @ (Om * J)                # (eps_imn S_jn + eps_jmn S_in) Om_m
    N = 2 * np.einsum("...ik,...jk,...ij->...", w, S, path + frame)
    return np.sum(S * S, axis=(-1, -2)) * 2, np.sum(w * w, axis=(-1, -2)) * 2, N


def fr1_tensor(model, S2, w2, N, om=None):
    """f_r1 from S^2, w^2 and N (complex-step safe)."""
    c1, c2, c3 = dict(sa=(1.0, 12.0, 1.0), sst=(1.0, 2.0, 1.0))[model]
    S, w = np.sqrt(S2), np.sqrt(w2)
    tot = S + w
    good = np.real(tot) > 0
    rr = np.where(good, 2 * S / np.where(good, tot, 1.0), 1.0)
    if model == "sa":
        D2 = 0.5 * (S2 + w2)
        ok = np.real(D2) > 0
        arg = np.where(ok, N / np.where(ok, D2, 1.0) ** 2, 0.0)
    else:
        D2 = np.where(np.real(S2) >= np.real(0.09 * om**2), S2, 0.09 * om**2)
        ok = np.real(w) > 0
        safe = np.where(ok, D2, 1.0)
        arg = np.where(ok, N / np.where(ok, w, 1.0) / safe / np.sqrt(safe), 0.0)
    f = (1 + c1) * rr * (1 - c3 * np.arctan(c2 * arg)) - c1
    if model == "sst":
        f = np.where(np.real(f) > 1.25, 1.25, np.where(np.real(f) < 0.0, 0.0, f))
    return f
