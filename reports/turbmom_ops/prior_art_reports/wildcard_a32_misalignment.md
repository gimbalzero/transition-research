## Prior art: wildcard-a32-misalignment (stage BEFORE, shallow depth)

I read one source in full: Schmitt 2007, all 11 pages. I read pages 1-8 of Wu, Xiao & Paterson 2018. Everything else comes from abstracts, search snippets or memory, and is marked.

**Already known?** Partly.
- **Misalignment as a diagnostic is published.** Schmitt (2007) defines the indicator ρ_RS = |R:S|/(‖R‖‖S‖), the cosine of a tensor angle. He applies it to channel, Couette, boundary-layer and annular-pipe DNS, to a square-cylinder LES and to experiments on an annular jet with recirculation. His conclusion is that the Boussinesq alignment "is almost never verified". In the channel, ρ_RS falls to about 0.2 at y+ ≈ 10.5 and is poor for 3 < y+ < 70. In the cylinder LES, alignment within π/4 holds only in limited regions.
- **The class-level argument is published, at the opposite limit.** At the point in the annular pipe where S = 0 but R ≠ 0, Schmitt argues that no polynomial nonlinear constitutive equation can be valid there. That is the same logic as the item's: a kinematic limit rules out the whole S,Ω class whatever its coefficients. Schmitt uses S → 0; the item uses Ω → 0.
- **The 2-D reduction behind the item is classical (unverified, from memory).** In 2-D, the in-plane deviator of any S,Ω algebraic closure lies in span{S, SΩ − ΩS} (Pope 1975, JFM 72, 331). The item's r → 0 alignment follows directly from this.
- **Misalignment on periodic hills is published as a stated source of error.** Wu, Xiao & Paterson (2018) split the anisotropy into a part aligned with S, using an "optimal" eddy viscosity ν_t^L = 2 b:S/(‖S‖‖S‖), and a remainder b⊥. They state that the local S,Ω mapping assumes equilibrium and that transport makes it invalid. In the pages I read, they give no angle against r.

**In what form.** The published forms are ρ_RS, the projection ν_t^L, and eigenvector rotation in uncertainty-quantification work (Emory, Larsson & Iaccarino 2013; Iaccarino et al. 2017; both unverified). None of these is the angle Δ conditioned on r < 0.2.

**Known explanations and model families.**
- **Lag and history effects.**
  - Gence & Mathieu (1979) found that after a plane strain the stress axes become the strain axes, and that after a second plane strain with rotated axes the stress axes turn towards the new ones. A secondary source says the realignment takes about one inverse strain rate; I did not see this in the original.
  - Gence & Mathieu (1980) found that the nonlinear terms do not contribute much to rotating the axes.
  - Tucker & Reynolds (1968) did the plane-strain experiments (abstract only).
- **Models that capture the misalignment:**
  - Revell et al. (2006): a transport equation for C_as = a:S/|S| (exact normalisation unverified).
  - Hamlington & Dahm (2008): an effective strain built from the strain history.
  - Olsen & Coakley (2001): a lag model (title unverified).
  - Full Reynolds-stress transport models (standard).
- **This limits "ALL algebraic closures" (from memory, partly confirmed by secondary sources).** Curvature-corrected EARSMs replace Ω with Ω − Ω^(s), where Ω^(s) is the rotation rate of the strain axes along a streamline (Girimaji 1997; Gatski & Jongen 2000; Wallin & Johansson 2002). The CFX documentation and arXiv 2409.08471 confirm the idea. Spalart & Shur (1997) use DS/Dt (unverified). These closures are outside the local S,Ω class. Their effective r need not go to 0 when |Ω|/|S| does, so the claimed class covers only closures with no strain-axis rotation term.

**Known criticism relevant to the screen.** Near walls, stress and strain are known to be misaligned (Schmitt, Fig. 2). Fact 46 places the 15 cells with r < 0.2 next to the immersed-boundary wall.

**Untried, as far as I can tell.** I found no paper that conditions the stress-strain angle on r → 0, uses that limit as a test of the whole class in separated flow, or measures it at hill or step reattachment or at impinging-jet stagnation. This also matches the earlier "not found" in `/home/user/transition-research/reports/turbmom_ops/prior_art.md` (F1/F2 entry). My confidence in the absence is low to medium: the search was shallow.

**Not read in full:** Revell 2006/2011, Hamlington & Dahm 2008, Gence & Mathieu 1979/1980, Tucker & Reynolds 1968, Gorlé et al. 2014, Wallin & Johansson 2002, Pope 1975, and Wu et al. beyond page 8.

