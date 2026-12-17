## Prior art BEFORE: time-accurate RANS rolls in Couette and channel, k-ω host with the second-order RDT b-series (D81 follow-on, commit e1da4a0)

I did not repeat `couette_rolls_before.md` or `core_mixing_before.md`. This entry adds three things: the effect of time-accurate solving, the box artefacts, and shear-driven walls.

**Depth.**
- Read in full: Rawat, Cossu, Hwang & Rincon 2015 (arXiv pp. 1–20, the whole main text).
- Read in part: Li & Yang 2019 (pp. 1–4), and Israel 2022 (ar5iv HTML, through a summariser).
- Everything else is from abstracts or search snippets.

### 1. Rolls in a homogeneous spanwise box, computed with RANS or eddy-viscosity models
- **Spalart, Garbaruk & Strelets 2014, IJHFF 49, 128–134** (abstract):
  - The rolls are solved for "without temporal (t) or streamwise (x) dependence", in a spanwise-periodic box.
  - Only models with QCR sustain them. Linear eddy-viscosity models damp them, even when started from a converged QCR roll state.
  - An EARSM "surprisingly" fails to generate them.
  - The authors warn that DNS results depend on the lateral period unless it is very large.
  - No time-accurate run is reported in the abstract.
- **Garbaruk, Coleman & Spalart 2015** (catalogue abstract):
  - Some nonlinear constitutive relations give domain-filling streamwise vortices in pure Couette and in Couette–Poiseuille flow.
  - These improve core mixing and raise the Cf on the adverse-pressure-gradient side by up to about 30%, depending on the vortex spacing.
- **Kenjereš & Hanjalić 1999, IJHFF 20(3), 329–340** (abstract and snippets):
  - "Transient RANS" (T-RANS), with an algebraic stress and flux closure, resolves the roll and cell structures of Rayleigh–Bénard convection.
  - Steady 2-D RANS gave a steady roll pattern at every Rayleigh number, which is why the transient form was adopted.
  - This is the closest published case of time-accurate RANS plus an algebraic stress model plus resolved rolls. The rolls are buoyancy-driven, not shear-driven.
- **Rawat et al. 2015, JFM 782, 515** (read):
  - This is time-accurate eddy-viscosity Couette flow in 3-D: an over-damped static-Smagorinsky LES at Re = 2150 (Re_τ 128).
  - Large-scale streaks and rolls at λ_z ≈ 4–5h self-sustain with C_s up to 0.18 and are quenched at 0.25.
  - Steady "exact" solutions of the filtered equations exist and connect to the NBCW branch.
  - The eddy viscosity is grid-filtered, not a RANS closure, and the rolls are 3-D: they need streamwise variation.
  - The paper restates Waleffe 1995: streamwise-uniform motions cannot self-sustain in Navier–Stokes. A 2D-3C roll therefore has to be sustained by the closure's stress anisotropy.
- **Gayme et al. 2010:** a stochastically forced 2D-3C Navier–Stokes model with no RANS closure (already registered).
- **Channel:** I found no RANS or URANS run on a smooth channel in a homogeneous spanwise box that obtained or reported secondary rolls. Published channel secondary-flow RANS work needs heterogeneous roughness. That last point is from snippets and is unverified as a general statement.

### 2. Known artefacts
- **Roll spacing.**
  - The spanwise period is arbitrary within a band and changes the core transfer and the Cf (Coleman et al. 2014; Garbaruk et al. 2015).
  - Komminaho et al. 1996 and Tsukahara et al. 2006 give λ_z ≈ 4–5h and say the large structures must be resolved for accurate statistics. I have this through Rawat's introduction only.
  - In Lee & Moser 2018 (abstract), smaller domains change the outer-layer mean velocity and the streamwise variance.
- **URANS relaxing to steady.**
  - Israel 2022 (arXiv 2212.01313) finds that URANS of decaying homogeneous turbulence "evolves towards something very like a steady RANS". Unsteadiness persists only under forcing or instability.
  - The causes of spontaneous URANS unsteadiness are "not understood".
  - The paper cites Spalart 2000: URANS needs a spectral gap. I have that only through Israel's paper, so it is unverified.
- **Seeds and multiple states.** Spalart 2014 and Rawat 2015 both find several branches: a damped state versus a QCR roll state, and upper versus lower branches. So the result depends on the initial condition.
- **Grid-induced numerical rolls.** I found no source on these.

### 3. Shear-driven (constant-stress) walls
- Li & Yang 2019, Phys. Fluids 31, 085113 (pp. 1–4 read):
  - DNS of stress-driven Couette flow at Re_τ 180.
  - The top surface is free-slip with an imposed shear stress, not a rigid no-slip plate moving at an unknown speed.
  - Such stress-driven Couette flow is a standard base flow in wind-wave and Langmuir-cell studies.
- Quadrio, Frohnapfel & Hasegawa 2016, EJMB (abstract):
  - The channel analogue: constant flow rate, constant pressure gradient and constant power input give the same one-point statistics.
  - They differ only in the extreme wall-friction events.
