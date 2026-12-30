**Oddrun: prior art for "B. Carried stamp", stage BEFORE** (branch claude/v4-mean-and-swirls at 8bd3c34)

Read marks: [F] main text in full, [P] in part, [S] search summary or abstract only, [M] from memory (unverified).

**Already known?** The pieces are, under these names. I found no wall-supplied, most-mixed theory of channel, pipe or plane Couette flow.

- **Most-mixed vorticity** (Miller 1990; Robert & Sommeria 1991 [M]). Two-dimensional Euler; mean and variance come from one local distribution of vorticity levels. It has been tested on a free shear layer (Sommeria, Staquet & Robert 1991: good where mixing is strong, but mixing stays incomplete [S]) and on a driven rotating annulus (Jung, Morrison & Swinney: Gaussian vorticity, not rigorously justified for driven flow [S]).
- **Axisymmetric 3-D with angular momentum r·u_theta as the stamp** (Leprovost, Dubrulle & Chavanis 2006 [F]):
  - With two levels, variance = (mean − low)(high − mean), and in general variance = 1/C''(mean). Ingvild's two-stamp relation is this.
  - It is the variance of the stamp, not of velocity. The streamfunction is taken as non-fluctuating, and the coarse field is a steady Euler solution.
  - Forced flows use a prior level distribution that "must be regarded as given". The relaxation flux has a free diffusivity.
  - Thalabard, Dubrulle & Bouchet 2014 [P]: poloidal fluctuations are unbounded and need an artificial cutoff. Equilibrium approaches to 3-D turbulence are called pathological because of anomalous dissipation.
- **Vorticity transport** (Taylor 1915, 1932). The exact relation between stress gradient and vorticity flux stands. The down-gradient hypothesis is criticised for neglecting stretching (Eyink 2008 [P]; Kumar et al. 2023 [P]).
- **Exact wall-arrival representation** (Constantin & Iyer 2008, 2011 [S]; Eyink, Gupta & Zaki 2020 [P]). Interior vorticity is the mean over stochastic paths of stretched wall vorticity. It takes the velocity field and the wall vorticity as given.
- **Staircases** (Dritschel & McIntyre 2008 [P]). Barrier strength is set by the strongest vortices the stirring makes. They "speculate" a spacing 2b ~ L_Rh²(U_vortex)/L_D. The width is set by stirring, not by wall distance. The wall-flow cousin is uniform momentum zones, whose log-layer thickness Heisel et al. 2020 relate to Prandtl's mixing length [S].
- **Maximum-entropy channel theories** that I found maximise over other things: T.-W. Lee 2019 over turbulent energy, and Shannon/Tsallis velocity-profile fits [S].

**Your questions**

- **Replacing vorticity conservation in 3-D.** (a) The conservation law in flux form, d(omega)/dt + div(Sigma) = 0, which keeps the total but is not material (Eyink 2008). (b) Stochastic Cauchy invariants: stretched vectors, conserved in the mean, backward in time only. (c) Stochastic Kelvin circulation. (d) r·u_theta, only for inviscid axisymmetric motion; it is the swirl component, not streamwise momentum.
- **Momentum flux.** Exactly, d(−<uv>)/dy = <v w_z − w w_y> (Taylor identity). Equilibrium most-mixed theory gives no rate. Below the Reynolds-stress peak (y_p+ ~ sqrt(Re_tau/kappa)) the turbulent flux of spanwise vorticity is up-gradient (Eyink 2008).
- **Wall supply and removal.** The source is n × grad(p) (Lighthill 1963; Morton 1984). The mean flux is constant at −u*²/h in a channel and −2u*²/R in a pipe. Removal is by cancellation with the opposite sign at the centre plane or axis (Eyink 2008).
- **Plane Couette.** With no pressure gradient, the mean wall source and the mean flux are zero. So <v w_z − w w_y> = nu dOmega/dy (the channel relation with p_x = 0). My algebra: a down-gradient vorticity diffusivity then forces uniform Omega, a straight profile. The total vorticity is fixed by the wall speeds. I found no vorticity-mixing theory of its profile.
- **"Pair growth equals viscous merging".** I found it neither published nor refuted. Nearest: the mean Cauchy invariant is conserved exactly while its variance grows exponentially (EGZ I). In channel flow, growth is offset by rotation of the vectors and viscous cancellation of opposite signs; same-sign mixing alone cannot quench it (EGZ II [P]).
- **Where absolute vorticity or angular momentum mixing is seen.** Rotating channel and Couette flow show regions with U' near 2 Omega [S]. Taylor-Couette shows nearly flat angular momentum in the bulk, except with a counter-rotating outer cylinder (Brauckmann & Eckhardt 2017 [S]).
- **Numbers from data.** Taylor: a mixing length. Most-mixed: level values and multipliers from initial data or a prior, and the diffusivity. Staircase models: fitted constants [S]. Eyink's hairpin remedy: chosen constants M, P, Q.

