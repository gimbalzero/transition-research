PRIOR ART REPORT. Stage BEFORE: a premise check of Baumert's π-only k-Ω closure under the goal.md ruling "Taken from published theory". I read the repository on main: goal.md l.37-42, D81 §§0-3, sketches/baumert_closure.md and prior_art_reports/wall_offset_before.md. I did not repeat that report's B search. The report runs past 600 words because the brief asked for five parts with quotations.

Read in full:
- Baumert arXiv:0907.0223v2, the main text.
- Baumert arXiv:1107.5305v2 (2019), all 18 pp.
- Kantha 2004, NPG 11:83, §§1-11.

Read in part: Baumert arXiv:1203.5042v2, §§1-11 (pp. 1-10).

How the numbers map. Substitute ω_W = πΩ into 2012 eqs. 41-42 with ν = K/(πΩ) (eq. 20). This gives α = ½ and β = β* = ζ/π². Then κ² = √ζ/(2π), which is 2012 eq. 53, κ̃ = κζ^{1/4}, and k⁺ = π/√ζ (eq. 51). Every π-number therefore rests on ζ = 1.

**(1) How Baumert obtains each number**

- **ν_t = K/(πΩ)** (2009 eq. 19; 2012 eq. 20). The chain is:
  - Einstein's ν = λ²/2τ (2009 eq. 14), which is the one-dimensional form. The 3-D form is λ²/6τ, so this is a selected branch.
  - τ = λ/u and u = √(2K) (eqs. 15-16).
  - λ = 2R (eq. 17), "This implies (Baumert 2005b)": a postulate about the free path.
  - R² = 2K/ω² with ω = 2πΩ (eqs. 8, 10). This is where π enters: angular frequency against ordinary frequency, plus the factor 2 in λ.
  - κ ≡ (2π)^(-1/2) is a definition (eq. 9: "ω = 2πΩ = Ω/κ²"). It is then identified with von Kármán's constant.
- **ε = ζKΩ/π** (2009 eq. 12; 2012 eq. 26). The 1/π is introduced "for reasons of convenience", and ζ is "a still unknown auxiliary variable". This step fixes C_μ = β* = ζ/π².
- **ζ = 1** (2009 eqs. 58-59; 2012 eqs. 59-60). With ζ = 1, L² = 2πr̄² can be read as a vorticon "fully compressed into a square"; "this is the asymptotically maximum deformation which justifies to set ζ ≡ 1". No equation determines ζ. It is a geometric interpretation chosen after the fact. Baumert then compares 0.399 with measured κ (2009 "Von Kármán's number"). No explicit fit to data is stated. An implicit selection cannot be excluded: he computes an alternative geometry, A_free/A_bound = 4/π (eq. 64), and does not use it.
- **β = β*.** Two postulates give this:
  - Binary annihilation, dn/dt = −βn² (2009 eq. 1). 2012 eq. 1 adds that the n² comes from "two colliding dipoles to generate (with probability ½)" a dissipative configuration.
  - K and Ω are each proportional to n, with the intensive k̄ and ω̄ constant (eq. 20, "solidly mounted").

  Both fields then decay as t⁻¹ (eqs. 21-25), so β_K and β_Ω follow from ν = β_Ω/(πβ_K). Carrying this over to forced flow is an assumption: "When the dipoles behave in general like in free decay then we may use (25)" (2012 §8).
- **α = ½** (2009 eqs. 30-34; 2012 eqs. 37-40). Tennekes' hypothesis is that shear production leaves L unchanged: dL²/dt = 0. Combined with L ∝ K^{1/2}/Ω (dimensional analysis) this gives F_Ω = S²/2π, so α = ½ exactly.
- **σ = σ* = 1.** K and Ω are carried by the same particles, so both diffuse with the particle diffusivity ν (2009 eqs. 26-27). This holds "provided that the intensive variables vary sufficiently weakly in time and space" (2012 after eq. 9). The momentum eddy viscosity is assumed equal to this Brownian diffusivity (2009 Conclusions, assumption 2).
- **σ_d = 0.** There is no cross-diffusion term in the source. The wall enters only as an adiabatic condition (dK/dz = 0); the source has no viscosity.
- **Inconsistencies (my reading).**
  - 2012 footnote 8 admits an algebraic error in 2009 eq. 52, which had κ√((2ζ−1)√ζ).
  - 1107.5305v2 §3 sets the dipole energy to (rω)² but keeps u = √(2K) (eq. 17). The two are inconsistent by a factor √2.

**(2) Fundamental and open premises**

- Fundamental: dimensional analysis (L ∝ K^{1/2}/Ω) and Helmholtz zero circulation.
- Open to question, all physical:
  - the dipole-gas picture;
  - the 1-D Einstein form;
  - λ = 2r̄ and u = √(2K);
  - the convenience 1/π together with ζ = 1;
  - binary annihilation and decay as t⁻¹;
  - Tennekes' hypothesis;
  - equal diffusivities, and Prandtl number 1.

  None of these is an exact symmetry or an exact limit.

**(3) Critiques and tests**

- I found no independent test of the closure on wall flows and no direct critique.
- Kantha, Bao & Carniel 2005 (Ocean Modelling 9:23) re-examined Tennekes' hypothesis and offered "an alternative". I saw the abstract only. A citing snippet says their constants (C_ε1 1.52, C_ε2 1.833) were chosen to give P/ε ≈ 1.6 in homogeneous shear (unverified).
- My algebra, not a sourced statement: Baumert's set gives P/ε = 2 and Sk/ε = π√2 ≈ 4.4 in homogeneous shear.
- On decay as t⁻¹: Baumert admits "many decay experiments lead to m > 1". Kantha 2004 §9.2 reports measured exponents p = 0.5-0.65 and explains the departure from t⁻¹ with Domaradzki & Mellor 1984 (not read).