**Sources**
- Schmitt, F.G. (2007). C. R. Mécanique 335, 617-627. doi:10.1016/j.crme.2007.08.004. Open copy: https://comptes-rendus.academie-sciences.fr/mecanique/item/10.1016/j.crme.2007.08.004.pdf
- Wu, J.-L., Xiao, H. & Paterson, E. (2018). Phys. Rev. Fluids 3, 074602. doi:10.1103/PhysRevFluids.3.074602. Open copy: https://arxiv.org/abs/1801.02762
- Revell, A.J., Benhamadouche, S., Craft, T. & Laurence, D. (2006). Int. J. Heat Fluid Flow 27, 821-830 (from search; no open copy found).
- Revell, A.J., Craft, T.J. & Laurence, D.R. (2011). Flow Turb. Combust. 86, 129-151. doi:10.1007/s10494-010-9297-9
- Hamlington, P.E. & Dahm, W.J.A. (2008). Phys. Fluids 20, 115101 (article number unverified).
- Gence, J.N. & Mathieu, J. (1979). J. Fluid Mech. 93, 501-513. doi:10.1017/S0022112079002627
- Gence, J.N. & Mathieu, J. (1980). J. Fluid Mech. 101, 555-566.
- Tucker, H.J. & Reynolds, A.J. (1968). J. Fluid Mech. 32, 657-673. doi:10.1017/S0022112068000947. Open: Tucker's PhD thesis at https://escholarship.mcgill.ca/downloads/sf2685802
- Gorlé, C., Larsson, J., Emory, M. & Iaccarino, G. (2014). Phys. Fluids 26, 051702. doi:10.1063/1.4876577
- Wallin, S. & Johansson, A.V. (2002). Int. J. Heat Fluid Flow 23, 721-730 (unverified).
- Pope, S.B. (1975). J. Fluid Mech. 72, 331-340 (as cited in Schmitt).

**Papers to register** (add to `/home/user/transition-research/reports/turbmom_ops/papers.md`)
```
| Schmitt2007 | Schmitt, F. G. (2007). About Boussinesq's turbulent viscosity hypothesis: historical remarks and a direct evaluation of its validity. C. R. Mécanique 335, 617-627. doi:10.1016/j.crme.2007.08.004 | https://comptes-rendus.academie-sciences.fr/mecanique/item/10.1016/j.crme.2007.08.004.pdf | prior_art (wildcard-a32): read in full | open (upload) |
| WuXiaoPaterson2018 | Wu, J.-L., Xiao, H. & Paterson, E. (2018). Physics-informed machine learning approach for augmenting turbulence models. Phys. Rev. Fluids 3, 074602 | https://arxiv.org/abs/1801.02762 | prior_art (wildcard-a32): pp. 1-8 | open (upload) |
| Revell2006 | Revell, A. J., Benhamadouche, S., Craft, T. & Laurence, D. (2006). A stress-strain lag eddy viscosity model for unsteady mean flow. Int. J. Heat Fluid Flow 27, 821-830 | doi? | prior_art (wildcard-a32): abstract | wanted |
| RevellCraftLaurence2011 | Revell, A. J., Craft, T. J. & Laurence, D. R. (2011). Turbulence modelling of unsteady turbulent flows using the stress strain lag model. Flow Turb. Combust. 86, 129-151 | https://doi.org/10.1007/s10494-010-9297-9 | prior_art (wildcard-a32): abstract | wanted |
| HamlingtonDahm2008 | Hamlington, P. E. & Dahm, W. J. A. (2008). Reynolds stress closure for nonequilibrium effects in turbulent flows. Phys. Fluids 20 | doi? | prior_art (wildcard-a32): abstract | wanted |
| GenceMathieu1979 | Gence, J. N. & Mathieu, J. (1979). On the application of successive plane strains to grid-generated turbulence. J. Fluid Mech. 93, 501-513 | https://doi.org/10.1017/S0022112079002627 | prior_art (wildcard-a32): abstract | wanted |
| GenceMathieu1980 | Gence, J. N. & Mathieu, J. (1980). The return to isotropy of an homogeneous turbulence having been submitted to two successive plane strains. J. Fluid Mech. 101, 555-566 | doi? | prior_art (wildcard-a32): abstract | wanted |
| TuckerReynolds1968 | Tucker, H. J. & Reynolds, A. J. (1968). The distortion of turbulence by irrotational plane strain. J. Fluid Mech. 32, 657-673 | https://doi.org/10.1017/S0022112068000947 | prior_art (wildcard-a32): abstract | wanted (thesis open at escholarship.mcgill.ca) |
| Gorle2014 | Gorlé, C., Larsson, J., Emory, M. & Iaccarino, G. (2014). The deviation from parallel shear flow as an indicator of linear eddy-viscosity model inaccuracy. Phys. Fluids 26, 051702 | https://doi.org/10.1063/1.4876577 | prior_art (wildcard-a32): abstract | wanted |
```

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Schmitt 2007 (rho_RS stress-strain alignment indicator on DNS/LES; S=0 point rules out every polynomial closure)
difference: Delta conditioned on r=|Om|/|S|<0.2 as a class-level test in separated-flow DNS not found; nearest work not excluded
would_change: an a-priori Delta-vs-r study on periodic-hill/step/jet DNS (e.g. in eigenvector-perturbation UQ literature) would move it to N1
```

The rated central claim is the class-level r → 0 test applied to separated-flow DNS. The other parts are rated separately:
- The 2-D span{S, [S,Ω]} reduction, from which r → 0 alignment follows: N0 (Pope 1975, unverified).
- Misalignment as the known failure of linear and algebraic closures, explained by lag and history: N0/N1 (Schmitt 2007; Gence & Mathieu 1979; Revell et al. 2006).
- "All algebraic closures": I found no source that states this claim. Strain-rotation-corrected EARSMs are published and fall outside the S,Ω class the claim names.

At shallow depth the scale allows at most N2.