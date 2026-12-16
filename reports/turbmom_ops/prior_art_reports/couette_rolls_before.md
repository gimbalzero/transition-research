# Prior art BEFORE: resolved Couette rolls from a derived anisotropy (D81)

Stored verbatim from the prior-art checker, 2026-12-16, commit 20d7901.

## Prior-art report: resolved Couette rolls from a derived anisotropy (stage BEFORE, commit 20d7901)

**Depth: standard.** I read three sources in full:
- **Coleman, Garbaruk & Spalart 2014** (NTRS 20140016390), all 8 pp.
- **Nisizima & Yoshizawa 1986** (Seisan Kenkyu 38(1)), all 4 pp.
- **Piquet 2005** (C. R. Mécanique 333), all 7 pp.

I also read pp. 1-9 of Speziale & Ngo 1987. Everything else comes from abstracts or snippets. I did not repeat `core_mixing_before.md`.

### 1. Steady 2D-3C RANS of Couette flow with resolved rolls
- **Spalart, Garbaruk & Strelets 2014, IJHFF** (abstract only):
  - Couette flow is solved with steady, x-independent RANS, spanwise periodic, with all three velocity components (U, V, W).
  - Only eddy-viscosity models with QCR sustain the rolls.
  - Linear eddy-viscosity models damp the rolls even when started from a converged QCR solution. An EARSM "surprisingly" also fails to generate them.
- **Coleman, Garbaruk & Spalart 2014** (read in full) run SA/QCR in this mode on Couette-Poiseuille flow:
  - The QCR constant comes from Spalart 2000, so it is fitted. c_cr1 = 0.3 is from an earlier report and I did not re-check it here.
  - The rolls "account for sometimes half of the momentum transfer in the core".
  - That transfer "depends quite strongly on the rolls' spanwise spacing, which is arbitrary within a range". The equations accept rolls only over a band of wavelengths.
  - L_z/h = 2 gives the best agreement at both walls. The DNS spacing is near π. Results are shown for L_z/h = 2.00, 2.86 and 3.64 (Figs 9-10).
  - So the spanwise period is a free input that changes the answer. Under the strict rule, the period would itself have to be derived or selected by the flow.
  - No pure-Poiseuille (channel) roll run is reported. The paper says much stronger pressure gradients are needed to prevent domain-filling rolls in the DNS.
- **Garbaruk, Coleman & Spalart, FTC 2015** (abstract only): some nonlinear constitutive relations give domain-filling vortices, which improve core mixing and raise the APG-side Cf by up to about 30% depending on the spacing.
- **Not found:** channel drag with roll-resolving QCR, or whether rolls appear in the channel under the same model.
- **Mechanism:**
  - In streamwise-invariant flow, the streamwise vorticity is forced only by ∂²(vv−ww)/∂y∂z and (∂²_y−∂²_z)vw. A linear eddy viscosity makes these purely diffusive. This step is from memory, unverified; its 2D analogue is stated in Speziale & Ngo 1987, eqs 12-13.
  - The EARSM failure shows that having a normal-stress difference is not enough on its own to produce rolls.

### 2. Anisotropy coefficients without fitting
- **Crow 1968** (abstract): the initial response is elastic and linear in strain, so it contains no normal-stress difference.
- **Piquet 2005** (read in full):
  - Gives exact small-time RDT expansions to third order in the cumulated strain A* and rotation W, starting from isotropy.
  - The leading term is b = −(4/15)A*. The second-order terms (A*² − ⅓{A*²}I) and the commutator (A*W − WA*) have exact rational coefficients.
  - Piquet notes these expansions coincide with the EARSM tensor forms.
  - The catch: setting t = α q²/ε gives C_μ = −8α/15. The time scale α is not fixed by RDT, so converting exact RDT coefficients into a constitutive relation leaves one undetermined number.
- **Speziale 1987** (read via Speziale & Ngo 1987): C_D = C_E = 1.68, called "the new empirical constant", so fitted. The fitting target is not stated in the pages read.
- **Yoshizawa TSDIA, as implemented by Nisizima & Yoshizawa 1986** (read in full):
  - C_τ1 = 0.07 and C_τ3 = −0.015 were "optimized in channel-flow analysis". C_τ2 = −0.1 is a provisional choice. C_ν = 0.094 was optimized to the log law.
  - So the TSDIA form is theory, but the constants are fitted.
  - The same model gives rectangular-duct secondary flow in good qualitative agreement with Melling & Whitelaw.
  - Nisizima & Yoshizawa 1987 (AIAA J. 25, 414) applied it to channel and Couette flow; not read. The geometry is probably 1-D (y only); unverified.