**(4) Other routes to these numbers**

- **Kantha 2004 §§9.1-9.2 and eq. 63, a second author on the same premises.** For k-ω he gets E_ω1 = 1 and E_ω2 = 2, i.e. C_ω1 = ½ (= α) and C_ω2 = 1 (β/β* = 1). These are from Tennekes and t⁻¹ decay, so they corroborate the premises rather than giving an independent route. C_μ comes from the measured Mellor-Yamada B₁ = 16.6, and the length-scale diffusion coefficient from κ = 0.4 (eq. 44), so neither is from theory.
- **RNG.** C_μ = 0.0845 and σ_k = σ_ε ≈ 0.718 (Fluent documentation). C_ε2 = 1.68 and C_ε1 = 1.42 (the last set via κ, per our d79 report). κ = 0.372 (abstract only). In k-ω form this is β* 0.0845, β/β* ≈ 0.68 and α ≈ 0.42.
- **Saffman invariant.** Decay as t^{-6/5} gives β/β* = 5/6, Wilcox's value (Baumert 2009 quoting Oberlack 2002, not read).
- **TSDIA.** Yoshizawa gives C_μ ≈ 0.09 from the measured Kolmogorov constant (from memory, unverified).
- **RDT.** It gives −uv/k only as a function of the chosen St, so it fixes none of the closure's constants.
- **A canonical computation is available in principle.** Untuned DNS of homogeneous shear would give −uv/k, P/ε and Sk/ε (hence β* and α). Isotropic decay would give β/β*, though the decay exponent depends on the initial spectrum. Condition 2 of the ruling (no other way) is therefore not clearly met for β*, α and β/β*.

**(5) D81 §2: Baumert's closure as host of an RDT algebraic stress relation**

- The parts are published:
  - linear RDT short-time anisotropy (Crow 1968);
  - RDT-constrained algebraic stress models (Shih, Zhu & Lumley 1994, abstract only);
  - EARSM tensor bases (Gatski & Speziale 1993, not read);
  - the π-closure itself.
- I did not find the combination: an RDT t² series with t fixed by matching ν_t, hosted in the π-closure. This part of the search was shallow. Townsend's (1976) equivalent-strain RDT is not excluded.

Part ratings:
- the π-closure constants: N0 (Baumert 2009/2012);
- α = ½ and β = β*: N0, also Kantha 2004;
- RDT-matched t: not checked.

Sources:
- Baumert 2009, arXiv preprint: https://arxiv.org/abs/0907.0223
- Baumert 2012/2013, Phys. Scr. T155: https://arxiv.org/abs/1203.5042
- Baumert 2011/2019, arXiv preprint: https://arxiv.org/abs/1107.5305
- Kantha 2004, NPG: https://npg.copernicus.org/articles/11/83/2004/
- Kantha, Bao & Carniel 2005, doi:10.1016/j.ocemod.2004.03.001 (abstract only)
- Baumert & Peters 2000, JGR, doi:10.1029/1999JC900329 (abstract only)
- Shih, Zhu & Lumley 1994: https://ntrs.nasa.gov/citations/19950005540 (abstract only)
- Fluent RNG documentation: https://www.afs.enea.it/project/neptunius/docs/fluent/html/th/node59.htm

Papers to register:
```
| Baumert2009 | (update) read in full: ζ=1 by geometric interpretation; 1-D Einstein form; λ=2R postulate | arXiv:0907.0223 | prior_art (Baumert premise check) | open |
| Baumert2012 | (update) §§6-10 read; eq. 53 κ̃=κζ^{1/4}; footnote 8 corrects 2009 | arXiv:1203.5042 | prior_art (Baumert premise check) | open |
| Baumert2019 | Baumert, H. Z. (2011, v2 2019). Universal constants and equations of turbulent motion. arXiv | arXiv:1107.5305 | prior_art (Baumert premise check): read in full | open |
| Kantha2004 | Kantha, L. H. (2004). The length scale equation in turbulence models. Nonlin. Processes Geophys. 11, 83-97 | 10.5194/npg-11-83-2004 | prior_art: §§1-11 read; C_ω1=1/2, C_ω2=1 from Tennekes and t^-1 | open |
| KanthaBaoCarniel2005 | Kantha, Bao & Carniel (2005). A note on Tennekes hypothesis and its impact on second moment closure models. Ocean Modelling 9, 23-29 | 10.1016/j.ocemod.2004.03.001 | abstract only | wanted |
| BaumertPeters2000 | Baumert & Peters (2000). Second-moment closures and length scales for weakly stratified turbulent shear flows. JGR 105(C3) | 10.1029/1999JC900329 | abstract only | wanted |
| ShihZhuLumley1994 | Shih, Zhu & Lumley (1994). A new Reynolds stress algebraic equation model. NASA TM | https://ntrs.nasa.gov/citations/19950005540 | abstract only | open NTRS |
```

```
NOVELTY
stage: before
rating: N2
confidence: low
depth: standard
read_in_full: 3
nearest: Shih, Zhu & Lumley 1994 (RDT-constrained algebraic stress model, calibrated) with Baumert 2009/2012 π-closure
difference: RDT t² series as constitutive relation with t fixed by the host's ν_t, hosted in the π-closure; nearest work not excluded
would_change: Townsend 1976 equivalent-strain RDT, or any paper using a truncated linear-RDT series with t from eddy-viscosity matching -> N1
```
The premise itself is published as stated (N0). For the "Taken from published theory" ruling:
- ζ = 1 is an interpretive selection with no equation behind it.
- α and β = β* rest on contested physical hypotheses (Tennekes, decay as t⁻¹).
- A DNS route for β*, α and β/β* exists in principle.
