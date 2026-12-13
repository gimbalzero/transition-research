## Prior art for backlog I24: energy-constrained stochastic linear response (BEFORE, main 115fc04)

This builds on the I10 report (`reports/turbmom_ops/prior_art_reports/forced_linear_response_I10.md`). Zare 2017, Moarref 2012 and Farrell 2016 were not re-checked.

**Already known?** Mostly yes, in parts.
- **Eddy-damped linearised operator plus white forcing, stresses from the covariance.** Published for the channel by del Álamo & Jiménez 2006 (unverified), Hwang & Cossu 2010 JFM 664 (unverified), Moarref & Jovanović 2012 and Holford, Lee & Hwang 2023. Hwang & Cossu 2010 JFM 643 did the same for Couette, but reported only amplification and streak spacing at Re=750 (abstract only).
- **Forcing tied to the eddy damping by an energy-balance argument.** Gupta et al. 2021 (JFM 925 A18; full text read) set the forcing intensity proportional to the eddy-dissipation term, f_σ = σ s ν_t, with Cess ν_t (κ=0.426, A=25.4) and a scale factor s = λ/(λ+λ_m), where λ_m = a + b·tanh(cz), a=50/Re_τ, a+b=2, c=6. The reason given is that "energy transfer to smaller scales and from other scales balance". σ is left free, because their estimator does not depend on it. They state that no energy constraint is imposed.
- **Energy conservation fixing forcing against dissipation up to one amplitude.** DelSole 2001 (J. Atmos. Sci. 58, 3762-3775; abstract only) takes forcing and dissipation variance proportional to the local eddy variance. With energy conservation this fixes every parameter except the overall eddy amplitude. It was applied to quasigeostrophic jets, not to wall flows.
- **Exact energy pairing of noise and damping.** The location-uncertainty framework (Mémin 2014; Resseguier et al. 2017) balances noise backscatter exactly against the stochastic diffusion (a/2). Tissot, Cavalieri & Mémin 2021 and 2022 linearise it for the channel (2022 preprint read, §§1-3). The variance tensor is a = τ·(DNS rms profile), with τ = τ_0(l/l_0)^{2/3}. That is, it is fitted from DNS stresses.
- **Forcing fixed by stress self-consistency.** Hwang & Eckhardt 2020, Skouloudis & Hwang 2021 (PRF 6, 034602) and Holford et al. 2023b/2024 choose the forcing so that the linear −uv equals the −uv of the mean equation, with the mean taken from Cess. The DQLA then fits componentwise weights to DNS spectra at Re_τ≈5200. Holford et al. 2024 state that the model "does not have an energy-conservative nonlinear term". So the self-consistency used in this line is a stress constraint, not the charter's energy constraint.

**Normal stresses (published failures).**
- Peak u_rms/v_rms is 13.9 in MQLA, 3.48 in DQLA and 2.67 in DNS. Peak u_rms/w_rms is 5.78, 1.84 and 1.82. So uu is strongly over-predicted, and vv and ww are under-predicted (Holford et al. 2023b, read).
- Gupta 2021: the v and w estimates are the least accurate, with the largest error in v. Using the same forcing and ν_t for all three components "cannot be physically justified" (their words).
- Holford 2023a: the spectra agree, but the uv co-spectra agree only qualitatively (abstract).
- Zare 2017: white forcing on the molecular-viscosity operator cannot reproduce the DNS covariance (already recorded).

**Couette against channel.** Illingworth 2020 (JFM 889 A13; arXiv read) uses streamwise-constant, molecular-viscosity models. It finds Couette much more efficient at turning v into streaks: forcing efficiency about 0.58-0.63 against 0.21-0.28 for the turbulent profiles. It does not compute uu, vv or ww. Nogueira et al. (JFM 908) study forcing statistics in minimal Couette (citation only). I found no published comparison of one-point normal stresses or N/k between Couette and channel from any stochastic linear model.

**What is untried (medium confidence).**
- Additive white forcing with local variance ∝ ε(y), and its amplitude closed by global or local energy conservation (forcing power = eddy-damping drain), in a wall flow.
- One constant across channel and Couette.
- The N/k ratio as a test.
- The forward fixed point (also open in I10).