- **Rubinstein & Barton 1990** (abstract): an RNG quadratic algebraic model in which "all constants are derived… no adjustable constants". It permits unequal normal stresses for secondary flow.
- **Barton 2000** (thesis, abstract):
  - In a square duct this model is within 20% over the central 80% of the duct, but errors exceed 300% near the walls and corners.
  - The wall correction is calibrated on channel DNS.
  - Underneath, RNG k-ε has its own calibration: β = 0.012 matched to κ = 0.4 (Yakhot 1992, already in the register).
- **Gatski & Speziale 1993:** coefficients come from the SSG pressure-strain model, which is calibrated (earlier report).
- **Pope 1975 and Taulbee 1992:** not checked this session. From memory (unverified), both take their coefficients from a calibrated pressure-strain model.

### 3. Square-duct test
I found no model with derived coefficients shown to predict the duct secondary-velocity magnitude correctly. Myong 2003 (snippet) reports one nonlinear model under-predicting the secondary flow by an order of magnitude. Mompean et al. 1996 (a priori test of several nonlinear k-ε models against DNS) was not read.

### 4. What is untried (medium-low confidence)
- **Not found:**
  - A 2D-3C Couette roll solve whose anisotropy coefficients are derived rather than fitted. This includes RNG or RDT coefficients, and coefficients set by a numerical Navier-Stokes solution.
  - Any roll-resolving RANS result for channel flow, so the opposite-sign test has not been run in published form.
  - A published rule that sets the roll spanwise period from first principles.
- **Closest published:**
  - Fitted-QCR Couette rolls (Spalart et al. 2014; Coleman et al. 2014).
  - The "no adjustable constants" RNG model, tested on a duct but not on Couette (Rubinstein & Barton 1990; Barton 2000).
  - Exact RDT coefficients with α left open (Piquet 2005).

### Unobtained papers that would change the rating
- Spalart, Garbaruk & Strelets (2014), "RANS solutions in Couette flow with streamwise vortices", IJHFF 49, 128-134 (DOI not retrieved).
- Garbaruk, Coleman & Spalart (2015, FTC), Couette-Poiseuille roll RANS (DOI not retrieved).
- Rubinstein & Barton (1990), Phys. Fluids A 2, 1472, DOI 10.1063/1.857595.
- Nisizima & Yoshizawa (1987), "Turbulent channel and Couette flows using an anisotropic k-ε model", AIAA J. 25(3), 414-420.
- Barton (2000), PhD thesis, U. Tennessee.
- Mompean et al. (1996), Phys. Fluids 8, 1856, DOI 10.1063/1.868968.
- Crow (1968), JFM 33(1), 1.

If the 1987 Couette paper or any RNG work resolves Couette rolls with the RNG coefficients, the rating falls to N1.

