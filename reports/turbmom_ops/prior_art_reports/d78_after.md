PRIOR-ART REPORT: D78 (scoped negative), stage AFTER, main d309db3, 2026-12-16

**Already known?** Partly. Taking each conclusion in turn:
- **(a) B cannot be seen by any Galilean-invariant growth-rate or energy condition posed on a log layer.** This is the textbook overlap argument in another form. The overlap layer fixes only dU/dy = u_τ/(κy); B is an integration constant set by the inner layer (Millikan 1938; Tennekes & Lumley 1972). Österlund et al. 2000 state that the slope method "cannot determine" B. The point that a roughness shift ΔU⁺ moves B and leaves κ unchanged is from memory (Pope 2000): unverified. D78 adds the explicit scaling statement for linear operators with an eddy viscosity. N1.
- **(b) Energy neutrality on a log layer gives κ 0.624 / 0.564.** Not found. The parts are published:
  - Malkus 1956: marginality plus maximum dissipation gives κ "within experimental error" (abstract).
  - Serrin and Joseph energy theory (not read).
  - Linear operators with an eddy viscosity in the operator, showing transient growth at the measured profile (del Álamo & Jiménez 2006; Pujals et al. 2009; Hwang & Cossu 2010; abstracts or secondary only).
  - Townsend 1976 gets κ ≈ 0.32 from an energy argument (secondary source).
  
  No source poses Reynolds–Orr neutrality as an equation for κ. N2.
- **(c) Modal neutrality picks a near-laminar κ.** Reynolds & Tiederman 1967 (abstract) computed "neutral stability curves for a representative two-parameter family" under the molecular operator. Measured profiles were stable, with a neutral Reynolds number 25 times the observed one (as quoted by Ierley & Malkus 1988). Kashyap et al. 2024 note that ν_t = 0 is the Cess family at κ = 0. No one tuned κ under an eddy-viscosity operator. N1 for the molecular operator; N2 for the two eddy-viscosity operators.
- **(d) Free shear.** The modal part is classical: the parallel tanh layer has Re_c = 0 (Betchov & Szewczyk 1963, confirmed in Bhattacharya et al. 2006). The energy statements were not found: no energy-stable parallel layer with a velocity jump at any bounded viscosity, and no energy-neutral jet or wake. There is a named tension. Bhattacharya et al. say energy considerations "demand" a non-zero Re below which disturbances cannot extract energy (citing Lorentz 1907, Prandtl 1935, Lin 1955). Their setting is the 2-D spreading layer, while D78 uses 3-D α = 0 fields on a parallel unbounded layer, so this is not a direct conflict. N2.
- **(e) B = (ln 4κ − 1)/κ < 0.** Malkus 1956 reports that the boundary constant comes out "smaller than observed" (abstract). Reynolds & Tiederman 1967 find that the maximum-dissipation marginal profile disagrees with experiment. The closed form was not found. N2.

**Sen & Veeravalli (now read).** The disturbance stress is Pope's (1975) anisotropic form, with the eddy viscosity E taken from the mean profile and an anisotropy function λ = C k/(−u′v′). They write that C "is a constant that needs to be matched from experimental data". Three empirical forms of λ are used, fitted to Klebanoff's data (Current Science 2000, p. 843). The result is **unstable** wall modes, with α⁺ 0.03–0.18 and inner scaling at R 5000–17000. They report no neutral state and no κ. The operator therefore carries a fitted coefficient (it fails R4) and is not a marginality derivation. Iyer et al. 2019 describe the result as "growth instead of decay".

**Criticisms of marginality.** Reynolds & Tiederman 1967; Gol'dshtik, Sapozhnikov & Shtern 1970 (snippet: Malkus's hypothesis "invalid"; unverified); Iyer et al. 2019 (averaged-perturbation eigenvalues are damped, λ_a = −0.042 at Re_τ 180); Kashyap et al. 2024.

**Untried, as far as I can tell (medium-low confidence).** No published work does any of these:
- κ from eddy-viscosity energy neutrality;
- tuning a family to neutrality under L_ev0 or L_ev1;
- energy statements for parallel free layers with an eddy viscosity.

The nearest works I could not read are Malkus 1956, Reynolds & Tiederman 1967, Joseph 1976, Lessen 1978 and Goldshtik & Shtern 1969–81. Any of them could hold (b) or (d).

**Not read; the owner could supply these:**
- Malkus 1956, 10.1017/S0022112056000342
- Reynolds & Tiederman 1967, 10.1017/S0022112067000308
- Reynolds & Hussain 1972, JFM 54, 263–288 (DOI not found)
- Lessen 1978, 10.1017/S0022112078002268
- Ierley & Malkus 1988, 10.1017/S0022112088000503
- Sen & Veeravalli 1998, Sadhana 23, 167–193 (DOI not found)
- Sen & Veeravalli 2000a, 10.1007/BF02703624
- Sen et al. 2007, 10.1007/s12046-007-0005-y (the WRAP record says CC-licensed; not verified)
- del Álamo & Jiménez 2006, https://oa.upm.es/88859/1/energyamplification.pdf (403 for me)
- Pujals 2009, HAL hal-01021124 (blocked)
- Joseph 1976 (book); Busse 1970; Goldshtik & Shtern (mathnet.ru)

