## Prior art: backlog I13, energy-limited parcel excursion length (checked 2026-12-12, origin/main, read only)

**Already known?** Partly. The parcel length is published, but only for the atmosphere:
- Bougeault & Lacarrère 1989 (BL89) uses buoyancy as the brake.
- Rodier et al. 2017 add a shear brake to BL89, with C0 = 0.5 fitted to two neutral LES runs. Their combination rule is a power average of l_up and l_down, not the minimum. They report little sensitivity to that choice.

I found no application of a BL89-type length, or of a length defined as "the distance over which U changes by c·√k", to channels, pipes, Couette flow, separated flows, jets, wakes or mixing layers. The search was moderate: four queries. The closest engineering relatives are:
1. **Prandtl's finite-displacement mixing length.** The extended model expands Δu over the displacement, Δu = ℓ′U′ + ½ℓ′²U″, which gives ν_t = ℓ1²√(U′² + ℓ2²U″²). ℓ1 and ℓ2 are prescribed moments of the displacement, not unknowns. Hutchinson et al. 2021 applied it to the plane far wake, with K̃2 ≈ 0.375; the solution breaks down for K̃2 > 0.5. It is the same curvature cure for the centreline that the charter uses at the channel centre.
2. **Egolf's difference-quotient model (DQTM).** τ = σρ λ_T (U − U_min)(U_max − U)/(y_max − y): a velocity difference over a span fixed by the flow's extrema, zero-equation. Published for the cylinder wake (order-of-magnitude agreement only), the round jet, plane Couette flow (Egolf & Weiss 1995, PRL 75:2956) and the channel core (Egolf & Weiss 2000, PRE 62:553).
3. **The von Kármán length κ|U′/U″|.** It also needs no wall distance. Menter & Egorov's SAS takes it from Rotta's length equation. Unverified: it vanishes at the channel centre and diverges at inflection points.
4. **Heisel et al. 2020 (JFM 887 R1), uniform momentum zones.** In the log region the jump across a zone is ΔU_m ≈ 1.7 u_τ, the thickness is H_m ≈ 0.75z, and ΔU_m/H_m ≈ u_τ/(κz). Above z/δ ≈ 0.5, H_m stops growing with z and the jump falls toward u_τ. My arithmetic, unverified: with √k ≈ 2.1–2.3 u_τ this gives c ≈ 0.75–0.8.
5. **Bernard & Handler 1990 (JFM 220).** Particle paths in channel DNS show that displacement transport dominates, but the displacement is not fixed and momentum is not conserved along the path.
6. **Labarre et al. 2025.** A wall-geometry PDE length. It does not use velocity at all and was tested only on channel and pipe.

**In what form.**
- In BL89, l_up and l_down are the distances a parcel with energy e travels before buoyancy removes that energy.
- Rodier's shear term is ∫C0√e S dz′ (scout reading; the equations were lost in my fetch).
- Constants in Rodier 2017: C0 = 0.5, C_m = 0.126, C_h = 0.143, C_ε revised from 0.85 to 0.34.
- Neutral uniform-shear limit: l = √e/(C0 S). My arithmetic: −uv/e = C_m/C0 = 0.25.

**Known failures and criticisms.**
- BL89 in neutral flow: l_up reaches the model top. Rodier calls this "physically not acceptable"; Honnert et al. 2021 say BL89 "is infinite for neutral cases".
- BL89 overestimates mixing in stable boundary layers (boundary-layer height too high by 35–52%).
- Near the ground, Meso-NH still applies the Redelsperger et al. 2001 correction in the first 25 m. Honnert et al. 2021 cap their length by the distance to the surface. So in practice the wall is not handled through U = 0 alone. No published test of that claim was found.
- In the grey zone, RM17 suppressed resolved TKE in the neutral MUST case, and BL89 and RM17 gave too shallow a layer in CONSTRAIN.
- Gradient-transport criticism (unverified, from memory): Tennekes & Lumley 1972 §2.4 and Corrsin 1974 argue that the displacement is not small compared with the scale over which U varies.
- No literature found on κ selection, the channel centre, the Couette core or post-reattachment behaviour for this length.

**What is untried, as far as I can tell.** All of the following: an implicit span defined by ΔU = c√k with k transported; one-sided lengths combined with no wall distance; and any test on a wall flow, Couette flow, separation or free shear. My confidence is moderate. I did not read BL89 itself or Lenderink & Holtslag 2004, and I did not search the Egolf–Hutter 2020 book.

