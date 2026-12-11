# Prior-art report: scale-free Hilbert closure; temporal vs spatial jets and wakes (line `nonlocal`, 2026-12-11, at d0a0988)

Stored verbatim from the `turbmom-prior-art` agent. Sources marked read were opened; the rest are leads.

## Prior-art report: `nonlocal` items (a) Hilbert closure and (b) temporal vs spatial jets (commit d0a0988)

**Scope and limits.** I had no shell, so I could not run `git fetch`. The local `lines/nonlocal/STATE.md` is a stub, so I worked from your brief and the existing `prior_art_reports/nonlocal.md`. I opened PDFs as page images. Anything I did not open is marked as such.

### (a) Scale-free Hilbert closure, −u′v′ = (2κ/π)² H[U]|H[U]|

**Already known?** Partly.
- **Linear version.** Epps & Cushman-Roisin (2018) is the published linear version. I read pp. 1–12 and 17–35; pp. 13–16, the middle of the derivation, are not read.
  - Their 1-D force (eq. 123) is F = (ργu*/π)∫₀^∞ (ū(z′)−ū(z))/(z−z′)² dz′. This is the α = 1 fractional Laplacian.
  - From memory, unverified: in 1-D, (−Δ)^{1/2} = ∂_y H. If that holds, their stress is ∝ γu*·H[U].
  - Your form replaces the imposed γu* with the local quantity (2κ/π)|H[U]|.
- **Quadratic version (closest match).** Cushman-Roisin & Jenkins (2006), Boundary-Layer Meteorology 118, 69–82, doi 10.1007/s10546-005-4133-9, is a quadratic non-local closure with no imposed scale. It is closed access and I did not read it.
  - Epps p. 2 quotes it as F(z) = (ρA/π)∫₀^∞ |u(z′)−u(z)|(u(z′)−u(z))/(z′−z)² dz′.
  - Epps also states that "the solution of F(z)=0 is the logarithmic profile u(z)=ln(z)".
  - It differs from your form: the nonlinearity sits inside the integral rather than as H·|H|. The constant A, its boundary treatment and the paper's uniqueness result are unknown to me.
  - It should be obtained (Wanted list) and tested as published.

**Epps, in detail.**
- **Velocity scale.** u* is imposed: "α = 1 … q = u*" (Table 1, §2.1). C₁ = γu*/π² (eq. 121).
- **Boundary treatment.** §5 preamble, p. 25: "herein we simply truncate the fractional Laplacian to an integration over the fluid domain… proper treatment of the boundary conditions appearing in a future publication." There is no reflection or mirroring.
- **Log law (§5.1, eq. 124).** ln z solves F = 0 "ignoring any boundary conditions (i.e. allowing the fluid to slip along the wall)".
- **κ is not derived.** The force is linear, so the slope of the log is free. In the boundary-layer march (eq. 133), u* is set to the Schlichting value and "the best match … was found by setting γ = 0.192" (p. 28). κ = 0.41 is taken from the law of the wall.
- **Couette (eq. 127, Fig. 3).** The closure gives a double-log core, ū = ln[z/(1−z)]. It is compared with Robertson & Johnson (1970) at Re = 16 500, and the authors call the results "tentative".
- **Not tested** on channel, pipe or free shear flows.

**Song & Karniadakis** (arXiv 2018, pp. 1–6 read; Entropy 2021, read through a fetch summary).
- **Closure.** A one-sided Caputo derivative from the wall, ν(y)D_y^{α(y)}U, with α(0) = 1 and 0 ≤ α ≤ 1 (eq. 1), and ν(y) = fΓ(2−α)Re_τ^{−α}V/u_τ (eq. 2). α(y⁺) is fitted to channel DNS from Re_τ 180 to 5200.
- **Couette.** Epps's double-log "is unable to capture the correct mean velocity" near the wall (p. 4).
- **Pipe.** There is "a slight discrepancy at the centerline" at low Re, attributed to the defect law failing below Re_τ ≈ 5000 (p. 4).
- **Their criticism of Epps.** It is "only valid in an open domain and thus ignores … non-local boundary conditions" (p. 2).
- **Chen's model** is a fixed (−Δ)^{1/3} (their eq. 5). Chen (2005) itself was not read.

**Not read:** Mehta (2021, abstract only: one-sided and two-sided forms, "less 1% error", channel, pipe and Couette), Egolf, Samiee/Zayernouri.

**What looks untried** (moderate confidence):
- An H|H| (Hilbert-squared) form.
- Even mirroring through the walls.
- κ fixed by the constant rather than fitted.
- Any order-1 fractional closure tested on free shear flows or on pipe versus channel.
- I found no paper that uses a Hilbert transform of U as a stress closure.

### (b) Temporal vs spatial jets and wakes

**Equivalence is stated only for small-deficit wakes.**
- Ghosal & Rogers (1997), p. 1730: the temporal wake "becomes equivalent to the physically more relevant spatially developing wake in the limit of a small wake deficit". The conserved integral differs: the mass-flux deficit (eq. 1) in the temporal wake against the momentum-flux deficit (eq. 2) in the spatial one, with μ* ≈ U∞μ only when δU ≪ U∞.
- Their abstract adds that "non-unique self-similar states, characterized by different spreading rates and turbulent statistics, are possible."
- The unforced and weakly forced temporal wakes of Moser, Rogers & Ewing have different growth rates and Reynolds-stress levels (p. 1730).
- For jets I found no stated equivalence. In the temporal jet the volume flux q is constant and E = 0 (van Reeuwijk & Holzner, §2.1, §3), so b ∝ √t.

