## Prior-art check for wildcard-F1 and wildcard-F2 (stage BEFORE)

Both items are largely published. F1 is QCR2000 (Spalart 2000) put on a mixing-length eddy viscosity, with a von Kármán-type length; I rate it N2. F2's central claim, equilibrium anisotropy as a function of the rotation-to-strain ratio alone, is the classical equilibrium result for algebraic stress models; I rate it N1. Both searches were shallow.

I read three sources: Gatski & Speziale (ICASE 92-58) nearly in full; Girimaji (ICASE 95-82) pp. 1-6; Wallin's thesis pp. 15-20. Sabnis et al. 2021 I saw only through a fetched summary. The NASA TMR QCR page and the Spalart 2000 PDF could not be fetched (HTTP 503 and 401). papers.md and prior_art.md had no earlier check of either item.

### wildcard-F1: quadratic law with a field-defined von Kármán length

**Already known?** The parts are published:
- **The tensor form** is Spalart's QCR (Spalart 2000):
  - τ_QCR = τ − [4 c_cr1 μ_t / √(S:S+Ω:Ω)] (ΩS − SΩ), with c_cr1 = 0.3 (eq. 3 as quoted by Sabnis et al. 2021).
  - In parallel shear it gives (τxx − τyy)/τxy = −4 c_cr1. So N/(−R12) = 1.2 with c_cr1 = 0.3, and 2.8 for the c_cr1 = 0.7 of the Sabnis extension. This is my arithmetic from their eq. 13, via the summary.
  - Earlier quadratic forms: Lumley 1970, Saffman 1977, Speziale 1987 nonlinear k-ε (eq. 67 in Gatski & Speziale 1993).
- **A zero-equation quadratic mixing-length law** exists: Aydın 2009 (J. Hydraul. Eng.). It uses a geometric boundary-proximity length, not a von Kármán length (abstract only).
- **The von Kármán length** dates from 1930. Its 3-D form is Menter & Egorov's L_vK, with |∇²U| in the denominator (already in prior_art).

**What F1 changes in the published form.** F1 scales the quadratic term by l², where QCR uses μ_t/√(S:S+Ω:Ω). So F1's N/R12 grows like |Ω|/|S|, while QCR's saturates.

**Known failures and criticisms:**
- QCR2000 normal stresses "remain much smaller than the true values" in channel flow.
- QCR2013 adds c_cr2 = 2.5 for the isotropic part.
- c_cr1 above 0.3 gives non-physical corner vortices (Leger et al., via Sabnis et al.).
- QCR's gains are modest outside corner flows.
- The von Kármán length is singular where the second derivative vanishes (unverified; classical).

**Not found:** κ|S|/|∇|S|| as a length (medium-low confidence). Also not found: an a-priori test of a fixed N/R12 in a separated shear layer.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Spalart 2000 QCR (fixed c_cr1=0.3, N/(-R12)=1.2 in simple shear); Aydın 2009 zero-equation quadratic mixing length
difference: QCR form on an algebraic eddy viscosity with a strain-gradient von Kármán length; nearest work not excluded
would_change: a published zero-equation QCR or quadratic law using a von Kármán / strain-gradient length (to N1)
```

### wildcard-F2: equilibrium EARSM with the time scale fixed by P = ε

**Already known?** Yes, in substance:
- **Speziale & Mac Giolla Mhuiris 1989:** universal equilibrium states of rotating homogeneous shear depend only on Ω/S (abstract only).
- **Gatski & Speziale 1993:**
  - The equilibrium hypothesis holds "where there is a production-equals-dissipation equilibrium" (p. 3).
  - Their 2-D solution is b* = −3/(3 − 2η₁ − 6η₂)[S* + (S*W* − W*S*) − 2(S*² − ⅓{S*²}I)] (eq. 52), with a Padé-regularised form (eq. 60).
- **Girimaji 1996:**
  - P/ε = −2 G₁η₁, with a cubic for G₁ in η₁ = S:S and η₂ = W:W (eqs. 18-22).
  - Imposing P/ε = 1 fixes η₁ for a given η₂/η₁. The anisotropy is then a function of that ratio alone; this is a rearrangement of his equations.
- **Wallin's thesis:** shows the "fixed P/ε = 1" curve and the log-layer point (σ ≈ 1.6, a₁₂ ≈ −0.3, read from Fig. 3.1).
- Ying & Canuto 1996 and Johansson & Wallin 1996 also give self-consistent solutions (cited secondhand).

**Known failures and criticisms:**
- Where P/ε ≪ 1 (outer boundary layer, centrelines, jets, wakes), EARSMs do worse than a constant-Cμ eddy viscosity (Wallin, p. 19).
- Neglecting the advection of the anisotropy fails in curved and vortical flow (Wallin & Girimaji vortex; Rumsey, Gatski & Morrison).
- The algebraic forms are singular at large η unless regularised.
- Pressure-strain models are wrong near separation, and EARSMs over-predict the bubble (Jeyapaul & Rumsey 2013, hump DNS).
- The published coefficients depend on η₁ and η₂, which do not change when the velocity is reversed.

**Not found:** pointwise use of the P = ε elimination with no transported scale in separated flow. Also not found: an a-priori test of N/R12 against |Ω|/|S| on hill DNS. ML tensor-basis work (Ling et al. 2016; Schmelzer et al. 2020) keeps a transported time scale. Confidence is low-medium; Jongen & Gatski 1998 was not checked.

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Gatski & Speziale 1993 / Girimaji 1996 equilibrium EARSM; Speziale & Mac Giolla Mhuiris 1989 (equilibrium depends only on Ω/S)
difference: the P=ε elimination used pointwise from mean fields in separated flow (an application, not a new statement)
would_change: a showing that pointwise mean-field-only use is a materially different closure (to N2); a published zero-equation equilibrium EARSM confirms N1
```