- I found no Couette simulation with no-slip rigid walls driven at a fixed shear stress and a free wall speed, in either DNS or RANS. In a steady RANS state this is equivalent to fixing Re_τ: a reparametrisation, not a new statement.

### 4. Untried, as far as found (medium-low confidence)
I did not find any of the following:
- a time-accurate 2D-3C or 3D RANS of Couette flow with a nonlinear constitutive relation;
- any RANS that gives rolls with RDT-derived coefficients (unchanged from the earlier report);
- the same model run on a smooth channel in a roll-capable box;
- a time-accurate study of spanwise-period selection in RANS.

The time-accurate element has close relatives in T-RANS (Rayleigh–Bénard) and in over-damped LES (Couette).

### Papers to register
```
| Rawat2015 | Rawat, S., Cossu, C., Hwang, Y. & Rincon, F. (2015). On the self-sustained nature of large-scale motions in turbulent Couette flow. J. Fluid Mech. 782, 515 | 10.1017/jfm.2015.550 ; arXiv:1509.04434 | prior_art (D81 URANS BEFORE): over-damped Smagorinsky LES sustains λz≈4–5h rolls, Re 2150; steady filtered solutions; read pp.1–20 | open arXiv (upload) |
| KenjeresHanjalic1999 | Kenjereš, S. & Hanjalić, K. (1999). Transient analysis of Rayleigh–Bénard convection with a RANS model. Int. J. Heat Fluid Flow 20(3), 329–340 | doi? | prior_art (D81 URANS BEFORE): T-RANS with algebraic stress/flux closure resolves roll cells; steady RANS gives steady rolls; abstract only | wanted |
| Israel2022 | Israel, D. M. (2022). The myth of URANS. arXiv preprint | arXiv:2212.01313 | prior_art (D81 URANS BEFORE): unforced URANS relaxes to steady RANS; HTML via summary | open arXiv (upload) |
| LiYang2019 | Li, M. & Yang, D. (2019). DNS and statistical analysis of stress-driven turbulent Couette flow with a free-slip boundary. Phys. Fluids 31, 085113 | 10.1063/1.5099650 ; https://yang.me.uh.edu/wp-content/uploads/2020/06/Li_Yang_PoF_2019_compressed.pdf | prior_art (D81 constant-stress BEFORE): imposed-stress free-slip top, Re_τ 180; pp.1–4 read | open author copy (upload) |
| QuadrioFrohnapfelHasegawa2016 | Quadrio, M., Frohnapfel, B. & Hasegawa, Y. (2016). Does the choice of the forcing term affect flow statistics in DNS of turbulent channel flow? Eur. J. Mech. B/Fluids 55 | 10.1016/j.euromechflu.2015.09.005 ; arXiv:1509.04877 | prior_art (D81 constant-stress BEFORE): CFR/CPG/CPI same statistics except extreme friction events; abstract only | open arXiv (upload) |
```
Update row SpalartGarbarukStrelets2014: IJHFF 49, 128–134, with the abstract quote "without temporal (t) or streamwise (x) dependence".

### Novelty
```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Spalart, Garbaruk & Strelets 2014 (steady 2D-3C RANS Couette rolls, QCR only); Kenjereš & Hanjalić 1999 (time-accurate RANS + ASM resolving convective rolls); Rawat et al. 2015 (time-accurate eddy-viscosity Couette LSM)
difference: nearest work not excluded; no time-accurate RANS of Couette/channel rolls with an RDT-derived nonlinear stress, nor a smooth-channel roll test, nor a no-slip fixed-stress Couette wall, was found
would_change: a full-text Spalart 2014 or Garbaruk 2015 showing time-accurate runs or channel runs would lower the rating (toward N1 for the protocol); nothing found would raise it at this depth
```
The parts differ in novelty:
- The protocol (resolve rolls in a spanwise box with a nonlinear constitutive relation) is published: N1 relative to Spalart 2014 and Garbaruk 2015.
- Time-accurate RANS that resolves rolls is published in another domain: N2 (T-RANS).
- The constant-stress drive is a standard reparametrisation: N1.
- The central claim, a derived RDT closure tested on both Couette and channel, stays at N2. This is the same rating as the earlier D81 BEFORE entry.

Downloaded PDFs (untrusted, not committed): /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797479873131-p8s7lc.pdf (Rawat 2015) and /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797479966572-bhu0by.pdf (Li & Yang 2019).

Sources: [Rawat et al. arXiv](https://arxiv.org/abs/1509.04434), [Israel arXiv](https://arxiv.org/abs/2212.01313), [Li & Yang](https://yang.me.uh.edu/wp-content/uploads/2020/06/Li_Yang_PoF_2019_compressed.pdf), [Quadrio et al.](https://arxiv.org/abs/1509.04877), [Lee & Moser](https://arxiv.org/abs/1706.09800), [Gayme et al.](https://arxiv.org/abs/1001.0782), [Spalart et al. 2014 record](https://manuscript.isc.ac/Inventory/10/2382356.htm), [Garbaruk et al. record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........7b3ab920fe4f1405da0db82e35d96371), [Kenjereš & Hanjalić record](https://research.tudelft.nl/en/publications/transient-analysis-of-rayleigh-benard-convection-with-a-rans-mode/).
