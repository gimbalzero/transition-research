LIBRARIAN REPORT  commit=d582d75
Vera, third batch: "lock or tumble". Rotating and strained-with-rotation flows are in words only. No scores.

## Short answers
1. **Jump-like renewal has been tried many times. I found no run with continuous diffusion of (plate, arrow).** That version is published (Van Slooten & Pope 1997) and was read in part here. The IPRM was run here.
2. **I found no screen `R = B R~ B` in the repo.** The nearest run is an image-term blocking of wave modes, log layer only.
3. Start values are below. The spectrum, energy, viscosity, box and grid are not recorded here.
4. **No such finding on record.** The identity holds by my algebra, and one Helmholtz smoothing of a stress has been run.
5. **A close cousin, yes:** births inheriting the parents' stress (LOOP8). Not the individual push, and no rotation test.
6. **Yes.** In one high-shear simulation the slow term barely removes shear-stress anisotropy at first and builds up later.

## 1. Relatives of the form

**Published diffusion version, very close.** Van Slooten & Pope 1997, read on pages 1085 to 1096 (`first_principles/NOTES.md`):
- exact rapid-distortion particles, a continuous random walk of the wave vector on the sphere, and Langevin terms on the velocity;
- rates are constants times eps/k, set on homogeneous shear; they report `-uv/q²` 0.156;
- rotating shear is shown only as energy growth, described as qualitatively right and quantitatively poor.

The project's note says nothing from that line may be called new without reading it in full, and Weinstock 2013.

**Jump-like renewal run here** (screen-grade, `first_principles/`):
- LOOP2 (one rate), LOOP3 (direction-dependent), LOOP4 (rate from `n·R·n`), LOOP5 and 7 (with viscosity), LOOP8 (inherited stress), LOOP11 and 12 (curved), LOOP13 and 14 (with eddy size).
- In straight shear `-uv/q²` topped out at 0.114 to 0.127, against 0.156 in the low-Re simulation.
- LOOP4 was within 7% of the higher-Re experiment of Tavoularis & Corrsin on all four scored ratios.
- `ideas/v2_rival.md`: equal lives with isotropic rebirth give `-uv/k` at most 0.281.

**IPRM (Kassinos & Reynolds), package P1** (`b1d/p1_carrier.md`, `p1_result.md`):
- Two constants fitted on plain shear gave b11, b22, b33, b12 = 0.202, -0.149, -0.053, -0.157, against a data mean of 0.205, -0.153, -0.052, -0.155.
- On rotating and strained-rotating flows, two of five lines were met in all (plain shear and two decaying rotation rates). The other three were not. The judge upheld this with limits for that constant set and those closures only.

| | P1 (IPRM) | This card |
|---|---|---|
| Plate | turned by an extra mean-like gradient from other eddies (`r d` terms) | random diffusion, c |
| Arrow | scrambled about n, keeping energy | diffusion about n, c_n |
| Rate of the arrow term | from the structure's own anisotropy; zero for some orientations | eps/k times a constant |
| State | R given each direction n | the same object, `C(n)`, in harmonics |

The arrow term is the nearest match: as I read it, it relaxes the same trace-free in-plane part that the card's `c_n s²` acts on.

**Others**
- **Distribution of wave directions with a Bingham form** (`b1d/v2_rapid_law.md`): a relative for the plate distribution, rapid pressure only. The study stopped before a run of it as a rule.
- **Angular triads** (`angular_triad_stress.md`): an exact two-dimensional identity about nonlinear angular transfer. Not a closure.
- **Two-point closures** (LRA-T, EDQNM in `first_principles/`): a different level of description. I did not compare them.

## 2. Wall screen

- **Not found:** any projection `B R~ B` of a stored stress.
- **Nearest run, LOOPB1** (`first_principles/lineB_wall/NOTES_B.md`, screen-grade): an exact inviscid image term blocks the wall-normal velocity of each wave mode. This is a pressure effect, not a change in what shows.

  | Channel 5200, log layer | uu/q² | vv/q² | ww/q² | -uv/q² |
  |---|---|---|---|---|
  | model | 0.523 | 0.135 | 0.342 | 0.094 |
  | data | 0.604 | 0.151 | 0.245 | 0.111 |

  As blocking strengthens, `vv` and `-uv` fall and the energy goes to `ww`. No near-wall profile and no pipe.
- **Elliptic blending** (P2, stress models) uses alpha to blend the pressure-strain and dissipation terms, not to hide part of R. I found no near-wall normal stresses from a screen of this kind.
- **From memory, not in our reports, needs a prior-art check:** the structure-based wall model of Kassinos and co-workers applies a blocking projection from an elliptic field to an unblocked stress. That looks like the same family.