### Papers to register
| GatskiSpeziale1993 | Gatski, T. B. & Speziale, C. G. (1993). On explicit algebraic stress models for complex turbulent flows. J. Fluid Mech. 254, 59-78; ICASE 92-58 (NASA CR-189725) | https://ntrs.nasa.gov/citations/19930006292 | prior_art (wildcard F1, F2): pp. 1-20 read | open NTRS (upload) |
| Girimaji1996 | Girimaji, S. S. (1996). Fully explicit and self-consistent algebraic Reynolds stress model. Theor. Comput. Fluid Dyn. 8, 387-402; ICASE 95-82 (NASA CR-198243) | https://ntrs.nasa.gov/citations/19960029070 | prior_art (wildcard F2): pp. 1-6 read | open NTRS (upload) |
| Wallin2000thesis | Wallin, S. (2000). Engineering turbulence modelling for CFD with a focus on explicit algebraic Reynolds stress models. PhD thesis, KTH (includes Wallin & Johansson 2000, JFM 403, 89-132) | https://www.mech.kth.se/thesis/2000/phd/phd_2000_stefan_wallin.pdf | prior_art (wildcard F2): pp. 15-20 read | open (upload) |
| SpezialeGatskiMhuiris1989 | Speziale, C. G., Gatski, T. B. & Mac Giolla Mhuiris, N. (1989). A critical comparison of turbulence models for homogeneous shear flows in a rotating frame. NASA CR-181864 / ICASE 89-43 | https://ntrs.nasa.gov/citations/19890018606 | prior_art (wildcard F2): abstract only | open NTRS (upload) |
| SpezialeMhuiris1989 | Speziale, C. G. & Mac Giolla Mhuiris, N. (1989). Scaling laws for homogeneous turbulent shear flows in a rotating frame. Phys. Fluids A 1, 294-301 | doi? | prior_art (wildcard F2): abstract only | wanted |
| Spalart2000 | Spalart, P. R. (2000). Strategies for turbulence modelling and simulations. Int. J. Heat Fluid Flow 21, 252-263 | doi? | prior_art (wildcard F1): via Sabnis 2021; not read | wanted |
| Sabnis2021 | Sabnis, K., Babinsky, H., Spalart, P. R., Galbraith, D. S. & Benek, J. A. (2021). Analysis and extension of the quadratic constitutive relation for RANS methods. Aeronaut. J. 125(1292), 1746-1767 | 10.1017/aer.2021.42; https://www.repository.cam.ac.uk/handle/1810/321473 | prior_art (wildcard F1): read via summary to section 4.2 | open (upload) |
| Aydin2009 | Aydın, İ. (2009). Nonlinear mixing length model for prediction of secondary currents in uniform channel flows. J. Hydraul. Eng. 135(2), 146 (title unverified) | 10.1061/(ASCE)0733-9429(2009)135:2(146) | prior_art (wildcard F1): abstract only | wanted |
| JeyapaulRumsey2013 | Jeyapaul, E. & Rumsey, C. (2013). Analysis of highly-resolved simulations of 2-D humps toward improvement of second-moment closures. AIAA 2013-0684 | https://ntrs.nasa.gov/citations/20130003229 | prior_art (wildcard F2): abstract only | open NTRS (upload) |
| Ling2016 | Ling, J., Kurzawski, A. & Templeton, J. (2016). Reynolds averaged turbulence modelling using deep neural networks with embedded invariance. J. Fluid Mech. 807, 155-166 | https://www.osti.gov/pages/servlets/purl/1333570 | prior_art (wildcard F2): not read | open (upload) |
| Schmelzer2020 | Schmelzer, M., Dwight, R. P. & Cinnella, P. (2020). Discovery of algebraic Reynolds-stress models using sparse symbolic regression. Flow Turbul. Combust. 104, 579-603 | https://arxiv.org/abs/1905.07510 | prior_art (wildcard F2): abstract only | open (upload) |
| WeatherittSandberg2016 | Weatheritt, J. & Sandberg, R. (2016). A novel evolutionary algorithm applied to algebraic modifications of the RANS stress-strain relationship. J. Comput. Phys. 325, 22-37 | doi? | prior_art (wildcard F2): not read | wanted |
| PecnikIaccarino2007 | Pecnik, R. & Iaccarino, G. (2007). CTR Annual Research Briefs, 333-344 (normal-stress anisotropy extension of the stress-strain relation) | https://web.stanford.edu/group/ctr/ResBriefs07/29_pecnik_pp333_344.pdf | prior_art (wildcard F1): not read | open (upload) |

All three read PDFs were downloaded through the fetch tool into /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/:
- Girimaji 1995: webfetch-1797108622793-2bw6s3.pdf
- Gatski & Speziale 1992: webfetch-1797108726606-i3mkvz.pdf
- Wallin thesis: webfetch-1797108751299-i3qnrx.pdf

These are untrusted copies; nothing was written to the repository.