# Proving ground: try an equation against exact limits and calibration flows

**Status:** built 2026-12-23, not yet judged. Don't rely on a verdict until a judge has checked the tool.
It is not the benchmark: no scored row, no score, no total, no ranking. Code: `tools/proving_ground.py`, `src/turbmom/pg_*.py`.
Controls: `tests/test_proving_ground.py`; their tables: `validation/turbmom_proving_ground.log`.

```
python tools/proving_ground.py my_law.py              # 1 to 20 s
python tools/proving_ground.py my_law.py --short      # without the line under each exact check: what it proves and what not
python tools/proving_ground.py my_law.py --guard      # with the row guard's line for every wall solve
```
Each run appends its register line (formula x flows, M) to `proving_ground_count.txt` (local, not committed; `--no-count` for a repeat of a
formula already counted). Copy the lines into [the register](b1d/versions.md) with your work.

## A candidate: one Python file
Copy this, keep the half you need, change the law. Longer examples: `tools/proving_ground_examples/`.

```python
import numpy as np

NAME = "my law"
CONSTANTS = {"kappa": (0.41, "log law, textbook"), "A": (26.0, "van Driest 1956"),      # value, where it was set
             "cmu": (0.09, "Launder & Spalding 1974"), "ce1": (1.44, "same"), "ce2": (1.92, "decay")}

# (a) algebraic wall law: return {"nu_t": ...} or {"l": ...}
def wall(q, c):   # q: y, delta, nu, U, U_wall, dUdy, tau, tau_wall (stress over density), geometry "channel"|"pipe"|"bl"
    u_tau = np.sqrt(abs(q["tau_wall"]))
    return {"l": c["kappa"] * q["y"] * (1 - np.exp(-q["y"] * u_tau / q["nu"] / c["A"]))}

# (b) homogeneous law: carried quantities, their rates, and (if "R" is not carried) the stresses
def shear_start(R, eps, c):                 # R: 3x3 <u_i u_j>; return floats or 3x3 arrays
    return {"k": np.trace(R) / 2, "eps": eps}

def shear_stress(G, Om, s, c):              # G[i, j] = dU_i/dx_j; Om @ x = frame rotation cross x
    return 2 / 3 * s["k"] * np.eye(3) - c["cmu"] * s["k"] ** 2 / s["eps"] * (G + G.T)

def shear_rate(G, Om, s, c):                # same keys as the state
    P = -np.sum(shear_stress(G, Om, s, c) * G)
    return {"k": P - s["eps"], "eps": s["eps"] / s["k"] * (c["ce1"] * P - c["ce2"] * s["eps"])}
```

## What is run
| Part | Checks |
|---|---|
| EXACT, wall | units of length and time; uniform motion; flow reversal; `nu_t` at least y³ at the wall; finite at zero stress and zero shear; a viscosity-free limit; realisability doesn't apply |
| EXACT, homogeneous | units; turned and mirrored axes; change of rotating frame; isotropic decay; rotation without shear; non-negative normal stresses and dissipation on 21 histories |
| CALIBRATION, wall | plane channel Re_τ 5186 (Lee & Moser); pipe Re_b 5300, 11700, 19000, 37700 (El Khoury); zero-pressure-gradient boundary layer Re_θ 1421, 4061 (Schlatter & Örlü), 6500 (Sillero). A-priori `-uv` with the measured gradient, then a solve from the total stress |
| CALIBRATION, homogeneous | plain shear: long-time b11, b22, b12, P/ε against seven sources; Rogers & Moin histories; decay exponent |
| HINT | rotating shear (Brethouwer 2005): −b12 at R = −1/2 and −1 over R = 0; for a law carrying {R, eps} also the length slope β and the range of R with a stress. **May kill a form, never sets a constant** |

**Lines** (where a verdict is given): C_f within the larger of 1% (the project's floor for simulations, a choice) and the difference from a second source where
one is held (Yao et al. for three pipes, 0.1 to 0.4%). The data READMEs state no other uncertainty. b11, b22, b12 within one standard deviation of the seven
sources; P/ε and the decay exponent within the measured range. A-priori errors and histories are reported without a verdict.
**Verdicts:** met, MISSED, not applicable, cannot tell (not converged, still moving, the law failed, or a solve came near a scored row), reported.

**Why so few channels and pipes:** every other smooth channel or pipe profile held is a scored row or a twin of one (Lee & Moser 1000 is 0.35% from
an open-channel row). Each solve is checked by `tools/b1d_row_guard.py`; a solution that lands within 2% of a row has its numbers withheld.

## What a clean sheet does NOT show
- **Nothing about any scored row**, and no sign that the law will pass one.
- **One plane channel, at high Reynolds number.** Low-Reynolds-number channel behaviour isn't tested.
- **Missing:** round wake and every free flow; transport-equation laws in wall flows (only algebraic laws); walls with rotation, curvature,
  roughness, compressibility, moving walls, separation, zero stress inside the flow.
- **The wall solve is handed the total stress.** Channel and pipe know it exactly; for the boundary layer it is the measured one, so no boundary layer is marched
  and a law's own effect on the stress and growth isn't seen.
- **Exact checks are samples.** A few states, one rescaling, one turned frame. A law with a switch can pass them and break elsewhere. Passing is no proof.
- **No check of a physical response the list can't set:** every sheared calibration flow has the mean gradient of plain shear
  ([identifiability](b1d/what_a_rule_needs.md)). Terms that vanish there are free.
- **Plain shear is not an equilibrium in the data** (low Reynolds number, still drifting); one standard deviation is a loose or tight line by component.
- **The hint** rests on one low-Reynolds-number simulation. Strain with rotation (HOM12, HOM14) isn't in the tool.
- **The declared source of a constant isn't verified.** Changing a constant to improve this table is a fit: it must be on the calibration list, declared and counted.
- **Many tries make lucky ones.** M is logged, not corrected for.