## 3. Rotating homogeneous shear: settings only
Source: Brethouwer 2005, JFM 542, 305 (`data/rotating_homogeneous_shear_brethouwer2005/README.md`, `b1d/hst_dns.md`).
- Five rates R = 2 Omega/S = 0, -1/2, -1, -3/2, +1/2.
- Initial Taylor Reynolds number 32. **Initial S k/eps = 18.**
- Isotropic start.
- Two series per rate, A and B, with different start field, grid and box.
- **Not recorded:** spectrum, energy, viscosity, box, grid. `hst_dns.md` says they are to be taken from the paper. The PDF is not in this checkout.

## 4. Smoothing over a length proportional to y
- **Identity (my algebra):** for `S - (l² S')' = S_f` with `l` proportional to y, `S_f = A/y` gives `S = A/y` exactly, since `l² S'` is constant. A constant stress passes F4b trivially.
- **It does not extend to a linear stress:** `(l² tau')'` is not zero for `tau` linear in y with `l` proportional to y. A channel or pipe stress is linear.
- **Run here, Result 35** (`turbmom_results/R35.md`): `sigma - (1/m) d/dy(m C l² d sigma/dy) = |tau|`, with l the geometric wall-distance length.
  - Plain smoothing improved the wall-jet inner layer but moved channel, open channel and pipe away from the data.
  - The adopted version subtracted a mirror-image solution so that those flows stayed exactly unchanged.
- I found no smoothing of a velocity gradient of the F4 kind.

## 5. "Inherit the push, forget the plate"
**LOOP8** (`first_principles/LOOP8_FREEZE.md`, `NOTES.md`), screen-grade:
- Births carry `P(n) R P(n)`, the parents' average stress seen on the new plate, with birth directions weighted by `n·R·n`.
- Straight shear without walls: uu/q² 0.455, vv/q² 0.223, ww/q² 0.322, -uv/q² 0.127.
- Against Rogers & Moin, `vv` was outside the 25% line. The shear stress was the same as with isotropic births.
- **Difference:** the population's stress is inherited, not each parent's own push with a share of 0.96.
- I found no rotating-frame run of LOOP8, and no earlier run of the card's individual form.

## 6. The first shear times

**Exact, linear theory from isotropy** (`b1d/v2_broken_assumption.md`, judged with limits):
- `b12 = -(2/15)t + (4/225)t³`, `b11 = (16/315)t²`, `b22 = -(26/315)t²`, `t = S t`.
- The slow part of a Gaussian start is zero at the outset, so a return term proportional to b damps too soon.
- At onset the lumped slow and dissipation term `-g1 (eps/k) b` would need `g1 = 1`, far below sets in use (ledger 142).

**From data, high shear** (HOM25, S k/eps 16 to 18; `ideas/v2_requirements.md`, rows R6 and R7; one simulation, low Re):
- Removal rate of b12 over the mean rate of b11 and b22, from the slow and dissipation tensors: **0.1 at St 2, 1.2 at St 4, 2.9 at St 6.** It is larger later.
- Angle between the slow term's axes and b's: +5, -7, -15 degrees at St 2, 4, 6.
- This bears directly on the card's parked "slow start".

**Fits** (`b1d/v2_tid.md`, one linear constant set, eps/k prescribed):
- The misfit leans heavily on early times. Scored only from S t 4.5 on, the fit comes within its limit with a `1/Re_lambda` trend, not with `1/Re_lambda²`.
- **Input caveat that matters for the card:** Rogers & Moin's eps/k between S t 0 and 2 is an interpolation that falls 10 to 31% short in the energy balance.
- The rapid coefficients drift during the approach from isotropy. The cause of the misfit was not identified.

**Also**
- `ideas/v2_triads.md`: the slow term depends on history, and the start field's triple products matter in the first few shear times. Its test was withdrawn and not run.
- The blind battery's runs from isotropy (`first_principles/lineC_blind_battery/REPORT.md`) did not resolve the first shear times numerically (direction grid too coarse).

## Search record

| Question | Terms | Main hits |
|---|---|---|
| 1 | rotational diffusion; random walk on sphere; particle representation; structure tensor; IPRM; directional spectrum; angular triad | P1, LOOP notes, Van Slooten & Pope, `v2_rapid_law.md` |
| 2 | blocking; wall-normal projection; `I - (1-alpha) N N`; elliptic relaxation/blending; screen | LOOPB1, P2, derivations D26 to D28 |
| 3 | Brethouwer; initial S k/eps; Re_lambda; start field | data README, `hst_dns.md` |
| 4 | smoothing; Helmholtz; filter; length proportional to y; 1/y unchanged | R35, `src/turbmom/nonlocal_stress.py` |
| 5 | inherit; parent; births; fresh direction; renewal | LOOP8, `v2_rival.md` |
| 6 | first shear times; onset; from isotropy; slow term; early growth | `v2_broken_assumption.md`, `v2_requirements.md`, `v2_tid.md`, judge audits |

**Not searched or not read:** score and run files, sealed or injection files, the PDFs, other branches, the web, most code, and the long lines my searches truncated. I read LOOP2 to 14 only through search hits and notes, except LOOP8.
