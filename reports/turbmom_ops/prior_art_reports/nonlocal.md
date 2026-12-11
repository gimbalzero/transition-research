# Prior-art report: line `nonlocal` (2026-12-11, charter at 80acce4)

Stored verbatim from the `turbmom-prior-art` agent. Leads, not verified facts: items marked unverified or abstract-only must be read before they are cited in a derivation.

## Prior-art report: line `nonlocal` (charter at 80acce4, `/home/user/transition-research/reports/turbmom_ops/lines/nonlocal/CHARTER.md`)

Statements I did not check against a source this session are marked "unverified". I could not open Hamba (2005), Egolf's Phys. Rev. papers, Prandtl (1942), Rotta, Kraichnan's text or Stull's text.

### Already known?
Yes, the general statement is published, and one paper makes almost exactly the charter's claim.

- **Exact kernel form.** τ = ∫K·∇U is Kraichnan (1987) and Hamba (2004, 2005, Green's function, channel DNS). It is the same object as the macroscopic forcing method (MFM) of Mani and Park (2021).
- **Closest match: Villermaux (2025), "The nonlocal nature of the Reynolds stress", C. R. Mécanique 353, 879-899, CC BY (read in full).** One nonlocal closure is applied to the plane jet, round jet, temporal and spatial mixing layers, plane wake, boundary layer, and channel/pipe.
- **Other unified claims.** Egolf's difference-quotient model (DQTM, 1994 onward) and the fractional closures.

### In what form
- **Villermaux.** −u′v′ = ṽ ℓ ∂u/∂y, with ṽ a spatial average of u.
  - Jets: ṽ = (1/y)∫₀^y u dy′ (area average for the round jet), ℓ = a·x. Profiles are Gaussian.
  - Mixing layers and wake: the integral runs from y to infinity, so ṽ ≈ Δu/2 or the centreline deficit.
  - a per flow: round jet about 0.004; temporal mixing layer 0.0032; spatial mixing layer 0.00257; wake 0.011·C_D/2; no plane-jet value is given.
  - Argued ℓ ≈ L/(10π) = 0.031 L.
  - Wall: ℓ = y exactly; ṽ = (1/2ℓ)∫(u(y+ξ) − u(y))dξ ≈ ℓ²u″/6, giving κ = 6^(−1/2) = 0.41.
- **Park and Mani (channel, Re_τ 180, MFM).** The shear kernel D₂₁₂₁ is "relatively local": at y = 0.5h the peak is 0.53 and the width to one third of the peak is 0.12h. The local leading-order RANS reproduces the mean flow to 99%. Normal-stress kernels are highly non-local. Width against wall distance is not reported.
- **Liu et al. (2024, adjoint MFM, Re_τ 180, one height at 0.435h).** Kernel width is O(h), and a local approximation is "inappropriate". The two Stanford papers differ in emphasis.
- **Hamba (2025, scalar kernel, Re_τ 180).** Narrow near the wall, about ±0.5h wide at the centre, vanishing at the walls. Modelled as a Gaussian times a scale-space energy density, with C_ωG = 0.46, C_s = 1.3 and inputs K and ε. No width scaling law is stated.
- **Shirian and Mani (isotropic turbulence).** D̂(k) = D/√(1 + l²k²); for momentum D = 0.43-0.47 u_rms·l_eddy and l = 0.59-0.76 l_eddy, with l_eddy = u_rms³/ε. Applied to the round jet against Hussein et al. (1994) using Prandtl mixing-length scaling for D and l; described as much better than the local model, with no error metric.
- **Egolf DQTM (Egolf and Hutter 2021).** τ₂₁ = σρ(x₂ − x₂min)(ū₁ − ū₁min)(ū₁max − ū₁)/(x₂max − x₂). The value of σ is not given there. Solutions are claimed for the cylinder wake, round jet, Couette flow, Poiseuille core and wall flow.
- **Fractional closures.**
  - Chen (2005 preprint): fixed 2/3-order Laplacian.
  - Epps and Cushman-Roisin: order-α fractional Laplacian; α = 1 with velocity scale u_τ gives the log law.
  - Song and Karniadakis; Mehta: variable order α(y⁺) fitted to DNS for channel, pipe and Couette flow.
- **Di Leoni et al. (2021).** Best fractional order 0.5 in isotropic turbulence and about 0.2 for streamwise correlations in the channel.

### Which kernels scale with wall distance
- Villermaux sets ℓ = y by fiat.
- The DQTM length is x₂ − x₂min, which is the wall distance in a wall flow.
- Song and Karniadakis and Mehta use α as a function of y⁺.
- Hamba's measured width grows away from the wall.
- I found no demonstration that a kernel width set by a flow quantity alone recovers the log law with κ. Epps's α = 1 result is the nearest; I did not read its derivation or boundary treatment (page truncated).
- Unverified, textbook: any k^(3/2)/ε-type width is proportional to y in the log layer, so the two cannot be told apart there.

### Known failures and criticisms
- **Villermaux.** Integration bounds are chosen per flow, a differs per flow, and the wall is a "special case". No spreading rates are predicted (a is fitted), and there is no round-to-plane ratio.
- **DQTM.** I found no independent test; agreement is stated qualitatively by its authors.
- **Shirian and Mani.** They say the operator is "unlikely to be universal", and its symmetric kernel cannot represent one-sided influence.
- **Fractional models.** α is fitted pointwise, is "not unique for different flows" (Mehta), and no free-shear test exists.
- **Separated flow (Park, Liu and Mani, Re_θ 350, abstracts only).** Local anisotropic eddy viscosity improves RANS, but "non-negligible errors" remain from non-locality.

### What is untried (moderate confidence; a few hours of search)
- One kernel with one constant set tested on the plane-jet/round-jet pair or the wake-to-jet ratio.
- Any non-local model tested on adverse-pressure-gradient layers or on recovery after reattachment.
- Measured momentum kernels above Re_τ 180, or in jets, wakes or mixing layers.
- A flow-derived width passing the channel entry exam without wall distance.

Not checked: Prandtl's 1942 extended mixing length beyond Hutchinson et al. (2021, plane far wake only), Rotta, and Stull's transilient matrices (atmospheric; Ebert, Schumann and Stull 1989 measured them from LES, seen in a search snippet only).

### Sources
- Villermaux 2025: https://doi.org/10.5802/crmeca.316. PDF saved at `/root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797010102584-4mtv0s.pdf`.
- Park and Mani: arXiv:2108.10898.
- Liu, Schäfer, Bryngelson, Zaki and Mani: arXiv:2310.08763.
- Shirian and Mani: arXiv:1905.08379.
- Mani and Park: arXiv:1905.08342.
- Liu, Williams and Mani (scalar, matched-moment-inverse model): arXiv:2111.03914.
- Liu thesis: https://purl.stanford.edu/hy912mx4197.
- Hamba 2025: doi 10.1017/jfm.2025.10221.
- Egolf and Hutter 2021: https://doi.org/10.3390/fluids6110414.
- Epps and Cushman-Roisin: arXiv:1803.05286.
- Song and Karniadakis: arXiv:1808.10276.
- Mehta: arXiv:2105.03646.
- Di Leoni et al.: arXiv:2006.02280.
- Chen: arXiv:nlin/0511066.
- Kraichnan 1987: https://www.complex-systems.com/abstracts/v01_i04_a14/.
- Hutchinson et al.: arXiv:2101.08550 (already registered).

### Papers to register
Mani2021 and Hutchinson2021 already exist; add the arXiv ID to Mani2021. New lines:

```
| Villermaux2025 | Villermaux, E. (2025). The nonlocal nature of the Reynolds stress. C. R. Mécanique 353, 879–899 (CC BY 4.0) | 10.5802/crmeca.316 | prior_art (nonlocal line): closest published form | ? |
| Park2024 | Park, D. & Mani, A. (2024). Direct calculation of the eddy viscosity operator in turbulent channel flow at Re_τ = 180. J. Fluid Mech. 998 (article no. unverified) | arXiv:2108.10898 | prior_art (nonlocal): measured kernel | ? |
| Liu2024 | Liu, J., Schäfer, F., Bryngelson, S. H., Zaki, T. A. & Mani, A. (2024). Targeted computation of nonlocal closure operators via an adjoint-based macroscopic forcing method. Phys. Rev. Fluids 9, 094606 | arXiv:2310.08763 | prior_art (nonlocal) | ? |
| Liu2021 | Liu, J., Williams, H. & Mani, A. (2021). A systematic approach for obtaining and modeling a nonlocal eddy diffusivity. details? | arXiv:2111.03914 | prior_art (nonlocal; abstract only) | ? |
| Shirian2022 | Shirian, Y. & Mani, A. Eddy diffusivity operator in homogeneous isotropic turbulence. Phys. Rev. Fluids (2022; volume unverified) | arXiv:1905.08379 | prior_art (nonlocal): kernel form, round jet | ? |
| Hamba2005 | Hamba, F. (2005). Nonlocal analysis of the Reynolds stress in turbulent shear flow. Phys. Fluids 17, 115102 | doi? | prior_art (nonlocal); wanted, not read | wanted |
| Hamba2025 | Hamba, F. (2025). Analysis and modelling of non-local eddy diffusivity in turbulent channel flow. J. Fluid Mech. 1012, A21 | 10.1017/jfm.2025.10221 | prior_art (nonlocal) | ? |
| Kraichnan1987 | Kraichnan, R. H. (1987). Eddy viscosity and diffusivity: exact formulas and approximations. Complex Systems 1, 805–820 | https://www.complex-systems.com/abstracts/v01_i04_a14/ | prior_art (nonlocal; abstract only) | ? |
| Egolf2021 | Egolf, P. W. & Hutter, K. (2021). A constitutive equation of turbulence. Fluids 6(11), 414 | 10.3390/fluids6110414 | prior_art (nonlocal): DQTM as published | ? |
| Egolf1994 | Egolf, P. W. (1994). Difference-quotient turbulence model: a generalization of Prandtl's mixing-length theory. Phys. Rev. E 49, 1260–1268 | doi? | prior_art (nonlocal); wanted, not read | wanted |
| Epps2018 | Epps, B. P. & Cushman-Roisin, B. (2018). Turbulence modeling via the fractional Laplacian. arXiv:1803.05286 | arXiv:1803.05286 | prior_art (nonlocal; first half read) | ? |
| Song2018 | Song, F. & Karniadakis, G. E. (2018). A universal fractional model of wall-turbulence. arXiv:1808.10276 | arXiv:1808.10276 | prior_art (nonlocal; abstract only) | ? |
| Mehta2021 | Mehta, P. P. (2021). Fractional models of Reynolds-averaged Navier-Stokes equations for turbulent flows. arXiv:2105.03646 | arXiv:2105.03646 | prior_art (nonlocal) | ? |
| DiLeoni2021 | Clark Di Leoni, P., Zaki, T. A., Karniadakis, G. & Meneveau, C. (2021). Two-point stress–strain-rate correlation structure and non-local eddy viscosity in turbulent flows. J. Fluid Mech. (volume unverified) | arXiv:2006.02280 | prior_art (nonlocal; abstract only) | ? |
| Chen2005 | Chen, W. (2005). Fractional and fractal derivatives modeling of turbulence. Preprint | arXiv:nlin/0511066 | prior_art (nonlocal; abstract only) | ? |
```