### Papers to register
```
| ColemanGarbarukSpalart2014 | Coleman, G. N., Garbaruk, A. & Spalart, P. R. (2014). Direct numerical simulation and theories of wall turbulence with a range of pressure gradients. Conference paper, NTRS 20140016390 | https://ntrs.nasa.gov/citations/20140016390 | prior_art (Couette rolls 2D-3C BEFORE): SA/QCR roll mode; core transfer depends on arbitrary L_z (best L_z/h=2 vs DNS π); read in full | open NTRS (upload) |
| SpalartGarbarukStrelets2014 | Spalart, P. R., Garbaruk, A. & Strelets, M. (2014). RANS solutions in Couette flow with streamwise vortices. Int. J. Heat Fluid Flow 49, 128-134 | doi? | prior_art (Couette rolls 2D-3C BEFORE): only QCR sustains rolls; LEVM and EARSM do not; abstract only | wanted |
| GarbarukColemanSpalart2015 | Garbaruk, A., Coleman, G. N. & Spalart, P. R. (2015). Couette-Poiseuille DNS, theories and modelling with streamwise vortices. Flow Turbul. Combust. (details?) | doi? | prior_art (Couette rolls 2D-3C BEFORE): nonlinear CR rolls improve core mixing; abstract only | wanted |
| NisizimaYoshizawa1986 | Nisizima, S. & Yoshizawa, A. (1986). Numerical simulation of a turbulent rectangular-duct flow by the anisotropic k-ε model. Seisan Kenkyu 38(1), 46-49 | https://repository.dl.itc.u-tokyo.ac.jp/record/19964 | prior_art (Couette rolls BEFORE): TSDIA-form constants Cτ1=0.07, Cτ3=−0.015 optimized on channel, Cτ2=−0.1 provisional; read in full | open repository (upload) |
| NisizimaYoshizawa1987 | Nisizima, S. & Yoshizawa, A. (1987). Turbulent channel and Couette flows using an anisotropic k-epsilon model. AIAA J. 25(3), 414-420 | doi? | prior_art (Couette rolls BEFORE): citation only | wanted |
| Piquet2005 | Piquet, J. (2005). Structure des développements de distorsion rapide à petits temps en turbulence homogène. C. R. Mécanique 333, 257-263 | 10.1016/j.crme.2004.11.004 | prior_art (Couette rolls BEFORE): exact small-time RDT expansions of b to O(t^3); C_μ = −8α/15 with α free; read in full | open (upload) |
| RubinsteinBarton1990 | Rubinstein, R. & Barton, J. M. (1990). Nonlinear Reynolds stress models and the renormalization group. Phys. Fluids A 2(8), 1472-1476 | 10.1063/1.857595 | prior_art (Couette rolls BEFORE): quadratic model, "no adjustable constants"; abstract only | wanted |
| Barton2000 | Barton, J. M. (2000). Renormalization group analysis of turbulent flow in a square duct. PhD thesis, Univ. Tennessee | https://trace.tennessee.edu/utk_graddiss/8225 | prior_art (Couette rolls BEFORE): duct within 20% in core, >300% near walls; wall fix calibrated on channel DNS; abstract only | open (check) |
| Rubinstein1992 | Rubinstein, R. (1992). Renormalization group methods for the Reynolds stress transport equations. CMOTT Research Briefs, NTRS 19930006611 | https://ntrs.nasa.gov/citations/19930006611 | prior_art (Couette rolls BEFORE): RG pressure-strain constants computed; abstract only | open NTRS (upload) |
| SpezialeNgo1987 | Speziale, C. G. & Ngo, T. (1987). Numerical solution of turbulent flow past a backward facing step using a nonlinear K-ε model. ICASE 87-74, NASA CR-178421 | https://ntrs.nasa.gov/citations/19880005807 | prior_art (Couette rolls BEFORE): C_D=C_E=1.68 "empirical constant"; pp. 1-9 read | open NTRS (upload) |
| Myong2003 | Myong, H. K. (2003). Evaluation of nonlinear models on predicting turbulence-driven secondary flow (KSME conference) | https://koreascience.or.kr/article/CFKO200333239350899.page | prior_art (Couette rolls BEFORE): one nonlinear model under-predicts duct secondary flow ×10; snippet only | ? |
```
Updates to existing rows: Speziale1987 (C_D = C_E = 1.68, empirical, via Speziale & Ngo); Crow1968 (JFM 33(1), 1; abstract only); Mompean1996 (DOI 10.1063/1.868968 confirmed by snippet).

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Spalart, Garbaruk & Strelets 2014 / Coleman, Garbaruk & Spalart 2014 (steady 2D-3C Couette rolls with fitted QCR); Rubinstein & Barton 1990 (RNG quadratic CR "without adjustable constants", duct only)
difference: no published roll-resolving Couette solve with derived (unfitted) anisotropy coefficients, no channel run of the same model, and no derived spanwise period found
would_change: a paper resolving Couette rolls with RNG/TSDIA/RDT-derived coefficients (e.g. Nisizima & Yoshizawa 1987 if it is 2D-3C) would lower it to N1
```

Secondary parts:
- RDT and Crow coefficients as exact limits: published, N0 (Piquet 2005).
- The roll mechanism needing a normal-stress difference: textbook, N0.
- The undetermined time scale α and the arbitrary spanwise period are published obstacles that the item would have to remove.
