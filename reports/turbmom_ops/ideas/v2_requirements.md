# What the nonlinear part must do

2026-12-22. Evidence already in the repository plus exact statements. **No new candidate; nothing solved; no scored value used.** Not judged. One new reading of held data:
`validation/turbmom_v2_requirements_hom25.py` / `.log`. "Nonlinear part" = slow pressure-strain, transfer between sizes and directions, and dissipation.

> **Judge on a1a2b3e: UPHELD WITH LIMITS** (`judge/v2_requirements_audit.md`, coordinator's branch). The reading is right; it excludes two classes *in that flow*. **The "missing structure" was not earned** and is withdrawn. This is the
> corrected text. A second simulation, with rotation, is in [v2_requirements_papers.md](v2_requirements_papers.md): it confirms R7 at high shear, weakens R6 and shows that the slow term differs widely between rotation rates, without separating rotation from the stress state.

**Notation.** b = stress anisotropy, S k/eps shear, Om k/eps rotation. **Grade:** X exact. M measured directly. D derived through a model, so model-dependent.
**Use:** C = on the calibration list; S = seen, not on it. Paths are under `data/` or `first_principles/` (`fp/`) unless given in full.

## 1. Requirements

| # | The nonlinear part must | Size, range, dependence | Grade, use | Evidence |
|---|---|---|---|---|
| **Exact** | | | | |
| R1 | move energy between sizes and directions and create none; keep the covariance realisable | - | X | `fp/RESET_first_principles.md` E2, E5 |
| R2 | weaken loss *and* return together under pure rotation, evenly in Om for mirror-symmetric turbulence; give nothing to or from eddies uniform along the axis as Om k/eps goes to infinity | powers Om^2 (weak), 1/Om (strong) need closure | X (sizes D) | `ideas/v2_nonlinear_part.md` T1 to T4 |
| R3 | depend on shear and rotation only through 2Om(S - 2Om) for stream-invariant motion, apart from a rescaling of u; make no rolls out of streaks there | - | X | `ideas/v2_rival.md` E6, E7 (rival branch), judge |
| **Homogeneous** | | | | |
| R4 | allow a growing sheared state with -uv/k at least | 0.28 (S k/eps about 6), 0.29 to 0.33, 0.33, 0.31 | M, C | HOM21, HOM22, HOM24, Rogers & Moin |
| R5 | leave uu, vv, ww near 0.52, 0.19, 0.29 of q^2 in that state (experiment), 0.55, 0.16, 0.28 (simulation, low Re) | S k/eps 5 to 6 | M, C | the same |
| **R6** | **destroy shear stress much faster than normal-stress anisotropy.** Rate for b_12 over the mean rate for b_11 and b_22 | At total shear 8 to 16, S k/eps 16 to 18: **6.0 to 7.9** over the 11 rate, **3.1 to 5.3** over the 22 rate. The 33 rate is -0.5 to +0.4. It builds up: over the mean of 11 and 22 it is 0.1, 1.2, 2.9 at St 2, 4, 6. So it belongs to the late streak state, with -uv/k 0.20 to 0.22, not to the 0.28 to 0.33 of R4 | **M**, C | HOM25, slow and dissipation tensors |
| **R7** | **act along axes that are not those of the stress.** Angle between the slow term's axes and b's | St 8 to 16: **19 to 24 degrees** for the slow term; **9 to 12 degrees** if dissipation anisotropy is lumped into it. What no function of b alone can give: 62 to 73% as a norm (39 to 53% in squares); lumped 29 to 38% (9 to 14%). At St 2, 4, 6 the angle is +5, -7, -15; lumped it is within 1 degree at St 4. **R6 and R7 are one measurement seen twice** | **M**, C | the same |
| R8 | feed ww only weakly from streaks at high shear (ww stays 0.12 of q^2) and vv strongly: slow_22/eps 0.41 to 0.52, slow_33/eps -0.01 to 0.18 | S k/eps 16 to 18 | M, C | the same |
| R9 | keep the anisotropy of weakly strained grid turbulence for a long time | uu/q^2 falls 0.43 to 0.35 where a rate fitted on shear gives 0.34 at once | M, S | HOM05, HOM20; `fp/lineC_blind_battery` |
| R10 | leave a *small* rotation effect in a contraction | exit difference +0.037, +0.039 in uu/q^2 at Om/D = 2 and 1. The rotating runs enter 0.054 and 0.024 lower, so the effect along the duct is larger, about 0.09 and 0.06. Nothing can be said on growth with Om/D: the ducts have different strain | M, S | HOM12 a to d |
| R11 | not switch the stress off under strong stabilising curvature, and let it rise under destabilising | -uv/q^2 0.13 to 0.06 to 0.07 (levels off); 0.15 to 0.20 | M, S | Holloway & Tavoularis E, F |
| R12 | remember: respond over a finite strain, with overshoot on recovery | -uv/q^2 back to 0.163 from 0.10 | M, S | S-bend, HOM28 |
| R13 | decay without strain as about t^-1.2; return to isotropy in decay | exponent; no data held | published | SSG section 4, in `b1d/rsm_equations.md` |
| **Walls** | | | | |
| R14 | with the rapid part, give pressure-strain -4/3, +2/3, +2/3 of eps in a long log layer | -1.30, +0.64, +0.65 at Re_tau 2000, approaching | X under two stated assumptions; M | `fp/fp22_pressure_split.log` |
| R15 | destroy stress in few eddies: the stress carriers scale on y, much of vv sits in smaller eddies that carry none | carriers' shape 0.134 to 0.143 at Re 2003; vv's size drifts by a factor 1.9 | M, but the source's own frozen test of one universal shape FAILED; C | `fp/NOTES.md`, shape measurement |
| R16 | force mainly the energetic sizes, not all sizes equally | white forcing puts vv 3 to 4 times too small in size | D | `fp/NOTES.md` LINSHAPE; Zare et al. 2017 |
| **Rotation and curvature with walls** | | | | |
| R17 | with the rapid part and transport, raise the loss of u_z u_r in the rotating pipe | times k/eps: 6.9, 8.0, 9.6, 13.5, 26, 32 at N 0 to 4; about 2 Om k/eps extra up to N = 2 | D: the u_theta u_z term and transport are left out, and "2 Om k/eps" was noticed after the fact; S | `ideas/inventor/2026-12-22_stabilised_walls_followup.md` |
| R18 | with them, keep u_theta u_z small there | 0.07 to 0.37 of u_r u_z | M, S | `rotating_pipe_ashton2019` |
| R19 | give a *smaller* extra loss as convex curvature grows | 0.72, 0.72, 0.59, 0.43 at r_c/H 40.5 to 6 | D (eps = production), S | the same followup page |
| R20 | on a stable rotating wall, take somewhat less from uv than the published model | 0.15 to 0.27 eps; data can't settle it | D, S | `b1d/screen_term2.md` |
| **Rolls** | | | | |
| R21 | feed rolls in Couette flow by itself (the mean flow can't) and give 1.85 times the channel's normal-stress anisotropy at the same S k/eps and P/eps | 1.84 to 1.92 | X for the first; screen-grade, with transport and rapid pressure in it; S | `ideas/backlog.md` 54 |
| R22 | rough wall: nothing about the nonlinear part is held. Only: zero stress is not at the velocity maximum | - | published | Meyer 1979, through the D90 report |

**R17 to R20 are not measurements of the nonlinear part alone:** rapid pressure and transport are in them. Only R6 to R8 isolate it.
**Limits of R6 to R8:** one simulation, low Reynolds number, shear 3 to 5 times stronger than in a log layer. In a channel at Re_tau 180, R6 and R7 hold in the buffer layer only (section 4, item 6).

## 2. Measured pressure-strain and dissipation tensors

| Held | Slow and rapid apart? | Use |
|---|---|---|
| Lee, Kim & Moin 1990, homogeneous shear, HOM25 | **yes, the only one** | C |
| Hoyas & Jimenez channels, Re_tau 550 to 2000; Sillero boundary layer (budgets by component) | no | C (channel rows' flows: seen) |
| Lee & Moser, Hoyas & Oberlack Couette budgets | no | S |
| Kasagi rotating channel, Ro about 0.15 (not committed: rights reserved) | no | S |

| Lacking, by name | Would test | Status |
|---|---|---|
| Brethouwer 2005, J. Fluid Mech. 542: homogeneous shear with spanwise rotation, pressure-strain and correlations | R6, R7 with Om | open copy seen at kth.se, not read |
| Okamoto 2014, J. Fluid Sci. Technol.: homogeneous shear with **streamwise** rotation, pressure-strain | the pipe without its walls | journal is open; not read |
| Mansour, Kim & Moin 1988: channel budgets, slow and rapid split | R6, R7 at S k/eps 3 to 4 | from memory; not opened. The split was read in Gerolymos et al. 2013 instead |
| Rogers, Moin & Reynolds 1986 report (TF-25): split in moderate shear | the same | open, not read |
| Jacquin et al. 1990; Morinishi et al. 2001; Yang & Domaradzki 2004: decay under rotation | R2, R13 | from memory |
| Le Penven, Gence & Comte-Bellot 1985; Choi & Lumley 2001: return to isotropy | R13 | from memory |

## 3. Every form tried, against them

p pass, **F** fail, - untested. R6 and R7 are judged by algebra: what the form can give, not a run.

| Form (record) | R4 | R5 | R6 | R7 | R8 | R9 | R10 | R11 | R14 or a log layer | R17, R18 |
|---|---|---|---|---|---|---|---|---|---|---|
| Rotta, LRR-IP, SSG, elliptic blending: slow term a function of b (S-RSM, S-PHI, S-TERM, S-PIPE-TZ) | p (set on it) | p | **F** | **F** | - | - | - | **F** convex | near | **F** |
| Turning factor chi, Rayleigh-frequency rate, elongation factor (inventor, 12-22) | - | - | - | **F** | - | - | - | **F** | - | **F** one of the two |
| Equal rate, isotropic return (LOOP2, 5, 7; S-RDT; S-V2-1) | **F** (0.23 k) | p | **F** (1.0) | **F** (0 degrees) | **F** (ww) | - | - | 2 of 6 | - | **F** |
| Rate growing with k_x^2/k^2 (LOOP3) | **F** | **F** | - | - | - | - | - | - | - | - |
| Return with the parents' stress (LOOP8) | **F** | **F** vv | - | - | - | - | - | - | - | - |
| Rate 3 n.R.n/q^2, isotropic return (LOOP4, 11, 12; lineC battery; rival N) | **F** narrowly (0.25 k) | p | **F** (1.4 to 1.6) | **F** (3 degrees) | **F** ww twice | **F** | **F** x3 | p, **F** case E | - | - |
| The same with sizes, one-way cascade (LOOP13, 14) | **F** | p | - | - | - | - | - | - | **F** no log layer | - |
| Triad hand-over with a fixed or own catalyst (LOOPA2 to A4) | near / **F** | **F** vv | - | - | - | - | - | - | - | - |
| Quasi-normal births (LOOPB5) | **F** (0.039) | **F** | - | - | - | - | - | - | **F** | - |
| Anisotropic EDQNM, shear left out of the relaxation (fp28 to 31, box test) | p (-2%) | uu, vv near; **F** ww | - | - | - | - | - | - | - | - |
| White forcing, eddy-viscosity damping (LINSHAPE; I24) | - | **F** uu far too high | - | - | - | - | - | - | - | - |
| Lagrangian closure LRA-T (benched) | - | - | - | - | - | - | - | - | **F** kappa 1.43 to 1.93 | - |
| Non-local rapid pressure on a Rotta slow term (ledger #74, #75; backlog 51) | - | - | **F** | **F** | - | - | - | - | - | - |
| Triad factor with rotation; layer rate Y | untested on all; no shear form | | | | | | | | | |

Of these only #61 (stress a function of S k/eps and P/eps: partial, contradicted by R21) and #74, #75 are in the assumption ledger; the LOOP, line and LRA-T records are in `fp/`. Eddy-viscosity forms (the Principle, Result 61) have no such part and are left out.
R6 and R7 for the equal rate and for 3 n.R.n/q^2 are from the judge's own renewal runs at the HOM25 state (screen-grade). The same runs, isotropic return throughout: a rate that depends on **age** only, falling with age, gives 2.2 to 2.6 and 4 to 6 degrees;
one that depends on **size** only, as size^(-2/3), gives 0.8 and 2 degrees the other way.
R12: only the direction-dependent rate was tested (S-bend pass, overshoot missed). R15, R16, R19, R20, R21: no form has met any of them; most are untested. S-RENEW had not been run when this was written.

## 4. Is there a requirement no form could meet for a structural reason?

1. **In strongly sheared, streaky turbulence, yes, for two classes.** A slow term that is a function of the stress alone can't have the measured axes (R7). One loss rate per unit time for all eddies with isotropic return can't have the measured ratio (R6).
2. **What escapes the first:** dependence on dissipation anisotropy, on the mean gradient, or on history. **What escapes the second:** a common distribution of lives whose rate changes with age.
3. **Earned:** there, the net nonlinear effect removes shear stress faster than the anisotropy held in streaks.
4. **Not earned, and withdrawn:** that direction, size or a non-isotropic return is the missing structure. An age-dependent rate with isotropic return gives part of the effect. The direction law 3 n.R.n/q^2 gives almost none.
5. **Rotation:** no form has a loss that responds to rotation and shear together. The second simulation does not prove that one is needed: the slow term differs widely with rotation, but so do the stresses (`v2_requirements_papers.md`, Part 5).
6. **In a plane channel at Re_tau 180 the test came out undecided** by the criteria fixed beforehand (`v2_requirements_papers.md`, Part 4). The effect is strong in the buffer layer (ratio 5 at y+ 28), gone by about y+ 60 and reversed in the core. From y+ 55 outward S k/eps hardly changes while the ratio halves. So R6 is not a general demand on our flows, and R7 is shown only near the wall. High Reynolds number is untested.
