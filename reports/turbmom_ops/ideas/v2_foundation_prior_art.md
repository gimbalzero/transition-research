<!-- Prior-art report, 2026-12-22, stage before; stored as given. -->
**I did not read the item.** I had no shell, so no `git show`, and `v2_foundation.md` is not in the checkout. I did not fetch it from GitHub, because you barred project details in requests. I rated your five descriptions, not sections 2-5 and 7. Re-check the ratings against the text. I also skipped `requirements.md` and only searched `papers.md` and `prior_art.md`.

**1. Directional closure (D). Overall N2**
- **PRM/IPRM.** Kassinos & Reynolds 1994/96, homogeneous turbulence, exact in rapid distortion. IPRM constants as restated in [CTR 1999](https://web.stanford.edu/group/ctr/ResBriefs99/kassinos.pdf) (read pp. 1-10): C_v=1, C_n=2.2, randomisation 8.5Ω*, C0=3.67, Cs=3.0, CΩ=0.01. It needs a dissipation equation for its time scale.
- **Wave-vector-resolved successor.** [Kassinos 2026](https://arxiv.org/abs/2605.17644) (abstract), homogeneous only.
- **Wall-bounded form.** A moment reduction (Q-tensor), not the directional distribution: Kassinos et al. 2000, IJHFF 21, 599 (abstract).
- **Rotating pipe.** [Poroseva et al., CTR 2000](https://web.stanford.edu/group/ctr/ResBriefs00/poroseva.pdf) (read in full).
  - Constants: C1-C4 = 8.5, 0.2, 0.1, 0.5; Cν=0.22; σQ=1; σε=1.1.
  - Cs varies 1.58-1.65 with Re, and the length scale is a step at y+=60.
  - The developing section needs a Richardson-number term (C_R=2). That term wrongly predicts total suppression when fully developed, so it is dropped there.
  - k is much overpredicted when fully developed. No friction errors are quoted.
- **Untried (medium-low).** Direction-resolved PRM or angle-dependent spectra in wall flows.

**2. Rotation in the nonlinear part (your weak point). N1**
- **Published.** Cambon & Jacquin 1989 (EDQNM1 leaves Ω out of the damping, EDQNM2 includes it); Cambon, Mansour & Godeferd 1997 ([doi](https://doi.org/10.1017/S002211209700493X)); Bellet et al. 2006 (wave-turbulence limit, AQNM). All abstract or secondary here.
- **Form.** [Mahalov & Zhou, ICASE 1996](https://ntrs.nasa.gov/citations/19960008688) (read pp. 1-19): triple decorrelation θ ≈ μ/(μ² + (resonance frequency)²), long-time, for each helical sign combination, with μ the eddy damping. Rotation adds no constant there; anisotropy is neglected in their spectrum step.
- **Constants.** Isotropic damping can use one, tied to Kolmogorov: λ=0.36 for C_K=1.4 ([Baerenzung et al.](https://arxiv.org/abs/0812.1821), tool summary).
- **Return to isotropy.** Mons-Cambon-Sagaut 2016 and Zhu et al. 2019 (homogeneous). Zhu needs a Weinstock hybrid to get exponential growth in non-rotating shear (abstract).
- **One-point version.** Cambon, Jacquin & Lubrano 1992 ([doi](https://doi.org/10.1063/1.858298)), two tensors, "no adjustable constant" (abstract).
- **Rotating pipe.** [Rubinstein & Zhou 2004](https://doi.org/10.1007/s00162-004-0111-y) derive a reduced eddy viscosity from two-point closure, giving laminarisation at rapid rotation (abstract). Constants not seen.

**3. r d(V/r)/dr against rotation alone. N2, low confidence**
- **Published explanations.**
  - Centrifugal or angular-momentum stabilisation (Orlandi & Fatica 1997) and Richardson-number corrections (Bradshaw 1969).
  - Speziale, Younis & Berger 2000 ([doi](https://doi.org/10.1017/S0022112099007600), abstract): swirl is a secondary effect of cubic nonlinearity.
- **V ~ r².** Known (Oberlack 1999). [Xiao et al. 2024](https://arxiv.org/abs/2407.18861) fit an exponent near 2 only around N≈1 (tool summary).
- **Stability.** Pedley 1969 and Mackrodt 1976 treat Poiseuille flow plus solid-body rotation (unstable above Re≈82.9 in the rapid limit), not the turbulent r² swirl.
- **Not found.** Rapid distortion or linear stability with V~r² that isolates this shear. That the shear appears in turbulence production is, I believe, textbook (unverified).

**4. Candidate Y. N2; plain RNL is N0**
- **No mean flow given.** RNL/S3T (Farrell, Ioannou, Gayme), no constants: [Thomas et al. 2014](https://arxiv.org/abs/1402.5059), Couette (pp. 1-6).
- **Failures.** [Bretheim et al.](https://arxiv.org/abs/1412.2299) (read in full) report κ=0.71, B=11.1 at Re_τ 350 and κ=0.77, B=14.0 at 950. Their band-limited fix picks a wavenumber empirically for each Re.
- **Mean flow given.** [Holford et al.](https://arxiv.org/abs/2305.15043) (tool summary): channel only, Cess κ=0.426 and A=25.4 fitted to simulation.
- **Forced 2D/3C.** Works for Couette; reported not to for pipe (snippet).
- **Not found.** One constant set over several flow types with unknown mean.

**5. No-go N1. Rated N1**
- **Who.** Reynolds & Kassinos 1995, Proc. R. Soc. A 451, 87 (abstract): stresses alone are not an adequate basis for rapidly distorted turbulence.
- **How strongly.** Poroseva et al. say accurate treatment of rotation needs D, F and Q* as well, a "minimal set" for one-point closure. This does **not** say that no finite set can serve, and their fourth-order terms are still modelled.
- **Related.** Mishra & Girimaji 2013/2017 (abstracts) argue single-point pressure-strain limits.
- **Not found.** A theorem that no finite one-point state is exactly closed. If your text claims that, treat it as N2.

```
NOVELTY
stage: before
rating: N2
confidence: low
depth: standard
read_in_full: 2
nearest: Kassinos & Reynolds PRM/structure-based model; Poroseva et al. 2000 (rotating pipe)
difference: nearest work not excluded; item text unread; direction-resolved closure in wall/rotating-pipe flows not found
would_change: the item text; or a PRM/angle-dependent spectral solution of a wall-bounded rotating flow (to N1)
```

Read in full: 2 (Poroseva, Bretheim). That is under three, so although I searched at roughly standard depth, **record depth as shallow** if `tools/novelty.py` ties "standard" to three full reads.

**Papers to register**
```
| Poroseva2000 | Poroseva, Kassinos, Langer & Reynolds (2000). Rotating pipe, structure-based model. CTR Briefs 279-290 | https://web.stanford.edu/group/ctr/ResBriefs00/poroseva.pdf | v2 prior art (read) | ? |
| Kassinos1999 | Kassinos & Reynolds (1999). Structure-based modeling for MHD turbulence. CTR Briefs 301- | https://web.stanford.edu/group/ctr/ResBriefs99/kassinos.pdf | v2 prior art (partial) | ? |
| Mahalov1996 | Mahalov & Zhou (1996). Analytical and phenomenological studies of rotating turbulence. ICASE | https://ntrs.nasa.gov/citations/19960008688 | v2 prior art (partial) | ? |
| Rubinstein2004 | Rubinstein & Zhou (2004). Axially rotating pipe, analytical closures. Theor. Comput. Fluid Dyn. 17, 299-312 | 10.1007/s00162-004-0111-y | abstract only | wanted |
| Cambon1992 | Cambon, Jacquin & Lubrano (1992). Phys. Fluids A 4, 812 | 10.1063/1.858298 | abstract only | wanted |
| Thomas2014 | Thomas et al. (2014). RNL plane Couette. Phys. Fluids | arXiv:1402.5059 | v2 prior art (partial) | ? |
```
Bretheim2015 is already listed; change it to "read".
