# Proving ground: try an equation against exact limits, then once against calibration flows

**Status:** built 2026-12-23; first audit [not upheld](judge/proving_ground_audit.md); repaired, **the changes not yet judged.** It is not the benchmark: no
scored row, no score, no total, no ranking. Code: `tools/proving_ground.py`, `src/turbmom/pg_*.py`. Controls: `tests/test_proving_ground.py`; their
tables: `validation/turbmom_proving_ground.log`.

## Two commands
```
python tools/proving_ground.py my_law.py                              # development: exact checks only, no data read; as often as you like
python tools/proving_ground.py evaluate my_law.py                     # calibration errors. The file must be committed. Once per form
python tools/proving_ground.py evaluate my_law.py --row-profiles      # also the channel at Re_tau 182 to 1995, a-priori only
python tools/proving_ground.py evaluate my_law.py --superpipe         # also Superpipe friction between its rows
    --short   without the line under each exact check (what it proves and what not)     --guard   the row guard's line for every solve
```
**Form:** your code with every number and string taken out. New constants are not a new form; their second evaluation is refused. (The same file may be
repeated: it shows nothing new.) The published models and controls in `tools/proving_ground_examples/` are exempt, so put nothing of yours there.
**Register:** every run is appended to [`proving_ground_register.csv`](proving_ground_register.csv) with M (flows whose data were read); every output
quotes the total. Commit the file with your work; it is also the count to copy into [the register of versions](b1d/versions.md).

## A candidate: one Python file
Copy this, keep the half you need, change the law.
```python
import numpy as np

NAME = "my law"
CONSTANTS = {"kappa": (0.41, "log law, textbook"), "A": (26.0, "van Driest 1956"),      # one number each, and where it was set
             "cmu": (0.09, "Launder & Spalding 1974"), "ce1": (1.44, "same"), "ce2": (1.92, "decay")}

# (a) algebraic wall law: return {"nu_t": ...}, {"l": ...} or {"stress": ...}   (stress: turbulent shear stress over density, sign of tau)
def wall(q, c):   # q: y, delta, nu, U, U_wall, dUdy, tau, tau_wall, Omega, R_inner, R_outer, gap, swirl_shear.  No name of the flow.
    u_tau = np.sqrt(abs(q["tau_wall"]))
    return {"l": c["kappa"] * q["y"] * (1 - np.exp(-q["y"] * u_tau / q["nu"] / c["A"]))}
# NON-LOCAL law: add  PROFILE = True ; y, U, dUdy, tau, swirl_shear are then arrays from the wall to delta and you return an array.
# Wall law with its own transport equations: write  TRANSPORT = "k and omega"  instead of wall(). It reads "not testable here".

# (b) homogeneous law: carried quantities, their rates, and (if "R" is not carried) the stresses
def shear_start(R, eps, c):                 # R: 3x3 <u_i u_j>; return floats or 3x3 arrays
    return {"k": np.trace(R) / 2, "eps": eps}

def shear_stress(G, Om, s, c):              # G[i, j] = dU_i/dx_j; Om @ x = frame rotation cross x
    return 2 / 3 * s["k"] * np.eye(3) - c["cmu"] * s["k"] ** 2 / s["eps"] * (G + G.T)

def shear_rate(G, Om, s, c):                # same keys as the state
    P = -np.sum(shear_stress(G, Om, s, c) * G)
    return {"k": P - s["eps"], "eps": s["eps"] / s["k"] * (c["ce1"] * P - c["ce2"] * s["eps"])}
# A law that needs the rate of change of G (turning strain axes): NEEDS_DG = True, and both functions take a last argument dG.
```

## Verdicts
**MISSED** only for a theorem or a calibration line (a failure while marching in time only if a quarter of the step repeats it). **as expected / differs**: an expectation, not a theorem (finite values at zero stress or zero shear,
a viscosity-free limit, no anisotropy from rotation alone); never a reason to drop a law. **finite (reported)**: at zero stress or zero shear the law gives a number; that is all it says. **not testable here**: the tool can't run it. **cannot tell**: not
converged, two roots, the law failed, or a solve came near a row; numbers are then withheld. **reported**: a number without a line, or against a line at solver accuracy (never a miss). **WARNING**: rotation.

