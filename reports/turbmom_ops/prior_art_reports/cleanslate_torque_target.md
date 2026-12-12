Prior-art check at stage BEFORE for item CS-torque-target (an idea), commit 3bcc918 on line/cleanslate

I had no git access, so I could not check out commit 3bcc918. I read the working-tree copies of `/home/user/transition-research/reports/turbmom_ops/lines/cleanslate/A37_two_dimensional_freedom.md`, `novelty.md`, `papers.md` and `prior_art_reports/cleanslate_A36_A37.md`.

**Already known? Yes, the central idea is published.** Choosing the part of the Reynolds force that acts on the mean flow as the closure target, in place of the stress tensor, has been proposed, measured in DNS and modelled since 1996.

- **Perot and Moin 1996 (read in full)** cover four parts of the item:
  - **Proposal.** They propose "abandoning the Reynolds stresses as primary turbulence quantities" in favour of the "turbulent pressure" phi and the "turbulent vorticity" psi.
  - **Definitions.** They define these by Helmholtz decomposition, eq. (3b): Lap psi = −curl(div R). For 2-D mean flows (eq. 7), Lap psi_3 = R12,22 − R12,11 + (R11−R22),12, which is your T. So psi_3 is the inverse Laplacian of T.
  - **Measurement.** They compute psi_3 from DNS of a separating boundary layer (Na and Moin) and a backward-facing step (Le and Moin), "to provide a database of these quantities for later comparison with turbulence models". They show psi_3 budgets in the recirculation bubble and state that psi_3 is "enhanced in the separated shear layer due to the streamwise inhomogeneity".
  - **Model and constants.** They show that linear eddy viscosity amounts to psi ≈ nu_T ω (eq. 10b). Their transport model (eq. 12b) is Dpsi/Dt = ∇·((ν+ν_T)∇psi) − psi/T − (6ν/y²)psi + phi ω, with T = (ν+ν_T)/phi, ν_T = |psi|/|ω| and C_mu = 0.09. It was tested on channel flow only, at Re_tau 180 and 395.
- **Perot 1999, Phys. Fluids 11, 2645 (abstract only).** This is the turbulent potential model. Its test cases include a mixing layer, an adverse-pressure-gradient boundary layer and the backward-facing step.
- **Perot, Are and Zhang 2003 (abstract only).** Follow-up applying the model to 3-D boundary layers and to vortex shedding.
- **Wu, Zhou and Wu 1996, ICASE 96-21 (main text read in full).**
  - They write f = −∇K − l̄ and state that "the problem of modeling turbulent force exclusively amounts to modeling the mean turbulent Lamb vector", after its curl-free part is split off.
  - They derive an exact transport equation for l̄ and call it an "irreducible second-order closure". They give no constants and no test.
- **Force vector from the mean field (abstracts or secondhand).**
  - Cruz et al. 2019 make the Reynolds force vector the target of machine learning.
  - Berrone and Oberto 2022 (Phys. Fluids 34, 10.1063/5.0104605) propose "a constitutive relation of the divergence of the RST from mean quantities" on a vector basis, tested on a square duct and periodic hills.
  - Amarloo, Forooghi and Abkar 2022 (10.1063/5.0123231) find that a frozen force vector gives "one order of magnitude lower error" than frozen stresses.
  - Zhang et al. 2026 (arXiv:2607.04491) model F = −∇·τ directly for 2-D bluff-body wakes.
- **Torque measured directly, in ducts.** The same operator, acting in the cross-plane, is the Reynolds-stress source of mean streamwise vorticity in duct secondary flow.
  - Brundrett and Baines 1964 (JFM 19, 375; abstract only) measured its production directly.
  - Brundrett and Baines say the normal-stress part dominates, while Gessner 1973 says the shear part does (both secondhand via search snippets).
  - I recall, unverified, that Perkins 1970 and Bradshaw 1987 describe it as a small difference of large terms.

**Known failures and criticisms**
- **Perot and Moin's own caveats:**
  - Inverting T needs double differentiation of DNS data and gives spurious "elliptic" far-field values.
  - Their model needs an explicit wall distance y and has a singular ν_T where ω = 0.
  - It underpredicts the lag in 3-D flows, and they say a scale (ε) equation is needed.
- **Brener 2021 (secondhand):** in Cruz 2019, small errors in the force led to large propagated errors in the velocity.
- **Amarloo 2022:** k is not recovered without a separate correction.
- **Zhang 2026:** a force closure is "free of the realizability constraint", which means realizability cannot be imposed.
- **Wall boundary conditions, gauge choice, and k or normal stresses:**
  - Perot and Moin 1996 say psi depends on the gauge choice, but the mean flow does not.
  - I found no published discussion of how to set wall boundary conditions for the potentials.
  - k and the normal stresses are not predicted by a T-only closure. This follows from A37; I found no source that states it.
- **Taylor's vorticity-transfer theory** (1915/1932, unverified) is the historical closure of the force rather than the stress. A search snippet reports Lighthill's criticism that it neglects vortex stretching.
- **Hamman, Klewicki and Kirby 2008** treat the Lamb-vector divergence, which is the part the mean velocity cannot see, not its curl.

**What is untried, as far as I found (medium confidence)**
- Using T itself, rather than its non-local potential psi_3 or the full force vector, as a local scoring metric for any closure on a fixed mean field in separated flows.
- A published split of T into its normal-stress and shear parts inside 2-D recirculation zones. Perot and Moin show psi_3 and R12 maps but not this split. I did not search the duct literature deeply.

