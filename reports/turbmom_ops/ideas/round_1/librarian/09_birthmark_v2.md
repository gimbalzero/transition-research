LIBRARIAN REPORT  commit=d582d75
Vera, last three questions from Ravi (birthmark, second version). No hst pages opened. The commit is the one I was given; I cannot run git here, and others have been committing.

## 1. A section-wide production-to-dissipation ratio as the argument of a coefficient

**Yes, three times, all on thin layers or similarity flows.**

- **Result 65** (`reports/turbmom_results/R65.md`): **same argument and same function shape as F4.**
  - `x = P_int/eps_int` over the whole section; `C_mu = (2/3)(1-c2)(c1-1+c2 x)/(c1-1+x)²` with c1 = 1.8, c2 = 0.6.
  - F4's `0.09 phi(r)/phi(1)` is that curve times 0.78 (R65's gives 0.115 at x = 1).
  - **Differences:** an integral closed form with measured profile shapes, one length equal to the half-width, no transport of k or of a mark, no solve.
  - **Round wake:** with the measured intensity given as input, S = 0.59 (disk, measured 0.68) and 0.24 (simulation, measured 0.27). Without that input there was no self-similar root. Jets came out much too fast.
- **D15** (`reports/turbmom_derivations.md`, `validation/turbmom_d15_production_fraction_closure.py`): the **solved** form.
  - Dissipation coefficient proportional to `(1-x)^m` (m = 1/2, 2/3) and `C_mu` from `-uv = a1 k`, with x the solution's own integral P/eps; similarity solver, plane wake unchanged by construction.
  - Round wake: no bounded solution at m = 1/2; S = 0.120 at m = 2/3 (measured 0.27 to 0.68). The jets stayed much faster than measured.
- **Result 68:** integral P/eps as the argument of a pressure-strain ratio for free flows, but a local log-layer median for wall flows. So the definition differed by class.

**Published:** Rodi's function with a stress-weighted average of P/eps across the layer, per our prior-art reports; not read at source.

**A definition for more than one dimension:** none found for P/eps. The nearest things on file define a region in a cross-section for **other** quantities:
- a stress-weighted region size over the turbulent region, bounded by walls and fronts, with an axisymmetric form (Results 56, 60);
- a wall-owned region divided by that wall's perimeter (Result 87);
- wall ownership across a duct section (D89).

None says how to cut the region for corners followed downstream, separation or merging streams.

## 2. Sphere and other separated-body far wakes

| Body | On file | Conditions | Status |
|---|---|---|---|
| Sphere | **No data directory** | Uberoi & Freymuth 1970, Phys. Fluids 13, listed in `papers.md` as wanted. No Reynolds number recorded | not a target. Our round-wake README says the source that reassessed it found it outside the high-Re similarity regime |
| Disk | `data/round_wake_johansson2003` | Re_theta 7300, hot wire, x/theta 120 to 552 (x/D 30 to 150) | the round wake is reported, not scored |
| Smooth start with noise (no body) | same place | temporal simulation, Re_theta 1240, x/theta 1000 to 8000 | the same |
| Circular cylinder | `data/cylinder_re3900_parnaudeau2008` | Re_D 3900, near wake only; a plane body | on the older list as a row that cannot be run |
| Plane wakes of several bodies | `data/plane_wake_*` | flat plate, strip, airfoil | scored family; I leave spreading out |

- Bevilaqua & Lykoudis 1978 (axisymmetric wakes) is registered by title only. **From memory, unverified:** it compares a sphere with a porous disk of the same drag. That would bear directly on the card's surprising prediction. It needs a prior-art check.
- I found no sphere wake among the files on the benchmark or the parked 2-D and 3-D work that I searched.
- The card says it saw a sphere figure in the README; I do not repeat it.

## 3. A wake solve started from the body's drag bookkeeping

**I found no earlier solve that built its start from momentum and energy shed.**

| Earlier solve | Where the start came from |
|---|---|
| Result 47, plane wake | version 1's boundary layer marched to the trailing edge of the plate. The momentum deficit is therefore the plate's own drag, and the carried intensity was that layer's stress. No energy bookkeeping |
| Result 62, round wake | an arbitrary small deficit (march) or the similarity form; momentum sets only the scales |
| Results 64 and 65 | the intensity ratio u'/u0 taken from measurement |

So the card's `F²/(2 rho U² A)` split, with `b` from `C_D`, is new to this repository as far as I searched. I did not check its novelty outside.

## Search record

| Question | Terms | Main hits |
|---|---|---|
| 1 | section, layer, region or integrated average of P/eps; production fraction; `P_int`; non-local ratio | D15, D21, R64, R65, R68, prior-art F27 |
| 2 | sphere; Uberoi; Bevilaqua; porous disk; spheroid; bluff body; axisymmetric body; cylinder | round-wake README, `papers.md`, cylinder data |
| 3 | drag with wake or inflow; momentum thickness at start; trailing edge; energy shed | R47, R62, R64, R65, `src/turbmom/wake.py` |

**Not searched or not read:** hst files, score and run files, sealed or injection files, the PDFs, other branches, the web, most code, and the long lines my searches truncated.