**Our record**
- scout_2026-12-11 and 12-12b set aside Taylor transfer (no log layer with a local length) and Robert-Sommeria ("no rate and no wall law"). Both were paper calls.
- round_4 Ignatius parked the Constantin-Iyer form: exact, but adds unknowns.
- round_4 Sibylla worked vorticity loops at constant flux and did not finish.
- scout_2026-12-13 discarded momentum-zone staircases.

**Untried, as far as my searches show** (medium-low confidence):
- a most-mixed histogram computed for any of the three flows with a wall source;
- any stamp that fixes velocity scatter and flux in 3-D;
- the pair-growth condition as a closing equation;
- Couette with no net supply.

**NOVELTY**
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Leprovost, Dubrulle & Chavanis 2006, mean and scatter of a carried angular momentum by maximum mixing entropy (axisymmetric, not wall-supplied); Eyink-Gupta-Zaki 2020 for wall-born vorticity
difference: wall supply as the constraint in 3-D channel, pipe and Couette, and velocity strength and stress from the same distribution; nearest work not excluded
would_change: a published entropy or mixing theory of wall flows with vorticity or circulation supplied at the walls would move it to N1

Parts: the two-level variance relation and the exact wall-arrival representation are N0. The pair-growth closure is N2 at most (nearest work not excluded).

**Sources**
- Leprovost, Dubrulle, Chavanis, Phys. Rev. E 2006, https://arxiv.org/abs/physics/0505084 [F; pp. 1-20, appendices partly]
- Eyink, 2008 preprint (Physica D [M]), https://arxiv.org/abs/0809.1165 [P, pp. 1-20]
- Eyink, Gupta, Zaki, J. Fluid Mech. 2020, I https://arxiv.org/abs/1912.06677, II https://arxiv.org/abs/1912.06684 [P]
- Kumar, Meneveau, Eyink, 2023, https://arxiv.org/abs/2302.03738 [P, pp. 1-6]
- Thalabard, Dubrulle, Bouchet, 2014, https://arxiv.org/abs/1306.1081 [P]
- Dritschel, McIntyre, J. Atmos. Sci. 65, 2008, https://courses.physics.ucsd.edu/2020/Winter/physics218b/dritschel-mci08.pdf [P, pp. 855-863]
- Sommeria, Staquet, Robert, J. Fluid Mech. 233, 1991, https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0022112091003038 [S]
- Jung, Morrison, Swinney, J. Fluid Mech., https://arxiv.org/abs/cond-mat/0503305 [S]
- Brauckmann, Eckhardt, J. Fluid Mech. 2017, https://arxiv.org/abs/1609.00556 [S]
- Lee, Entropy 21, 675, 2019, https://doi.org/10.3390/e21070675 [S]

**Papers to register** (in papers.md; none of the first six turned up in my search of it): Leprovost2006, Eyink2008, EyinkGuptaZaki2020 (I, II), KumarMeneveauEyink2023, Thalabard2014, DritschelMcIntyre2008, Sommeria1991 (wanted), Jung2006 (wanted; year [M]). Purpose for each: "prior_art (carried stamp)", with the read mark above. Lee2019MaxEnt is already there.

I opened no sealed, scores, exam or CLOSED file. One search listed names of files inside CLOSED folders without showing their content. I wrote no files.

**What a grower must know first**
1. Most-mixed theory's scatter is of the stamp; its velocity is non-fluctuating and its equilibrium has no rate (Leprovost 2006).
2. In 3-D vorticity is conserved in flux form and in stochastic-path mean, not materially (Eyink 2008; EGZ).
3. Channel and pipe: constant mean vorticity flux, −u*²/h or −2u*²/R, supplied at walls, cancelled at centre (Eyink 2008).
4. Couette: zero mean source and flux, so down-gradient vorticity mixing gives a straight line (algebra above).
5. Below the stress peak the turbulent vorticity flux is up-gradient (Eyink 2008; Kumar 2023).
6. Backward-path mean is exact while its variance grows exponentially (EGZ I).
7. Forced most-mixed theory needs a prior level distribution supplied from outside (Leprovost 2006).
8. Pair growth = merging: not found published or refuted, at shallow depth.
