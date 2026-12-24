# Proving ground: try an equation against exact limits, then once against calibration flows

**Status:** built 2026-12-23; first audit [not upheld](judge/proving_ground_audit.md); second and last round on 40cffaa: **[UPHELD WITH LIMITS](judge/proving_ground_audit2.md),
as a screen that warns. It is not upheld as an automatic rejector.** It is not the benchmark: no scored row, no score, no total, no ranking. Code:
`tools/proving_ground.py`, `src/turbmom/pg_*.py`. Controls: `tests/test_proving_ground.py`; their tables: `validation/turbmom_proving_ground.log`.

**Since 2026-12-24 the goal allows no fitted, tuned or measured number** ([goal](goal.md)). For a law of that goal `CONSTANTS` holds only numbers that come out
of the governing equations, each with its derivation as its source, or stays empty. `evaluate` then shows a distance from data and nothing else: a number changed
because of what it printed is a tuned number. Declared constants and "calibration" below are for version 1 and the standard models.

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
converged, two roots, the law failed, or a solve came near a row; numbers are then withheld (a solve that ends on a bulk velocity no flow has reads "unconverged", since 2026-12-23: the row guard refuses such a number). **reported**: a number without a line, or against a line at solver accuracy (never a miss). **WARNING**: rotation.

**The judge's wording** (second audit, Question 5):

WHAT THE RESULT MAY CLAIM (clean sheet): "The law ran, broke none of the sampled exact checks, and lies within the bench's lines on the calibration flows listed. This is no evidence for the law."
WHAT IT MAY NOT CLAIM: objectivity, realisability or universality in general; anything about a scored row; a prediction; a response to rotation, curvature or roughness.
MISSED UNDER EXACT: "A MISSED under EXACT rejects the equation as written, not the idea behind it, and only after someone has confirmed the violation by hand or by a separate calculation. It rejects nothing by itself if:
 - the law uses NEEDS_DG and the row names 'rate of the stresses';
 - the law has a rate much faster than the turbulence or the shear;
 - the row is marked an expectation;
 - the law needs viscosity in homogeneous flow."
MISSED UNDER CALIBRATION: a distance from data, never a rejection. Pipe misses below about 1.7% and boundary-layer 6500 misses below about 2.3% are not distinguishable from the spread between sources.

| Part | What |
|---|---|
| Exact, wall | units; uniform motion; flow reversal; `-uv` at least y³ at the wall; expectations: zero stress, zero shear, vanishing viscosity |
| Exact, homogeneous | units; turned and mirrored axes; **every rate** seen from a rotating frame; symmetric stresses; isotropic decay; realisability on 21 histories; not-a-number fails |
| Evaluate, wall | channel Re_τ 5186; pipes Re_b 5300, 11700, 19000, 37700; boundary layers Re_θ 1421, 4061, 6500. A-priori `-uv`, then a solve from the total stress |
| Evaluate, homogeneous | plain shear b11, b22, b12, P/ε (the law averaged over St 8 to 16; the sources from St 8, the simulations to 16, the tunnel run Tavoularis & Karnik A to 26); Rogers & Moin histories; decay exponent |
| Rotation warning | only "responds in the right sense / wrong sense / not at all"; no target number. **It kills nothing and sets nothing** ([ruling](judge/v2_ten_ideas.md)) |

**Lines** (SPEC section 5: the largest of the source's own uncertainty, the difference between sources and the source against itself; a floor only without the
first two). None of the calibration simulations states an uncertainty of C_f.
| Flow | Line | From |
|---|---|---|
| channel 5186; pipe 11700; boundary layer 1421 | 1% | floor: no independent source at that condition |
| pipe 5300, 19000, 37700 | 0.92, 0.37, 0.14% | Pirozzoli et al. 2021; Yao et al. 2023. 0.14% is at solver accuracy: reported, never counted; read the signed error by eye |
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
- **F1, the tool's fault:** a law linear in the objective strain rate, using `dG`, reads MISSED on "rate of the stresses".
- **F2:** rates of about 3000 eps/k and faster read MISSED.
- **F3:** a law that is 0/0 where the shear vanishes everywhere reads MISSED; so does one needing viscosity in a homogeneous law.
- **F4:** pipe lines and the boundary layer at 6500 are narrower than the spread between sources: below about 1.7% and 2.3% a miss means nothing.
- **F5:** all three frame rates turn about one axis.
- **F7:** input names are strings, so two different laws can share a form.
- **F8:** a constant read from a text file escapes the digests; `--register` with another file resets "once per form".
- **F9:** every homogeneous evaluation has also seen rotating homogeneous shear: declare it as spent.
- **F10:** an error later in the histories hides realisability violations already found.
- **F11:** the wall order is looked at only near y+ 1e-4; a not-a-number between sampled wall points isn't seen; repeat runs add no register line.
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

## Open point (for when somebody has a law that needs `dG`)
**Cure for F1,** not built. `rotating_frame` in `src/turbmom/pg_shear.py` holds `dG` fixed in its time difference of the stresses, but for the rotating
observer `dG` turns too: there it should be `dG_rot - t (Om dG_rot - dG_rot Om)` beside `G - Om + t dG_rot`. **Test:** the judge's law, k-ε plus a stress
term linear in the objective rate of strain `dS + Om S - S Om`, must read met. The present control uses the square of the turning and can't see the fault.