**Sources**
- Gupta, Madhusudanan, Wan, Illingworth & Juniper 2021, JFM 925 A18: https://www.repository.cam.ac.uk/handle/1810/325174
- Holford, Lee & Hwang 2023b, arXiv:2305.15043
- Holford, Lee & Hwang 2024, JFM 1000 A42: https://www.cambridge.org/core/product/E6BAE11A5C68A4AD7C6F7EAAA7CB87BF/core-reader (partly read)
- Tissot, Cavalieri & Mémin 2022, arXiv:2207.12444
- Tissot, Cavalieri & Mémin 2021, JFM 912 A51 (abstract only)
- Illingworth 2020, JFM 889 A13, arXiv:1904.10603
- DelSole 2001, JAS 58(24) (abstract via AMS 2001 talk): https://ams.confex.com/ams/13FLUID/webprogram/Paper20295.html
- Hwang & Cossu 2010, JFM 643, 333-348 (abstract only)

**Papers to register**
```
| Gupta2021 | Gupta, V., Madhusudanan, A., Wan, M., Illingworth, S. J. & Juniper, M. P. (2021). Linear-model-based estimation in wall turbulence: improved stochastic forcing and eddy viscosity terms. J. Fluid Mech. 925, A18 | 10.1017/jfm.2021.671 ; https://www.repository.cam.ac.uk/handle/1810/325174 | prior_art (I24); read | ? |
| Holford2024 | Holford, J. J., Lee, M. & Hwang, Y. (2024). The energetics and colour for linearised models of wall turbulence. J. Fluid Mech. 1000, A42 | https://www.cambridge.org/core/product/E6BAE11A5C68A4AD7C6F7EAAA7CB87BF/core-reader | prior_art (I24); partly read | ? |
| Tissot2021 | Tissot, G., Cavalieri, A. V. G. & Mémin, E. (2021). Stochastic linear modes in a turbulent channel flow. J. Fluid Mech. 912, A51 | 10.1017/jfm.2020.1168 | prior_art (I24); abstract only | wanted |
| Tissot2022 | Tissot, G., Cavalieri, A. V. G. & Mémin, E. (2022). Input-output analysis of the stochastic Navier-Stokes equations: application to turbulent channel flow. Preprint | arXiv:2207.12444 | prior_art (I24); read §§1-3 | ? |
| Illingworth2020 | Illingworth, S. J. (2020). Streamwise-constant large-scale structures in Couette and Poiseuille flows. J. Fluid Mech. 889, A13 | 10.1017/jfm.2020.86 ; arXiv:1904.10603 | prior_art (I24); read | ? |
| DelSole2001 | DelSole, T. (2001). A theory for the forcing and dissipation in stochastic turbulence models. J. Atmos. Sci. 58(24), 3762-3775 | https://ams.confex.com/ams/13FLUID/webprogram/Paper20295.html | prior_art (I24); abstract only | wanted |
| HwangCossu2010Couette | Hwang, Y. & Cossu, C. (2010). Amplification of coherent streaks in the turbulent Couette flow: an input-output analysis at low Reynolds number. J. Fluid Mech. 643, 333-348 | https://www.cambridge.org/core/product/C43A56383D476CF1D4244FFD9C681ADB | prior_art (I24); abstract only | ? |
```
- Correction for the existing SkouloudisHwang2021 row: Phys. Rev. Fluids 6(3), 034602 (from the DQLA reference list).
- Named, not opened, not registered: Hwang & Cossu 2010 JFM 664, 51-73; del Álamo & Jiménez 2006 JFM 559, 205-213; Symon, Illingworth & Marusic 2021 JFM 911; Nogueira et al. JFM 908; Mémin 2014; Resseguier et al. 2017.

**Rating.** This is the first rating for I24. Central claim: one-constant, energy-constrained white forcing in an eddy-damped Lyapunov model gives the tensor across flows. The operator and covariance are published (N0 for that part). The energy-tied forcing is published in QG turbulence (DelSole 2001) and in wall turbulence with a free amplitude (Gupta 2021), so roughly N1 for that part. The Couette-against-channel normal-stress test was not found.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Gupta et al. 2021 (JFM 925 A18): forcing ∝ eddy dissipation, Cess ν_t, channel; with DelSole 2001 (energy conservation fixes forcing/dissipation up to one amplitude, QG)
difference: forcing amplitude closed by energy conservation with variance ∝ local ε in a wall flow, one constant across channel and Couette, scored on one-point N/k; no such Couette-vs-channel stress comparison found
would_change: the full text of DelSole 2001/2004, or any eddy-damped LNS paper computing Couette normal stresses with energy-fixed forcing, would move it to N1
```