**Prior-art report: I16 / charter T1 (scout_2026-12-12b §A), origin/main, 2026-12-12**

Reading status: I read in full Menter 1993 (AIAA 93-2906), Eisfeld & Rumsey (NTRS 20200002457), and Michelassi, Durbin & Mansour 1996 pp. 73–84. I also read Bradshaw's 1980 Citation Classic and the NTRS abstracts of Hunt, Spalart & Mansour 1987 and Johnson 1989. I did not open BFA 1967, Johnson & King 1985, Chen & Patel 1988, Rodi 1991, Le, Moin & Kim 1997 or Bradshaw & Wong 1972.

**Already known?** Most of the parts are published. The combination is not, as far as I found.
- **The frame is Bradshaw, Ferriss & Atwell (1967).** They turned the energy equation into a transport equation for τ, closed with empirical functions for intensity, diffusion and dissipation, and kept advection. Bradshaw 1980: their method "completely avoided eddy viscosity assumptions".
- **The identity l_m = L·ε/P is published in another form.** Menter 1993 eq. 18 gives τ = ρ√(P_k/ε)·a1·k. His motivation is the same imbalance, from the other side: under APG, P/ε > 1 (Driver's data), so a two-equation model over-predicts τ. SST caps it with ν_t = a1k/max(a1ω, ΩF2), a1 = 0.31, F2 limiting it to wall layers.
- **A dissipation length capped by the wall length, applied after reattachment, is published as the Yap correction** (Yap, cited via Eisfeld & Rumsey). It adds the source S = max[0.83(ε²/k)(L_t/ℓ_log − 1)(L_t/ℓ_log)², 0] to the ε equation, with L_t = k^{3/2}/ε and ℓ_log = c_μ^{−3/4}κd. The correction exists because transported L_t "exceeds the value … in the logarithmic part" near reattachment. Eisfeld & Rumsey bound it with a tanh switch (χ_T = 1, A = 31) inside SSG/LRR-ω. On the Driver & Seegmiller step it is active downstream to x/H ≈ 16 and improves C_f after reattachment. On the NASA hump it moves reattachment further from experiment. This is the closest published relative of T1's "L_a stays wall-sized" (one-sided cap, k-based, no τ̂ factor).
- **Prescribed l_ε ∝ y near the wall is the two-layer model.** Chen & Patel 1988; Rodi 1991; Wolfshtein 1969 as the origin, unverified. The form l_ε = c_l y(1 − e^{−R_y/A_ε}) is from vendor documentation; the constants are unverified.
- **A dissipation length from geometry plus shear:** Hunt, Spalart & Mansour 1987, 1/L_ε ≈ 0.27/y + 0.46(dU/dy)/√v′². It was tested on the flat plate, sink, oscillatory and channel flows.

**Known failures (verified unless marked)**
- **Slow recovery is generic.**
  - Menter 1993 (k-ε, k-ω, BSL, SST): "All models fail to capture the relaxation downstream of reattachment correctly". He cites Abid et al. 1991 that the same holds for anisotropic models.
  - Michelassi et al. 1996: Rodi's (1991) two-layer model recovers "too slowly"; they place the problem in "the k−ε frame and not … the wall treatment".
  - Laurence & Durbin (CTR 1996, search summary): the problem is "virtually all turbulence transport models".
- **Most relevant to T1's claim (Michelassi et al. 1996, v2f against the Le–Moin DNS budget).** In the recovery region the modelled k budget agrees well with DNS: convection is in "very good agreement", ε levels are "well predicted", and production and diffusion are good. Even so, ν_t is underestimated there and the profiles recover too slowly. So a transported-energy model with the right P, ε and advection still had too short an effective length. In T1's terms, the failure sat in the stress–energy link (τ/k or v²/k), not in ε/P. The authors attribute it to gradient diffusion.
- **Johnson–King:** Menter says algebraic-length models, Johnson–King included, become "very complicated and often ambiguous" in massively separated flows. Its record on the step is not found.
- **SST on the step** (Menter): reattachment 6.4 against 6.4 measured, but recovery still wrong.
- **BFA in free shear and on separation:** Bradshaw notes that half the citations were "unfavourable". Specific failures were not checked.

**Couette:** I found no source testing BFA, Johnson–King, a two-layer model or SST against Couette DNS core mixing lengths. One near-wall two-equation comparison (unibo index; not opened) reports failure on Couette structure.

**What is untried (moderate confidence, about 65%; only open sources searched)**
- A dissipation length L_a = κ_a·d·D·min(τ/τ_w, 1) built on the shear stress ratio. I found no use of that ratio in a dissipation or length scale.
- An algebraic, always-on wall dissipation length inside a τ-transport model applied in the reattached region. Yap/LSC is a one-sided cap on a transported length; the two-layer models switch zones.
- A published reading of the recovery mixing-length excess as ε/P > 1 at a wall-sized L, against D&S or Le–Moin–Kim budgets. I did not find one, but I did not read the Le–Moin–Kim budget figures.

**Sources (open URL where available)**
- Menter 1993, AIAA 93-2906 (NASA-TM-111629): https://ntrs.nasa.gov/citations/19960044572
- Eisfeld & Rumsey, "Length-Scale Correction for Reynolds Stress Modeling", AIAA paper (year and number unverified): https://ntrs.nasa.gov/citations/20200002457
- Michelassi, Durbin & Mansour 1996, CTR Summer Program: https://ntrs.nasa.gov/citations/19970014657
- Bradshaw 1980, Citation Classic: https://garfield.library.upenn.edu/classics1980/A1980KP10900001.pdf
- Hunt, Spalart & Mansour 1987, CTR Summer Program: https://ntrs.nasa.gov/citations/19880013720
- Johnson 1989, NASA CP-10038: https://ntrs.nasa.gov/citations/19910001537
- BFA 1967, JFM 28, 593–616 (abstract only): https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/calculation-of-boundarylayer-development-using-the-turbulent-energy-equation/D292B91238EF06D3B47CC24392313736
- Johnson & King 1985, AIAA J 23, 1684–1692 (citation via Menter ref. 3; not read)
- Chen & Patel 1988, AIAA J 26(6); Rodi 1991, AIAA 91-0216 (citations via Menter refs 7–8; not read)

**Papers to register**

| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Menter1993 | Menter, F. R. (1993). Zonal two equation k-ω turbulence models for aerodynamic flows. AIAA Paper 93-2906 (NASA-TM-111629) | https://ntrs.nasa.gov/citations/19960044572 | prior_art (I16): eq. 18 τ=√(P/ε)a1k; a1=0.31; "all models fail" recovery after step; read in full | wanted (open NTRS, upload) |
| EisfeldRumsey2020 | Eisfeld, B. & Rumsey, C. Length-scale correction for Reynolds stress modeling. AIAA paper (NTRS 20200002457; year/number unverified) | https://ntrs.nasa.gov/citations/20200002457 | prior_art (I16): Yap correction form, LSC on D&S step and hump; read | wanted (open NTRS, upload) |
| Michelassi1996 | Michelassi, V., Durbin, P. A. & Mansour, N. N. (1996). Prediction of the backflow and recovery regions in the backward facing step at various Reynolds numbers. CTR Proc. Summer Program 1996, 73–? | https://ntrs.nasa.gov/citations/19970014657 | prior_art (I16): k budget vs Le–Moin DNS; ν_t low in recovery; Rodi 1991 slow recovery; pp. 73–84 read | wanted (open NTRS, upload) |
| Hunt1987 | Hunt, J. C. R., Spalart, P. R. & Mansour, N. N. (1987). A general form for the dissipation length scale in turbulent shear flows. CTR Proc. Summer Program 1987 | https://ntrs.nasa.gov/citations/19880013720 | prior_art (I16); abstract only | wanted (open NTRS) |
| Bradshaw1980cc | Bradshaw, P. (1980). Citation Classic commentary on Bradshaw, Ferriss & Atwell 1967. Current Contents 46, 270 | https://garfield.library.upenn.edu/classics1980/A1980KP10900001.pdf | prior_art (I16); read | open URL |
| Johnson1985 | Johnson, D. A. & King, L. S. (1985). A mathematically simple turbulence closure model for attached and separated turbulent boundary layers. AIAA J. 23, 1684–1692 | doi? | prior_art (I16); not read | wanted |
| Johnson1989 | Johnson, D. A. (1989). More accurate predictions with transonic Navier-Stokes methods through improved turbulence modeling. NASA CP-10038 | https://ntrs.nasa.gov/citations/19910001537 | prior_art (I16); abstract only | ? |
| ChenPatel1988 | Chen, H. C. & Patel, V. C. (1988). Near-wall turbulence models for complex flows including separation. AIAA J. 26(6) | doi? | prior_art (I16); not read | wanted |
| Rodi1991 | Rodi, W. (1991). Experience with two-layer models combining the k-ε model with a one-equation model near the wall. AIAA Paper 91-0216 | doi? | prior_art (I16); not read | wanted |
| Abid1991 | Abid, R., Speziale, C. G. & Thangam, S. (1991). Application of a new k-τ model to near wall turbulent flows. AIAA Paper 91-0614 | doi? | prior_art (I16), via Menter ref. 27; not read | wanted |

Also update the existing rows: Bradshaw1967b should read JFM 28, 593–616, with the Cambridge URL above. Menter1994 can point to Menter1993 for the SST definition.
