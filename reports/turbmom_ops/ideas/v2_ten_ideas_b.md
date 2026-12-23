# Ten more foundations for version 2: ideas 11 to 20

**Status:** 2026-12-23, paper only, not judged. Continues [ideas 1 to 10](v2_ten_ideas.md), none of which survived. No candidate solved on any flow, no row data read.

## 1. The list, fixed before any was worked out

Test, kill line and odds were written before the algebra was done on file. *Said openly:* I searched our record and thought each idea through roughly in my head first; three candidates were replaced that way (below). So some of the odds lean on guesses about the outcome.
"Odds" is my chance that the idea survives its first test and is worth a judge. "Two strengths" is what it carries besides one intensity and one length.

| # | What is basic | From | Two strengths? | Could reach | First test, and the line that kills it | Odds |
|---|---|---|---|---|---|---|
| 11 | **The local law holds at each instant; the mean is its average over slow, large motions** | gusty winds, glacier flow | small eddies; slow large ones | annulus, Couette-Poiseuille, a little Couette and low Re | one strength s of the slow motion, set at the channel's centre. Dead if the same s misses the pipe's viscosity at y/R 0.7 to 0.9 by over 15%, or moves the plain channel's friction by over 1% | 15% |
| 12 | **Long eddies around a cylinder are plane eddies in stretched coordinates** (conformal map) | potential theory, heat conduction | no | annulus, pipe | dead if the pipe-over-channel ratio of the needed length is off by over 5% at y/R 0.2 to 0.5 | 15% |
| 13 | **Eddies and waves share the energy:** where rotation or curvature stabilises, motion turns into waves that carry energy and no stress | oceans, rotating tanks | eddy energy; wave energy | stable walls, rotating pipe's core | dead if a constant acts only where waves exist (the list can't set it), or if mild curvature gets under half of β = 7 | 4% |
| 14 | **What the linear terms can't change:** besides energy, long eddies have a second exact invariant; only the nonlinear part moves it | conserved quantities in mechanics | energy; the invariant | rotation, curvature | dead if turbulence doesn't live at R = -1, or lives at +1/2, or β is under 3.5 | 12% |
| 15 | **Territory:** eddies grow from each wall at that wall's own speed, and the border is where they meet | crystal growth, plant competition | no | annulus, Couette-Poiseuille | dead if the border it gives can't change the inner wall's share in an annulus by 1%, or makes the viscosity jump by over 25% | 8% |
| 16 | **Compression stores energy:** part of the wall-normal motion's energy sits in pressure, as in a spring | acoustics | energy of motion; energy of compression | supersonic | dead if the effect goes as Mach number squared, or is under a third of the published shift at M_τ 0.05 to 0.1 | 5% |
| 17 | **Eddies have a common direction that resists bending** across the layer | liquid crystals | strength; direction, with its own stiffness | supply; rotation | dead if turning the frame leaves the law unchanged, or if stress and viscosity still vanish together at zero stress | 5% |
| 18 | **Few long-lived eddies among many short-lived ones:** the few give the sensitivity, the many carry the stress | glasses, relaxation spectra | two populations | rotation, curvature | dead if no mixture within the plain-shear limits gives β ≥ 3.5 and a stress at R = -1/2 of at most 3 times plain shear | 15% |
| 19 | **Eddies come in whole numbers** around a circumference | resonators, atoms | no | low-Re pipe, thin annuli | dead if the shift changes sign with Reynolds number; the pipe's eddies are always 4 to 8% shorter | 3% |
| 20 | **Width and height of an eddy are separate sizes,** and width is carried across the layer | growth of crystals and sand ripples | two sizes | low Re, annulus, Couette | dead if channel and Couette flow at Re_τ 109 to 150 don't differ by at least 0.1 in ln(length) at y⁺ 5 to 15, channel shorter (condition 16) | 8% |

β: length over its plain value = 1 - β R(1 + R) for weak rotation or curvature; the ledger has 7 to 10 for convex walls (69).

**Asked for, and met:** seven carry two strengths (11, 13, 14, 16, 17, 18, 20); three don't (12, 15, 19); six aim at rows without rotation (11, 12, 15, 16, 19, 20).

## 2. Search of our own record, done first
Files: Results, derivations, ledger, idea pages, prior-art reports, judge reports, first_principles. Whole text, not only titles.

| # | Terms | Hits, and why it isn't the same |
|---|---|---|
| 11 | quasi-steady, modulated, gust, instantaneous stress / friction, fluctuating stress, Mathis, Chernyshenko | one: a judge's estimate that uneven friction lengthens the near-wall length by 0.02 to 0.10 (`judge/v2_low_re_audit.md`). Used there as a possible error, never as a law. Prandtl's extended length ([supply law](../b1d/v2_supply_law.md), 11) has a similar formula, but keeps a zero length |
| 12 | conformal, ln(r/r0), Rao, circumference | Result 25: `(r/r_w)^q`, q fitted. Novelty audit, row 7: published `κ r₀ ln(r/r₀)` and `y (r/r₀)^½`, listed as relatives, never tested or derived here. **Close; kept because it would derive q** |
| 13 | inertial wave, internal wave, radiation | single modes that oscillate (`v2_nonlinear_part.md`, 2b); radiative transfer dropped as a kernel. No wave energy as a carried quantity |
| 14 | linear invariant, pseudo-energy, total turbulent energy, conserved by the linear | none |
| 15 | Voronoi, territory, race, ownership, mid-gap split | ownership by zero stress (version 1), nearest wall (Result 32a, ledger 147), neighbour's width (Result 34). None sets the border by growth |
| 16 | dilatation, acoustic, elastic energy, turbulent Mach | Result 42: fitted factor in M_τ, no mechanism; inventor (low Re), candidate 4: names the missing derivation |
| 17 | nematic, liquid crystal, director, bending | none. Relatives: eddy-axis models (one direction, no stiffness); viscoelastic stress, dropped by a scout as a lag |
| 18 | long-lived, distribution of lives, heavy tail | `v2_rival.md`: a ceiling on -uv/k for *isotropic* rebirth with any lives; `v2_requirements.md` names spread lives as an untested way out. No law tried |
| 19 | whole number, integer, quantised, azimuthal mode | none about eddies |
| 20 | spanwise size, eddy width, streak spacing, two lengths | optimal streak spacing as a wall distance (I12, killed); one size only |

**Replaced after a hit:** a model of streaks, rolls and waves (Galerkin models, rejected by a scout, and backlog I18); production band and cascade band (I19, killed); a law from crossing eddies and third moments (I26, two-stream forms).
