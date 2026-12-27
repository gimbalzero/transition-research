Walburga, prior art, stage BEFORE (commit fe65499; working tree read, hash not separately checked). Nothing edited. No closed file opened.
Read marks: [F] full, [P] in part, [A] abstract or search summary only. "Mine" = my inference, not in a source.

**Already known?** Largely yes, as a property of second-order closures with no constant. No exact Navier-Stokes result was found.
The response's direction dependence has been derived and computed in Eulerian DIA (1974-76) and in Kaneda's LRA (2003). I found no published proof that second order cannot fix it.

**1. How each theory lets memory depend on lopsidedness**
- **DIA, axisymmetric** (Herring 1974, seen only through the next source). [F] Schumann & Herring, JFM 76, 755 (1976).
  - The response g^lambda(k,t,t') depends on wavevector angle and polarisation (eq. 3.2: linear in g and in the covariance Phi), expanded in Legendre l = 0, 2. No constant.
  - p. 776: "not clear on physical grounds" how anisotropy should affect g. Fig. 11: the l=2 part is not small beside l=0, while the two polarisations are nearly equal.
  - p. 777: deleting the l=2 part of g raises the return-to-isotropy rate C' by about 15%.
  - p. 776: Leslie (1973) neglected anisotropic relaxation altogether to treat shear flows.
- **LRA** [F] Yoshida, Ishihara & Kaneda, Phys. Fluids 15, 2385 (2003). The anisotropic response IS included, at full closure strength.
  - Eqs. 44, 46, 47: G1_ij = T_L S_mn [b1 P_im P_jn + b2 P_in P_jm + b3 P_ij k^_m k^_n], with T_L = eps^(-1/3) k^(-2/3). The b's are universal functions of t/T_L solved from eqs. 53-55 (Fig. 2). No constant.
  - The defining equation (16, 23; A3) is linear in the anisotropic covariance Q1 and in G1.
  - Sec. VII.B: they call this the first such derivation. Setting G1 = 0 moves the spectrum constants from (A1, A2) = (-0.120, 0.009) to (-0.21, 0.58) (eqs. 63, 79).
  - Limits: the case solved is forced by mean strain S, so G1 contains the direct mean-flow distortion as well as the effect of lopsided averages. b(t) is shown only as curves.
  - Mine: the average over the two transverse directions varies with direction as (2b3 - b1 - b2) (k^.S.k^).
- **Eulerian DIA / two-scale DIA of shear** (Leslie 1973, Rubinstein 1996, Yoshizawa). Per YIK eqs. 81-83 [F, secondhand], the anisotropic spectrum is built from the isotropic G and Q only. I did not open the originals.
- **L'vov, Procaccia & Tiberkevich**, PRE 67, 026312 (2003) [F].
  - Own-energy rate gamma_k = C k^(5/2) sqrt(F^aa(k)) (eq. 24). It is **assumed** ("One may use the estimate").
  - Response and correlation are taken to have the same prescribed time shape; "All these approximations are uncontrolled" (p. 3).
  - Its variation with anisotropy is kept in the linearisation (p. 4).
- **Markovian closures** [P, pp. 1-5] Bowman & Krommes, Phys. Plasmas 4, 3895 (1997).
  - RMC has a damping eta_k for each vector k from the covariances (eq. 11b), with no constant, but is not random-Galilean invariant.
  - The test-field model is invariant but has an adjustable factor g (eqs. 19e, f).
- **EDQNM family** (Cambon, Sagaut and co-workers): eddy damping kept isotropic.
  - Stated reasons [A, Briard et al. 2016]: it comes mostly from small scales that return to isotropy, and it avoids new arbitrary constants; reasonable without rotation.
  - Cambon, C. R. Mecanique 345, 627 (2017) [P, pp. 631-638], argues that Kraichnan-type theories expand about an isotropic response that cannot equal the linear response under mean gradients.
  - Cambon & Rubinstein 2006 [P] concerns tensor forms of the spectrum; I saw no anisotropic memory in pp. 14-20.
- **Strain-based LHDI** (Kraichnan & Herring 1978) [A]: isotropic only in what I saw. **Abridged LHDI:** YIK p. 2386 knew of no anisotropic analysis with any Lagrangian closure before theirs.
- **Kida & Goto Lagrangian DIA** [A, secondhand]: the same equations as LRA for isotropic turbulence. **Nakano 1988, McComb LET:** no anisotropic treatment found; not read.

**2. Exact statements**
- Short time: Taylor expansions in time of Lagrangian and Eulerian two-time correlations exist (Kaneda, Ishihara & Gotoh, Phys. Fluids 11, 2154, 1999) [A]. I did not find an anisotropic evaluation.
- FRG [P] Canet, JFM 950, P1 (2022), pp. 36-43. At large k the Eulerian correlation decays as exp(-a0 (L/tau)^2 k^2 t^2) at short times and exp(-a_inf (L^2/tau) k^2 |t|) at long times (eqs. 7.14, 7.18-19). This is sweeping, derived for isotropic forcing, so it depends on |k| only. No anisotropic extension found.
- Sweeping under anisotropy (mine, unchecked): Gaussian advection by lopsided large eddies gives exp(-t^2 k_i k_j <U_i U_j>/2). That is a direction dependence with no distortion in it, and any Eulerian measure must remove it.
- Fluctuation-response: DNS finds response not proportional to correlation in isotropic turbulence (Matsumoto et al. 2021 [P, pp. 1-3]; Carini & Quadrio 2010 [P]). Equal time shapes are an assumption.

**3. Measured or simulated, by direction of k** (existence only)
- Mean response function by direction of k in weakly anisotropic turbulence: **none found**. DNS response studies found are isotropic.
- Rotating turbulence: two-time correlations of Fourier modes (Favier, Godeferd & Cambon 2010) and decorrelation times by mode (arXiv:1310.4214) [both A]. These are strong-wave cases.
- Homogeneous shear DNS: component-dependent real-space space-time correlations, not sorted by direction of k (Wang, Meng & He, arXiv:2612.32222, 2026) [P, pp. 1-4].

**4. "Second order cannot determine it", or consistency conditions**
- **No such statement or fixing condition found.**
- Nearest relatives:
  - A closure's performance "may depend crucially" on the chosen representative variables (YIK p. 2387, citing Kaneda 1981). Velocity-based and strain-based histories are two such choices.
  - Galilean-invariant closures carry an "inherent arbitrariness" (Bowman & Krommes p. 2).
- So published closures disagree (none / assumed own-energy / DIA / LRA). That is non-uniqueness among approximations, not a proof. I found no published "half strength".

**Known failures and criticisms**
- Eulerian DIA and RMC mix sweeping into the memory and miss the inertial-range law.
- LRA zero modes are not excluded (YIK p. 2390).
- LRA constants converge only for very wide inertial ranges (YIK sec. VI).
- The DIA angular expansion truncated at l=2 is inadequate for strong anisotropy (Schumann & Herring).

**Untried** (moderately sure)
- LRA or DIA response for unforced l=2 lopsidedness (S = 0, a general k-power), reduced to a ratio of rate anisotropy to energy anisotropy.
- An exact short-time anisotropic statement used to separate the closure versions.
- A DNS response function by direction of k in weakly anisotropic turbulence.

**Papers to register** (`reports/turbmom_ops/papers.md`)
| SchumannHerring1976 | Schumann, U. & Herring, J. R. (1976). Axisymmetric homogeneous turbulence: a comparison of direct spectral simulations with the direct-interaction approximation. J. Fluid Mech. 76, 755-782 | https://elib.dlr.de/53664/1/76-axis.pdf | prior_art (lopsided memory); read in full | open |
| Canet2022 | (listed) add: prior_art lopsided memory, pp. 36-43 read |
| BowmanKrommes1997 | (listed) add: pp. 1-5 read |
| Cambon2017 | Cambon, C. (2017). C. R. Mecanique 345, 627-641 (title not recorded) | https://comptes-rendus.academie-sciences.fr/mecanique/item/10.1016/j.crme.2017.05.004.pdf | prior_art; pp. 631-638 | open |
| Matsumoto2021 | Matsumoto, T., Otsuki, M., Ooshida, T. & Goto, S. (2021). Correlation function and linear response function of homogeneous isotropic turbulence in the Eulerian and Lagrangian coordinates. J. Fluid Mech. | https://arxiv.org/abs/2204.13435 | prior_art; pp. 1-3 | open |
| CariniQuadrio2010 | Carini, M. & Quadrio, M. (2010). DNS-based measurement of the mean impulse response of homogeneous isotropic turbulence. Phys. Rev. E 82, 066301 | https://arxiv.org/abs/1011.2534 | prior_art; pp. 1-2 | open |
| KanedaIshiharaGotoh1999 | Kaneda, Y., Ishihara, T. & Gotoh, K. (1999). Taylor expansions in powers of time of Lagrangian and Eulerian two-point two-time velocity correlations in turbulence. Phys. Fluids 11, 2154-2166 (author initials unverified) | doi 10.1063/1.870077 | prior_art; search summary | wanted |
| WangMengHe2026 | Wang, L., Meng, Z. & He, G. (2026). Mean shear shapes space-time correlations in homogeneous shear turbulence | https://arxiv.org/abs/2612.32222 | prior_art; pp. 1-4 | open |
LvovProcacciaTiberkevich2003, YoshidaIshiharaKaneda2003, Herring1974, Leslie1973, Briard2016 and arXiv1310.4214 are already listed.

**Not checked:** Herring 1974 itself; originals of Kraichnan (DIA, LHDI, test field), Kraichnan & Herring 1978, Kida & Goto, Nakano, McComb, Yoshizawa, Leslie; Mons-Cambon-Sagaut 2016 and the Sagaut-Cambon book; Rubinstein & Clark (nothing relevant surfaced in one search); the standard texts; magnetohydrodynamic and plasma literature beyond one paper. HAL refused access (bot protection) and was not worked around.

**Novelty**
Central claim rated: "the form, sign and size of the direction dependence can be derived from the equations with no adjustable number". It is published within closures, as a response tensor rather than a scalar rate. No exact (closure-free) version was found.
```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: standard
read_in_full: 3
nearest: Yoshida, Ishihara & Kaneda 2003 (LRA anisotropic response, eqs. 44-55); Schumann & Herring 1976 (DIA, l=2 response)
difference: stated as a direction-dependent rate for unforced weak lopsidedness; the published cases are mean-strain forced (LRA) or decaying axisymmetric (DIA)
would_change: a published LRA/DIA rate-to-energy anisotropy ratio for S=0 would confirm N1 or give N0; a claim of an exact, closure-free answer would need re-rating (nearest work not excluded)
```
Other parts:
- Unforced l=2, LRA response reduced to a number: N2 (formula published, evaluation not found).
- "Second order cannot fix it, missing average named" (the negative): N2, nearest work not excluded.
- A consistency condition that rules out one of the four versions: N2, nearest work not excluded.
