#!/usr/bin/env python3
"""Runs of the second form-1c program (reports/turbmom_ops/push/second-program/agreement.md).

  python tools/v2_second_channel.py CASE STEP BORDER END FOLDER [option ...]     CASE: S (stirred), N (not stirred), D (Re_tau 60, energy 1, not stirred), B (big, strong start)
  options: birthcut (births as the projector above the border, as the first program has it), nocap, noexchange, wide (six more functions of each type per wave), threads=4

Writes FOLDER/<name>.csv after every step and its state for a resume (never committed: it holds the mean flow).  Prints energy, <uv>'s largest size,
lowest average, conditions of the caps, energy budget; no friction, bulk velocity or profile."""
import json
import os
import sys
import time

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path[:0] = [os.path.join(ROOT, "src"), os.path.join(ROOT, "tools")]
import numpy as np
from b1d_row_guard import RowGuard

from turbmom.v2_second_form1c import Channel, March, wall_poly, poly

CASES = {"S": dict(Re_tau=20, K=2, N=12, E=60.0, q=2.5), "N": dict(Re_tau=20, K=2, N=12, E=60.0, q=0.0),
         "D": dict(Re_tau=60, K=2, N=12, E=1.0, q=0.0), "B": dict(Re_tau=150, K=7, N=28, E=6.0, q=0.0)}


def stirring(ch, q):
    """definitions Q6: four given fields per wave, projected on the span"""
    out = []
    y, one = ch.y, np.ones_like(ch.y)
    for s in (0, 1):
        g = wall_poly(1 - s, 2)                    # (1-y^2)^2 times y in block 0 (v odd), times 1 in block 1
        e = wall_poly(s, 1)
        Q = np.zeros((len(ch.k), ch.n, ch.n), complex)
        for m, (kx, kz) in enumerate(ch.k):
            k2 = kx * kx + kz * kz
            g0, g1, e0 = poly(g, y), poly(g, y, 1), poly(e, y)
            for f in (np.array([1j * kx * g1 / k2, g0, 1j * kz * g1 / k2]), np.array([-1j * kz * e0, 0 * one, 1j * kx * e0]) / np.sqrt(k2)):
                c = np.einsum("iya,y,iy->a", ch.e[s][m].conj(), ch.wy, f)
                Q[m] += q * np.outer(c, c.conj())
        out.append(Q)
    return out


def main():
    case, dt, border, end, folder, *opts = sys.argv[1:]
    dt, border, end, c = float(dt), float(border), float(end), CASES[case]
    threads = next((int(o[8:]) for o in opts if o.startswith("threads=")), 1)
    more = 3 if "wide" in opts else 0
    name = "_".join([case, f"dt{dt:g}", f"b{border:g}"] + [o for o in opts if not o.startswith("threads")])
    os.makedirs(folder, exist_ok=True)
    csv, state = (os.path.join(folder, name + x) for x in (".csv", ".state"))
    nv = c["N"] // 2 + more
    ch = Channel(c["Re_tau"], np.pi, np.pi / 2, c["K"], c["K"], nv, nv + 1, threads=threads)
    U0 = ch.phi.T @ (ch.wy * 16 * (1 - ch.y**8))
    R = ch.stirred(U0, 5.0)[0]
    R = [r * c["E"] / ch.energy(R) for r in R]
    m = March(ch, U0, R, dt, 1.5, border=border, force=stirring(ch, c["q"]), exchange="noexchange" not in opts, use_cap="nocap" not in opts, birth_cut="birthcut" in opts)
    at = np.polynomial.legendre.leggauss(2 * c["N"] if case != "B" else 48)[0]
    V = np.polynomial.legendre.legvander(ch.y, len(ch.y) - 1)
    to = np.polynomial.legendre.legvander(at, len(ch.y) - 1) @ np.linalg.inv(V)
    kinetic = lambda: 0.5 * float(m.U @ m.U) + ch.energy(m.R)
    waves = lambda: [0.5 * float(ch.w[a] * sum(np.trace(r[a]).real for r in m.R)) for a in range(len(ch.k))]
    booked = dict(change=0.0, work=0.0, start=kinetic())
    if os.environ.get("RESUME") and os.path.exists(state) and os.path.exists(state + ".json"):
        m.load(state)
        with open(state + ".json") as f:
            booked = json.load(f)
        with open(csv) as f:
            lines = f.readlines()
        with open(csv, "w") as f:
            f.writelines([ln for ln in lines if ln[0] == "t" or float(ln.split(",")[0]) < m.t + dt / 2])
        print(f"resumed from t = {m.t:.4f}", flush=True)
    else:
        with open(csv, "w") as f:
            f.write("t,energy,largest_uv,lowest_over_largest,budget_miss_over_work,cap_miss,caps_without_certificate,most_cut," + ",".join(f"E{i}{j}" for i, j in ch.ij) + "\n")

    def note():
        miss = (kinetic() - booked["start"] - booked["change"]) / booked["work"] if booked["work"] else 0.0
        row = [m.t, ch.energy(m.R), np.abs(to @ ch.uv(m.R)).max(), m.lowest(), miss, m.worst, m.warn, m.cuts] + waves()
        with open(csv, "a") as f:
            f.write(",".join(f"{x:.10g}" for x in row) + "\n")
        return row
    guard = RowGuard("second program of form 1c", log=lambda line: None)       # its lines name the bulk velocity: only its word is shown
    with guard.solve("plane", Re_tau=c["Re_tau"]) as g:
        if m.t == 0:
            note()
        began = last = time.time()
        while m.t < end - dt / 2:
            a, w = m.rates()
            m.step()
            b, v = m.rates()
            booked["change"] += 0.5 * dt * (a + b)
            booked["work"] += 0.5 * dt * (w + v)
            row = note()
            if time.time() - last > 240 or os.environ.get("SAVE_ALWAYS"):
                m.save(state)
                with open(state + ".json", "w") as f:
                    json.dump(booked, f)
                last = time.time()
            if any(abs(m.t - x) < dt / 2 for x in (0.2, 0.4, 0.6, 0.8, 1, 1.5, 2)):
                print(f"{name} t {row[0]:.3f} energy {row[1]:.8f} largest uv {row[2]:.8f} lowest {row[3]:.2e} budget {row[4]:.2e} cap miss {row[5]:.0e} without certificate {row[6]} cut {row[7]}", flush=True)
            if not np.isfinite(row[1]) or row[1] > 1e4:
                print("stopped: energy not finite or above 1e4")
                break
        g.result(Re_tau=c["Re_tau"], Re_b=float(m.U @ ch.push_U) / 2 * c["Re_tau"])
    guard.close()
    print(f"row guard: clear.  {(time.time() - began) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
