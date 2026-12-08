# Turbulent momentum transport: plan and evidence trail (living document)

**Goal.** Find a physical principle that predicts how turbulent eddies carry momentum from the geometry, the fluid properties and the forcing. It should predict the mean velocity profile and the wall drag at new Reynolds numbers and in new geometries, with no retuning. Start with channel flow, then test pipe, Couette and boundary layers, then jets. State where it stops being reliable.

## Framing

For a fully developed parallel flow, the mean momentum balance gives one exact equation:

    dU+/dy+ - <uv>+ = tau(eta),   tau = 1 - eta (channel, pipe),  1 (Couette)

**What must be predicted.** The only unknown is how the Reynolds shear stress relates to the mean flow. "The smallest set of flow quantities" therefore means the fewest local or global quantities that fix `<uv>+`. The candidates are:
- y+, the wall distance in viscous units;
- y/δ, the distance in outer units;
- τ(η), the local total stress;
- S+, the mean shear;
- the geometry, through τ and the curvature;
- Re_τ.

**How it is tested.** Each candidate closure is trained, if at all, on channel flow only. It is then scored at every Re and in every other geometry, with the constants frozen.

## Code

| File | Role |
|---|---|
| `src/turbmom/data.py` | Loads DNS mean profiles in one format (15 profiles, 3 geometries) |
| `src/turbmom/rans1d.py` | Solves the momentum balance for a closure; drag; errors against DNS |
| `src/turbmom/closures.py` | Reference closures, published constants |
| `validation/turbmom_baselines.py` | Scores the reference closures on every profile (`turbmom_baselines.json`) |

## Data in hand (public DNS)

| Geometry | Re_τ | Source |
|---|---|---|
| Channel | 180, 550, 934, 2000, 4179 | Hoyas & Jiménez 2006/08; Lozano-Durán & Jiménez 2014 (torroja.dmt.upm.es) |
| Pipe | 496, 1132, 1972, 3027, 6008, 12055 | Pirozzoli 2024 JFM 989 A5 (CC BY 4.0) |
| Couette | 170, 258, 509, 989 | Pirozzoli, Bernardini & Orlandi 2014 JFM 758 |

Check: the momentum-balance residual of every file is below 0.03. Pipe λ and Re_b recomputed from U+ match the values in the file headers.

**Still to get:**
- Boundary layers: Schlatter (KTH), Sillero (UPM).
- Jets: Hussein, Capp & George 1994 tables; any round or planar jet DNS.
- Lee & Moser channel at 5200: the UT Austin host is blocked by this environment's proxy.

## Result 1: no reference closure transfers across geometries

Scores use published constants, nothing tuned. "U_rms" is the RMS error of U+ over the profile, averaged over Re. "|Cf err| max" is the largest error in drag over Re.

| Closure | Channel U_rms / max drag error | Pipe | Couette |
|---|---|---|---|
| Van Driest mixing length κy (no outer limit) | 1.13 / 31% | 1.85 / 15% | **0.21 / 6%** |
| Nikuradse outer length + van Driest | 0.45 / 7% | **0.32 / 1.2%** | 1.77 / 35% |
| Cess / Reynolds–Tiederman eddy viscosity | **0.28 / 12%** (2.8% at Re_τ ≥ 550) | 0.97 / 9% | 2.68 / 52% |

**What fails.** Each closure works only in the geometry it was built for. The outer-layer length or eddy viscosity that fits pressure-driven flows (Nikuradse, Cess) under-predicts mixing in Couette flow by a large factor: drag is 35–52% low and U_c is 4–8 wall units high. Plain κy fits Couette flow but over-predicts mixing in the core of channels and pipes.

**What it implies.** Couette and channel differ only in τ(η). The outer mixing length must therefore be set by the stress distribution, i.e. by the forcing, not by the wall distance alone. This is the first concrete lead for the principle: **the eddy length scale is fixed locally by the total stress the eddies have to carry.**

## Result 2: a stress-scaled mixing length, fitted on channel only, transfers to Couette

**Closure.** l+ = κ y+ τ^p (1 − e^(−y+/A)). Fitted on channel Re_τ 550–4179 only, it gives κ = 0.406, A+ = 26.0 and p = 0.66. The run is `validation/turbmom_stress_length.py` (log alongside).

| | U_rms | Drag error |
|---|---|---|
| Channel 550–4179 (training) | 0.12–0.15 | within 1.2% |
| Channel 180 (held out, low Re) | 0.41 | +14% |
| **Couette 170–989 (new geometry, held out)** | 0.22–0.32 | −4% to −7% |
| Pipe 496–12055 (held out) | 0.59–0.90 | +4% to +6% |

**What it shows.** κ and A+ come out at their classical values without being imposed. Only one new number is fitted, the stress exponent. With it, the channel-trained model carries over to Couette flow, where the Nikuradse and Cess closures fail by 35–52%. **So, for planar flows, the stress distribution alone accounts for the difference between pressure-driven and shear-driven flow.**

**Pipe.** The pipe keeps a 5% drag error, which comes from its stronger wake. Using the flux through the cylinder, τ·r/R, in place of τ, still with no refit, overshoots to −2% drag and makes the profile worse (U_rms about 1). The curvature effect therefore lies between these two forms and is still open.

## Next steps

1. **Stress-dependent length.** Test closures of the form l+ = f(y+, τ, ...) trained on channel flow only, for example a mixing length that scales with the local stress or with the distance to the zero-stress point. Score them on pipe and Couette with frozen constants.
2. **Model selection.** Inputs are added one at a time from (y+, η, τ, S+, Re_τ). Cross-validate by leaving out each Re and each geometry, and report the error against the number of inputs.
3. **Boundary layer and jets.** Boundary layer data, then jets (free shear: no wall, τ set by entrainment). Mark where the principle breaks down.