**Measurements.**
- **Temporal plane jet** (van Reeuwijk & Holzner, Re 5000, Re_λ ≈ 100):
  - The peak u′v′/û² is about 0.04 (Fig. 4c; read off the plot).
  - The mean profile agrees with the spatial-jet data of Gutmark & Wygnanski and Ramaprian & Chandrasekhara (Fig. 4b).
  - §4.1, p. 10: "variations in the growth rate of b between different simulations upon variation of the initial conditions… may point to non-universal self-similar behaviour."
- **Spatial plane jet DNS** (Stanley, Sarkar & Mellado 2002):
  - K₁u = 0.092 over x/h 6–12 (eq. 5.2, Table 2), "somewhat lower" than experiments at 0.100–0.118.
  - Domain only to x/h = 12, Re_δU ≤ 4838.
  - Entrainment velocity V/ΔU_c ≈ −0.045 at the edge (Fig. 9b).
  - The authors say the "initial fluctuation intensities… are somewhat high" (p. 390).
  - There is no comparison with a temporal jet.

**Explanations in the literature.**
- Found:
  - Initial conditions (van Reeuwijk & Holzner; Ghosal & Rogers; George 1989, cited by both).
  - The neglected streamwise evolution of the mean velocity in temporal models (a UCSD thesis, search snippet only, unverified).
- Not found: any published attribution of a temporal-versus-spatial difference in ν_t to axial strain or to the entrainment velocity V.

**Closures sensitised to strain.**
- Hanjalić & Launder (1980), J. Fluids Eng. 102, 34–40, doi 10.1115/1.3240621, "Sensitizing the dissipation equation to irrotational strains". Only the index entry was seen; not read.
- Bradshaw's extra strain rates and Rodi's planar/axisymmetric and weak-shear corrections: not opened.

**Not read:** da Silva & Pereira 2008, Gampert et al., Moser et al. 1998 (already in Drive), Rogers & Moser against Bell & Mehta, Cimarelli 2021.

**What looks untried** (low-to-moderate confidence): a direct comparison of ν_t/(U_s b) between temporal and spatial plane jets on the same profile.

### Sources
- Epps & Cushman-Roisin 2018: https://arxiv.org/abs/1803.05286
- Song & Karniadakis: https://arxiv.org/abs/1808.10276 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC8234867/
- van Reeuwijk & Holzner: https://arxiv.org/abs/1304.0476
- Ghosal & Rogers 1997: https://ghosal.mech.northwestern.edu/ghosal_rogers_pof97.pdf
- Stanley et al. 2002: https://maeresearch.ucsd.edu/groups/cfdlab/cfdpapers/Stanley_etal_JFM_2002.pdf
- Mehta (abstract only): https://arxiv.org/abs/2105.03646

### Papers to register
For the existing Epps2018 and vanReeuwijk2014 rows, update only the "Used for" column as shown below.
```
| Epps2018 | Epps, B. P. & Cushman-Roisin, B. (2018). Turbulence modeling via the fractional Laplacian. arXiv:1803.05286 (submitted to JFM) | arXiv:1803.05286 | prior_art (nonlocal): α=1 closure, truncated-domain BC, γ=0.192 fitted; pp. 1–12, 17–35 read | ? |
| Song2018 | Song, F. & Karniadakis, G. E. (2018). A universal fractional model of wall-turbulence. arXiv:1808.10276 | arXiv:1808.10276 | prior_art (nonlocal): variable-order Caputo, α(y+) fitted; pp. 1–6 read | ? |
| Song2021 | Song, F. & Karniadakis, G. E. (2021). Variable-order fractional models for wall-bounded turbulent flows. Entropy 23(6), 782 | 10.3390/e23060782; https://pmc.ncbi.nlm.nih.gov/articles/PMC8234867/ | prior_art (nonlocal): read via fetch summary | ? |
| Ghosal1997 | Ghosal, S. & Rogers, M. M. (1997). A numerical study of self-similarity in a turbulent plane wake using large-eddy simulation. Phys. Fluids 9(6), 1729–1739 | https://ghosal.mech.northwestern.edu/ghosal_rogers_pof97.pdf | prior_art (nonlocal b): temporal≡spatial wake only at small deficit; non-unique similarity states | ? |
| Stanley2002 | Stanley, S. A., Sarkar, S. & Mellado, J. P. (2002). A study of the flow-field evolution and mixing in a planar turbulent jet using direct numerical simulation. J. Fluid Mech. 450, 377–407 | 10.1017/S0022112001006644; https://maeresearch.ucsd.edu/groups/cfdlab/cfdpapers/Stanley_etal_JFM_2002.pdf | prior_art (nonlocal b): K1u=0.092, x/h 6–12; R79, R83, R85, D19 | ? |
| vanReeuwijk2014 | (existing row) | arXiv:1304.0476 | add: prior_art (nonlocal b): growth rate depends on initial conditions (§4.1); pp. 1–10 read | ? |
```
Wanted, not read: Cushman-Roisin & Jenkins (2006), Boundary-Layer Meteorology 118, 69–82, doi 10.1007/s10546-005-4133-9 (closed access); Hanjalić & Launder (1980), doi 10.1115/1.3240621.
