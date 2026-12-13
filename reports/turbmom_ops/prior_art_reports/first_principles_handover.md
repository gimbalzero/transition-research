# Prior art (AFTER): first-principles hand-over models, owner sandbox (2026-12-13)

Stored verbatim. Commit checked: 298e279.

PRIOR-ART REPORT, stage AFTER: first_principles hand-over models (NOTES.md, LOOP2/4/5/7/8_FREEZE.md @298e279)

The LOOP8 log (fp12_handover_memory.log) is empty, so only the LOOP8 idea is rated, not a result. novelty.md has no BEFORE row for this item, so there is nothing to compare against.

**1. Already known?** Largely yes.
- **Van Slooten & Pope 1997** (read in full, pp. 1-14, model and homogeneous results). The "u-e" model uses exact RDT Kelvin modes as stochastic particles. Its "Iso" model adds isotropic diffusion of the wavevector direction e on the unit sphere at rate a_e·ε/k. The velocity is projected so that it stays perpendicular to e. This is the same as our model except that ours uses Poisson jumps instead of diffusion. Constants are calibrated: Iso a_e = a_u = 0.3. Table I gives uu/q² 0.556, vv/q² 0.130, ww/q² 0.313, -uv/q² 0.156 (Lang model: 0.527 / 0.202 / 0.270 / 0.165), against Rogers-Moin-Reynolds -uv/q² 0.158. Known failures: Iso splits vv and ww wrongly and is "not recommended". Rotating shear is right only qualitatively. The energy growth is too fast because of the ε equation.
- **IPRM** (Kassinos & Reynolds 1996, through Campos, Duraisamy & Iaccarino 2016; that paper read pp. 1-11 and 20-27). RDT plus "slow rotational randomisation", which randomises u in the plane perpendicular to n at rate C1 = (8.5/τ)·O·f_pq n_p n_q (circulicity f, not R). It also adds augmented gradients C/τ·r·d with constants 2.2/2.2, and τ is tied to ε. Read off its pure-shear figure: r11 ≈ 0.57, r22 ≈ 0.17, r33 ≈ 0.26, r12 ≈ -0.16.
- **Weinstock 2013, JFM 727, 256** (erratum: JFM 851, 2018, DOI 10.1017/jfm.2018.550; abstract only). It is RDT plus a "spectral Rotta" term linear in spectral anisotropy, solved "in terms of the RDT solution", and it determines the nonlinear growth rate. As far as the abstract shows, this has the structure of LOOP2/5 (uniform relaxation of the directional spectrum toward isotropy, solved by an exponential weight on the RDT propagator). I have not seen its constants or its b_ij.
- **Sapsis & Majda 2013 PNAS / Physica D** (PNAS through a summary of the PMC page). Energy-conserving split of the nonlinear flux into extra damping plus additive noise, calibrated to the equilibrium statistics. Tested on Lorenz-96 and a baroclinic model, not shear turbulence. Majda 2015 was not opened.
- **Mons, Cambon & Sagaut 2016** and **Briard, Gomez, Mons & Sagaut 2016 (J. Turbul.)**: snippets only; HAL was blocked. EDQNM plus a model for the slow pressure-strain, giving exponential growth in shear. Zhu et al. 2019 need Weinstock's return-to-isotropy term to get that growth.
- **Townsend 1980, JFM 98, 171** (abstract only). RDT plus eddy viscosity plus an effective distortion history. It reproduces the curved mixing layer qualitatively. Maxey 1982 (abstract only): RDT with an "effective strain".

**2. Curved or rotating shear.** I found no test of any of these models on Holloway & Tavoularis.

**3. The three ingredients.**
- (a) Maximum-growth selection of the rate: nothing found. Nearest in spirit is Malkus-type maximum transport or marginal stability (from memory, unverified).
- (b) Renewal closed form: something close. Weinstock 2013 appears to be equivalent (abstract only). Mann 1994 (RDT with an eddy lifetime, Γ fitted) is a deterministic-lifetime cousin (snippet).
- (c) Birth with P R P: something close. In the Van Slooten-Pope Iso model each particle inherits its own velocity projected onto the new direction. The IPRM projects onto the plane perpendicular to n. Quasi-normal input terms of the form P·Φ·P: memory, unverified. Weighting births by n·R·n: not found. The direction-dependent rate of LOOP4 resembles the IPRM's f_pq n_p n_q rate, and Kraichnan's sweeping decorrelation |k|(n·R·n)^½ (memory, unverified).

**4. Rotta constant from a two-point closure.**
- Weinstock 1981 (JFM 105, 369; abstract): gives a formula for C_xz in terms of the spectra. It is sensitive to the short-wavelength part of the spectrum and depends on Re below about 30.
- Weinstock 1982 (JFM 116; abstract): C_ii depends on the inertial range, and a linear Rotta term "does not always exist".
- Herring 1974 (snippet): DIA gives a near-linear relaxation and an analytic estimate of the Rotta rate.
- Schumann & Patterson 1978 (abstract): Rotta's model is valid at small anisotropy.
- I verified no numerical derived value. Our a = 1.8 equals the LRR C1 (memory, unverified), so it is a calibrated constant, not a derived one.