| Part | What |
|---|---|
| Exact, wall | units; uniform motion; flow reversal; `-uv` at least y³ at the wall; expectations: zero stress, zero shear, vanishing viscosity |
| Exact, homogeneous | units; turned and mirrored axes; **every rate** seen from a rotating frame; symmetric stresses; isotropic decay; realisability on 21 histories; not-a-number fails |
| Evaluate, wall | channel Re_τ 5186; pipes Re_b 5300, 11700, 19000, 37700; boundary layers Re_θ 1421, 4061, 6500. A-priori `-uv`, then a solve from the total stress |
| Evaluate, homogeneous | plain shear b11, b22, b12, P/ε averaged over St 8 to 16; Rogers & Moin histories; decay exponent |
| Rotation warning | only "responds in the right sense / wrong sense / not at all"; no target number. **It kills nothing and sets nothing** ([ruling](judge/v2_ten_ideas.md)) |

**Lines** (SPEC section 5: the largest of the source's own uncertainty, the difference between sources and the source against itself; a floor only without the
first two). None of the calibration simulations states an uncertainty of C_f.
| Flow | Line | From |
|---|---|---|
| channel 5186; pipe 11700; boundary layer 1421 | 1% | floor: no independent source at that condition |
| pipe 5300, 19000, 37700 | 0.92, 0.37, 0.14% | Pirozzoli et al. 2021; Yao et al. 2023. 0.14% is at solver accuracy, not informative: never a miss |
| boundary layer 4061, 6500 | 1.48, 1.21% | Sillero (Reynolds number removed with Re_θ^-1/4); Eitel-Amor LES, independent of Sillero but not of Schlatter |
| Superpipe surveys | 2.2% or more | the source's 1.1% doubled, or Furuichi's fit where it differs more |
| plain shear | ±0.037, 0.030, 0.014; P/ε ±0.33 | the farthest of four sources from their mean, so each source meets it. Two of the four share an author |
| decay exponent | 1.15 to 1.45 | the measured range |

## What a law developed here has spent
- **All channel, open-channel and smooth-pipe rows are calibration rows** of it (rows 0 to 10 and 17 to 22); the Superpipe's rows 11 to 16 only if `--superpipe` was
  used. Every output says so. Those rows then can't be quoted as predictions.
- Solves run off the rows (`tools/b1d_row_guard.py`; a solution landing within 2% of a row is withheld).
- `--row-profiles` reads, a-priori only, channels at the Reynolds numbers of rows 0, 1, 3 and open-channel rows 17 to 20.

## Known holes
- **A per-flow switch can't be detected.** Wall radius and Reynolds number are legitimate inputs, so the tool can't tell a switch from physics. Tried:
  version 1 with a length factor of 1.008 or 0.965 on pipes, chosen by radius and Reynolds number, meets every exact check, and its pipe lines went from
  1 of 4 met to 3 of 4. **A person has to read the formula for branches or constants tied to one flow before its calibration lines count for anything.**
- **The register stops accidents, not intent.** A trivial change of code makes a new form; library calls bypass the two commands. It is per branch:
  "once per form" doesn't see an evaluation on a colleague's branch until the two are merged. Its M is the bench's own, separate from the project's M, and
  is quoted beside it when a law comes from the bench.
- **The file guard is against accidents, not intent.** A candidate's own code is refused files under `data/` and `reports/`; it shares the process, so it
  can get round that, or carry numbers typed into it.

## What a clean sheet does NOT show
- **Nothing about any scored row**, and no sign that the law will pass one. A clean sheet says: the law ran, passed sampled symmetries, and lies near the calibration data.
- **Exact checks are samples:** a few states, one rescaling, one turned frame. No objectivity, realisability or universality in general.
- **The a-priori comparison is nearly empty for a law that reads the total stress.** Every a-priori line therefore shows what reading `tau` alone gives
  (`nu_t = tau/(dU/dy) - nu`, rms 0.001 to 0.007) and says if the law reads `tau`. Such a law's a-priori number is no evidence.
- **One plane channel is solved, at high Reynolds number.** The wall solve is handed the total stress, so no boundary layer is marched.
- **Missing:** round wake and every free flow; wall rotation, curvature, roughness, compressibility, moving walls, separation, zero stress inside the flow. A law
  is *given* Omega, radii and swirl, but no calibration flow uses them, and frame rotation in a wall law is checked only for units and reversal.
- **No check of a response the list can't set:** every sheared calibration flow has the mean gradient of plain shear ([identifiability](b1d/what_a_rule_needs.md)).
- **Plain shear isn't an equilibrium in the data** (low Reynolds number, still drifting), and the law is started from isotropy at the simulations' S k/ε while two sources are wind tunnels.
- **The rotation warning** rests on one low-Reynolds-number simulation; a wrong sense there can come from start or low-Reynolds effects.
- **Many tries make lucky ones.** M is logged, not corrected for.
