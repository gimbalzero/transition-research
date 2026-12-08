"""Held-out: Wang, Zhang & Zhao 2026 annuli (data/annulus_wang2026), Re_f on half gap = Re_b of
turbmom_annulus.solve. Local principle with the own-wall circumference factor (Result 25), frozen.
Run from repo root."""
from pathlib import Path
import numpy as np
__file__ = str(Path("validation/turbmom_annulus.py").resolve())
exec(open(__file__).read().split('lines = ["eps')[0])
__file__ = str(Path("validation/turbmom_annulus_wang.py").resolve())
CASES = [(np.inf, 2450, 157, 157), (0.5, 2450, 164, 155), (0.1, 2450, 194, 153), (0.1, 3062, 233, 185)]
lines = ["eta | Re_f | Re_tau inner DNS model err | outer DNS model err | tau_i/tau_o DNS model"]
for eta, Re, Di, Do in CASES:
    eps = np.inf if not np.isfinite(eta) else 2 * eta / (1 - eta)
    m = solve(eps, Re_b=Re, q=Q, own_wall=True)
    lines.append(f"{eta} | {Re} | {Di} {m['Ri']:.1f} {100*(m['Ri']/Di-1):+.1f}% | {Do} {m['Ro']:.1f} {100*(m['Ro']/Do-1):+.1f}% | "
                 f"{(Di/Do)**2:.3f} {(m['Ri']/m['Ro'])**2:.3f}" + ("" if m["ok"] else " (nc)"))
    print(lines[-1])
Path(__file__).with_suffix(".log").write_text("\n".join(lines) + "\n")