**5. Ratings**
- LOOP2/5 core: N1, low confidence (Weinstock 2013 and the Van Slooten-Pope Iso model).
- LOOP7: N1 (Rotta-type ε/k rate, the same scaling as Van Slooten-Pope).
- LOOP4: N2.
- LOOP8 / (c): N2.
- (a): N2, nearest work not excluded.
- (b): N1, low confidence.
- The negatives (shear stress low; maximum growth fails on destabilising curvature): N2, nearest work not excluded.

**Sources.** Van Slooten & Pope 1997, Phys. Fluids 9, 1085, https://tcg.mae.cornell.edu/pubs/VanSlooten_P_PF_97.pdf (read). Campos, Duraisamy & Iaccarino 2016, PRF 1, 064404, https://link.aps.org/accepted/10.1103/PhysRevFluids.1.064404 (read in part). Sapsis & Majda 2013 PNAS, https://pmc.ncbi.nlm.nih.gov/articles/PMC3752260 (summary). Everything else: abstracts or snippets, as marked above.

**Papers to register**
| VanSlootenPope1997 | Van Slooten, P. R. & Pope, S. B. (1997). PDF modeling for inhomogeneous turbulence with exact representation of rapid distortions. Phys. Fluids 9, 1085 | https://tcg.mae.cornell.edu/pubs/VanSlooten_P_PF_97.pdf | prior_art first_principles (read) | open |
| CamposDuraisamyIaccarino2016 | Campos, A., Duraisamy, K. & Iaccarino, G. (2016). Eulerian formulation of the interacting particle representation model of homogeneous turbulence. Phys. Rev. Fluids 1, 064404 | https://link.aps.org/accepted/10.1103/PhysRevFluids.1.064404 | prior_art first_principles (partial) | open |
| KassinosReynolds1996 | Kassinos, S. C. & Reynolds, W. C. (1996). A particle representation model for the deformation of homogeneous turbulence. CTR Annu. Res. Briefs, 31-51 | https://ntrs.nasa.gov/citations/19970011284 | prior_art first_principles (not seen) | wanted |
| Weinstock2018Erratum | Weinstock, J. (2018). Erratum. J. Fluid Mech. 851 | 10.1017/jfm.2018.550 | prior_art (page only) | wanted |
| Weinstock1981 | Weinstock, J. (1981). Theory of pressure-strain-rate correlation... Part 1. J. Fluid Mech. 105, 369-395 | — | prior_art (abstract) | wanted |
| Weinstock1982 | Weinstock, J. (1982). Theory of the pressure-strain rate. Part 2. J. Fluid Mech. 116 | — | prior_art (snippet) | wanted |
| Herring1974 | Herring, J. R. (1974). Approach of axisymmetric turbulence to isotropy. Phys. Fluids 17, 859-872 | — | prior_art (snippet) | wanted |
| SchumannPatterson1978 | Schumann, U. & Patterson, G. S. (1978). Numerical study of the return of axisymmetric turbulence to isotropy. J. Fluid Mech. 88 | — | prior_art (abstract) | wanted |
| Townsend1980 | Townsend, A. A. (1980). The response of sheared turbulence to additional distortion. J. Fluid Mech. 98, 171-191 | 10.1017/S0022112080000092 | prior_art (abstract) | wanted |
| Maxey1982 | Maxey, M. R. (1982). Distortion of turbulence in flows with parallel streamlines. J. Fluid Mech. 124 | — | prior_art (abstract) | wanted |
| Mann1994 | Mann, J. (1994). The spatial structure of neutral atmospheric surface-layer turbulence. J. Fluid Mech. 273, 141-168 | 10.1017/S0022112094001886 | prior_art (snippet) | wanted |
| Briard2016JT | Briard, A., Gomez, T., Mons, V. & Sagaut, P. (2016). Decay and growth laws in homogeneous shear turbulence. J. Turbul. 17, 699-726 | — | prior_art (snippet) | wanted |

The existing Weinstock2013 row needs its DOI corrected to 10.1017/jfm.2014.13.

```
NOVELTY
stage: after
rating: N1
confidence: low
depth: shallow
read_in_full: 1
nearest: Van Slooten & Pope 1997 (u-e Iso model: exact RDT plus isotropic wavevector randomisation at a_e eps/k); Weinstock 2013 (RDT plus spectral Rotta, growth rate from the RDT solution)
difference: Poisson jumps instead of diffusion on the sphere; maximum-growth selection of the rate; P R P birth weighted by n.R.n (LOOP8); nearest work not excluded
would_change: Weinstock 2013 full text showing a non-exponential or non-uniform relaxation would move (b) and LOOP2/5 to N2; a published maximum-growth or marginal-stability selection of the scrambling rate would move (a) to N1
```