Sources: Current Science 79(6) 840–848, https://www.currentscience.ac.in/Volumes/79/06/0840.pdf ; ICME2007-KEY-02, https://me.buet.ac.bd/public/old/icme/icme2007/Proceedings/PDF/ICME07-KEY-02.pdf ; https://arxiv.org/abs/physics/0604009 ; Iyer et al. 2019 core reader (CC BY) ; https://arxiv.org/html/2406.13446v1 ; https://arxiv.org/abs/2201.01540 ; Cambridge abstract pages for Reynolds & Tiederman 1967, Ierley & Malkus 1988 and Lessen 1978 ; https://www.mech.kth.se/~jens/zpg/art/PHF_12_1_2000.pdf (snippet).

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Reynolds & Tiederman 1967 (neutral curves of a two-parameter channel family; measured profile stable; max-dissipation marginal profile fails), with Malkus 1956
difference: energy-criterion neutrality with eddy viscosity (log-layer κ 0.624/0.564, channel 0.76-1.06), the eddy-viscosity modal tuning, and the absence of energy-neutral planar free layers; nearest work not excluded
would_change: Malkus 1956, Joseph 1976 or Lessen 1978 full text posing energy or eddy-viscosity neutrality for κ or free layers -> N1
```
Sub-ratings: (a) N1, (b) N2, (c) N1 for the molecular operator and N2 for the two eddy-viscosity operators, (d) N2 (modal part N0: Betchov & Szewczyk 1963), (e) N2.

**Compared with BEFORE.** The BEFORE rating was N1 for the idea. The AFTER rating is N2. The modal half of the conclusion repeats Reynolds & Tiederman, but the energy-criterion and free-shear findings have no published match at this depth. Sen & Veeravalli's operator is fitted (its coefficient C is matched to data), and it gives instability, not a derived neutral κ.

**novelty.json fields**
- title: D78 marginal stability cannot set kappa and B (scoped negative)
- rating: N2
- confidence: medium
- depth: standard
- read_in_full: [SenVeeravalli2000b, SenICME2007, Bhattacharya2006]
- nearest: Reynolds & Tiederman 1967 with Malkus 1956
- difference: energy-neutral eddy-viscosity κ (log layer and channel), eddy-viscosity modal tuning, no energy-neutral planar free layers

**prior_art.md summary.** D78 AFTER, rated N2 (standard depth, 3 sources read in full). B's invisibility to log-layer conditions is the classical overlap argument in another form (N1): B is an integration constant set by the inner layer. That modal neutrality lands far from the measured κ is Reynolds & Tiederman 1967 (neutral curves of a two-parameter family, a factor of 25 in Re) for the molecular operator (N1). Malkus 1956 had already reported that the extremum gives a B that is too small (N2 for the closed form). The Re_c = 0 of the parallel mixing layer is Betchov & Szewczyk 1963. Not found: κ from eddy-viscosity energy neutrality (0.624/0.564), and energy-neutral states for parallel free layers. Bhattacharya et al. 2006 claim, for the 2-D spreading layer, that energy considerations require a non-zero critical Re; this is a tension, not a conflict. Sen & Veeravalli's anisotropic operator carries a coefficient C matched to data and gives unstable wall modes, not a derived κ.

**papers.md rows**
```
| SenVeeravalli2000b | Sen, P. K. & Veeravalli, S. V. (2000). Hydrodynamic stability theory and wall turbulence. Current Science 79(6), 840-848 | https://www.currentscience.ac.in/Volumes/79/06/0840.pdf | prior_art (D78 after): read in full; λ = C k/(-u'v'), C matched to data; unstable wall modes | open (upload) |
| SenICME2007 | Sen, P. K., Veeravalli, S. V., Carpenter, P. W. & Joshi, G. (2007). Organised structures in wall turbulence. Proc. ICME2007, Dhaka, KEY-02 | https://me.buet.ac.bd/public/old/icme/icme2007/Proceedings/PDF/ICME07-KEY-02.pdf | prior_art (D78 after): read in full | open (upload) |
| Sen1998 | Sen, P. K. & Veeravalli, S. V. (1998). On the behaviour of organized disturbances in a turbulent boundary layer. Sadhana 23, 167-193 | doi? | prior_art (D78 after): not obtained; defines E and λ | wanted |
| Bhattacharya2006 | Bhattacharya, P., Manoharan, M. P., Govindarajan, R. & Narasimha, R. (2006). The critical Reynolds number of a laminar mixing layer. arXiv:physics/0604009 | https://arxiv.org/abs/physics/0604009 | prior_art (D78 after): read in full | open (upload) |
| BetchovSzewczyk1963 | Betchov, R. & Szewczyk, A. (1963). Stability of a shear layer between parallel streams. Phys. Fluids 6(10), 1391-1396 | doi? | prior_art (D78 after): cited via Bhattacharya2006 | wanted |
| ReynoldsHussain1972 | Reynolds, W. C. & Hussain, A. K. M. F. (1972). The mechanics of an organized wave in turbulent shear flow. Part 3. J. Fluid Mech. 54(2), 263-288 | doi? | prior_art (D78): abstract only | wanted |
| Goldshtik1970 | Gol'dshtik, M. A., Sapozhnikov, V. A. & Shtern, V. N. (1970). (Malkus hypothesis tested numerically; details unverified) | doi? | prior_art (D78 after): snippet only | wanted |
```
Updates:
- Sen2000: Sadhana 25, 423-437, DOI 10.1007/BF02703624, title "Behaviour of organised disturbances in fully developed turbulent channel flow".
- Sen2007: five authors (with Josan, P. S.), "Organised structures in wall turbulence as deduced from stability theory-based methods", Sadhana 32(1-2), 51-64, DOI 10.1007/s12046-007-0005-y.
- Iyer2019: JFM 875, 758-780, CC BY, ~70% read.
- ReynoldsTiederman1967: add the abstract text.
- Ierley1988: abstract read.