**Sources** (each marked with how much I read)
- Perot and Moin 1996, CTR SP96, 35-46, https://ntrs.nasa.gov/citations/19970014654 (full)
- Wu, Zhou and Wu 1996, ICASE 96-21 / NASA CR-198307, https://ntrs.nasa.gov/citations/19960022265 (full)
- Hamman, Klewicki and Kirby 2008, JFM 610, 261-284, https://www-old.cs.utah.edu/~kirby/Publications/Kirby-30.pdf (pp. 261-265 only)
- Perot 1999, Phys. Fluids 11(9), 2645 (abstract only)
- Perot, Are and Zhang 2003, Int. J. Rotating Mach. 9, 375, doi 10.1155/S1023621X03000356 (abstract only; the open-access copy was blocked)
- Berrone and Oberto 2022, https://arxiv.org/abs/2203.16944 (abstract only)
- Amarloo et al. 2022, https://arxiv.org/abs/2209.03911 (abstract only)
- Zhang, Käufer, Ronglan, Triantafyllou and Karniadakis 2026, https://arxiv.org/abs/2607.04491 (abstract only)
- Brundrett and Baines 1964, JFM 19, 375-394 (abstract only)
- Symon et al. 2017, Exp. Fluids 58, 61, doi 10.1007/s00348-017-2336-8 (metadata only)
- Taylor 1932, Proc. R. Soc. A 135 (unverified)

**Papers to register**
```
| WuZhouWu1996 | Wu, J.-Z., Zhou, Y. & Wu, J.-M. (1996). Reduced stress tensor and dissipation and the transport of Lamb vector. ICASE 96-21 / NASA CR-198307 | https://ntrs.nasa.gov/citations/19960022265 | prior_art (CS-torque-target): read in full | open NTRS (upload) |
| Hamman2008 | Hamman, C. W., Klewicki, J. C. & Kirby, R. M. (2008). On the Lamb vector divergence in Navier-Stokes flows. J. Fluid Mech. 610, 261-284 | https://www-old.cs.utah.edu/~kirby/Publications/Kirby-30.pdf | prior_art (CS-torque-target): pp. 261-265 | open author copy (upload) |
| PerotAreZhang2003 | Perot, J. B., Are, S. & Zhang, X. (2003). Application of the turbulent potential model to unsteady flows and three-dimensional boundary layers. Int. J. Rotating Mach. 9(5), 375-384 | 10.1155/S1023621X03000356 | prior_art (CS-torque-target): abstract | open access (upload) |
| BerroneOberto2022 | Berrone, S. & Oberto, D. (2022). A data-driven approach for the closure of RANS models by the divergence of the Reynolds stress tensor. Phys. Fluids 34 | https://arxiv.org/abs/2203.16944 | prior_art (CS-torque-target): abstract | open (upload) |
| Amarloo2022 | Amarloo, A., Forooghi, P. & Abkar, M. (2022). Frozen propagation of Reynolds force vector from high-fidelity data into RANS simulations of secondary flows. Phys. Fluids 34 | https://arxiv.org/abs/2209.03911 | prior_art (CS-torque-target): abstract | open (upload) |
| Zhang2026PINN | Zhang, Z., Käufer, T., Ronglan, L., Triantafyllou, M. S. & Karniadakis, G. E. (2026). Generalizable turbulence closures across bluff-body shapes by PINN-based solver-agnostic training (preprint) | https://arxiv.org/abs/2607.04491 | prior_art (CS-torque-target): abstract | open (upload) |
| BrundrettBaines1964 | Brundrett, E. & Baines, W. D. (1964). The production and diffusion of vorticity in duct flow. J. Fluid Mech. 19, 375-394 | 10.1017/S0022112064000799 (unverified DOI) | prior_art (CS-torque-target): abstract | wanted |
| Symon2017 | Symon, S., Dovetta, N., McKeon, B. J., Sipp, D. & Schmid, P. J. (2017). Data assimilation of mean velocity from 2D PIV measurements of flow over an idealized airfoil. Exp. Fluids 58, 61 | 10.1007/s00348-017-2336-8 | prior_art (CS-torque-target): metadata | wanted |
```
- Update the existing `PerotMoin1996` row: also used for CS-torque-target (eqs. 7, 10b, 12b).

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 2
nearest: Perot and Moin 1996 CTR SP96 (turbulent vorticity psi_3 with Lap psi_3 = T as the closure variable, computed from separated-flow DNS, transport model eq. 12b, psi = nu_T omega); Wu, Zhou and Wu 1996 ICASE 96-21 (model the Lamb vector instead of the stress)
difference: T itself (local) rather than its inverse-Laplacian potential psi_3 or the full force vector; use of T as an a priori score for arbitrary closures on a fixed mean field not found; equivalent after rearrangement for the closure-target part
would_change: Perot 1999 full text or a duct-flow paper scoring closures by the vorticity source term (to N0 for the scoring part); a standard-depth search finding no T-based a priori scoring (scoring sub-part could go to N2)
```

**Sub-parts, rated separately:**
- Closing T, the potential or the force vector by a transport law or a mean-field law: N1.
- Measuring T from DNS: N1 (Perot and Moin 1996 for 2-D; Brundrett and Baines 1964 for the duct analogue).
- Scoring closures by T on a fixed mean field: N2, nearest work not excluded.

**Depth.** I read two sources in full, so the depth is shallow.