**Sources**
- [Rodier, Masson, Couvreux, Paci 2017, Front. Earth Sci. 5:65](https://www.frontiersin.org/articles/10.3389/feart.2017.00065/full)
- [Honnert, Masson, Lac, Nagel 2021, Front. Earth Sci. 8:582056](https://www.frontiersin.org/articles/10.3389/feart.2020.582056/full)
- Bougeault & Lacarrère 1989, Mon. Weather Rev. 117:1872–1890. Not read; no open copy found.
- [Egolf & Hutter 2021, Fluids 6:414](https://www.mdpi.com/2311-5521/6/11/414). Egolf & Weiss 1995 and 2000 were not read; their content is as reported in this review.
- [Hutchinson, Hale, Born, Mason 2021, Proc. R. Soc. A, arXiv:2101.08550](https://ar5iv.labs.arxiv.org/html/2101.08550)
- [Heisel, de Silva, Hutchins, Marusic, Guala 2020, JFM 887 R1, arXiv:1912.02208](https://ar5iv.labs.arxiv.org/html/1912.02208)
- [Bernard & Handler 1990, JFM 220:99–124 (open PDF)](https://terpconnect.umd.edu/~bernard/research/bernardhandler.pdf). Abstract only.
- [Labarre et al. 2025, arXiv:2501.03706](https://arxiv.org/html/2501.03706v1)
- [ANSYS CFX theory guide, SAS](https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/cfx_thry/thry_turb_sas.html). Secondary source for the von Kármán length.

**Papers to register**
```
| Bougeault1989 | Bougeault, P. & Lacarrère, P. (1989). Parameterization of orography-induced turbulence in a mesobeta-scale model. Mon. Weather Rev. 117, 1872–1890 | doi? | prior_art (I13); not read | wanted |
| Rodier2017 | Rodier, Q., Masson, V., Couvreux, F. & Paci, A. (2017). Evaluation of a buoyancy and shear based mixing length for a turbulence scheme. Front. Earth Sci. 5:65 | 10.3389/feart.2017.00065 | scout I13; prior_art (I13) | open: https://www.frontiersin.org/articles/10.3389/feart.2017.00065/full |
| Honnert2021 | Honnert, R., Masson, V., Lac, C. & Nagel, T. (2021). A theoretical analysis of mixing length for atmospheric models from micro to large scales. Front. Earth Sci. 8:582056 | 10.3389/feart.2020.582056 | prior_art (I13) | open |
| Egolf2021 | Egolf, P. W. & Hutter, K. (2021). A constitutive equation of turbulence. Fluids 6, 414 | 10.3390/fluids6110414 | prior_art (I13) | open: https://www.mdpi.com/2311-5521/6/11/414 |
| EgolfWeiss1995 | Egolf, P. W. & Weiss, D. A. (1995). Model for plane turbulent Couette flow. Phys. Rev. Lett. 75, 2956–2959 | doi? | prior_art (I13); not read | wanted |
| EgolfWeiss2000 | Egolf, P. W. & Weiss, D. A. (2000). Phys. Rev. E 62, 553 (plane Poiseuille core, DQTM) | doi? | prior_art (I13); not read | wanted |
| Heisel2020 | Heisel, M., de Silva, C. M., Hutchins, N., Marusic, I. & Guala, M. (2020). On the mixing length eddies and logarithmic mean velocity profile in wall turbulence. J. Fluid Mech. 887, R1 | 10.1017/jfm.2020.23 | scout; prior_art (I13) | open: arXiv:1912.02208 |
| BernardHandler1990 | Bernard, P. S. & Handler, R. A. (1990). Reynolds stress and the physics of turbulent momentum transport. J. Fluid Mech. 220, 99–124 | 10.1017/S0022112090003202 | prior_art (I13) | open: https://terpconnect.umd.edu/~bernard/research/bernardhandler.pdf |
| Labarre2025 | Labarre, V., Josserand, C., Le Berre, M., Monchaux, R., Pastur, L. & Pomeau, Y. (2025). A mixing length model for arbitrary geometry: the case of parallel flows. EPL | 10.1209/0295-5075/adea91 | prior_art (I13) | open: arXiv:2501.03706 |
```
Hutchinson2021 is already registered; add arXiv:2101.08550 / 10.1098/rspa.2020.0875 to its entry.
