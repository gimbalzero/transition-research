# Prior-art report: backlog I6, extra-strain sensitivity

Stored verbatim (agent report, 2026-12-11, main at ee1add1). Each source is marked with how much of it was read.

## Prior-art report: backlog I6, extra-strain sensitivity F(e) on the eddy viscosity (main at ee1add1)

Before searching I read the I6 row, the nonlocal STATE seed (lines 244-249), `prior_art_reports/sheartime_rapid_distortion.md` (Shih 1994, already read, not repeated here), `neg_plane_round_jet.md` (a shallow report that did not open Pope 1978) and the papers.md rows. I fetched each source below and say how much of it I read.

### 1. Bradshaw 1973 (AGARDograph 169): primary not obtained
- STO returned 404 and DTIC returned 403, so I could not read the primary.
- **From a secondary source, full text read.** Lucarelli et al. 2018 (Sci. Rep. 8:13926) write the rule as −uv/(ν_t ∂U/∂n) = 1 + α₁e₁/(∂U/∂n) + α₂e₂/(∂U/∂n), where e₁ and e₂ are the geometric and streamline curvature strains. They say "For curved shear layers, Bradshaw found α₁ = α₂ ∼ O(10)". Their own wave data give α ≈ −0.9 to −1.6 (Table 1), which is O(1).
- **From search snippets of AG-169:** the table of contents has sections on "Lateral Convergence or Divergence", "Compression or Dilatation" and "A Simple Correlation Scheme for Small Extra Strain Rates". The text says the effects are "an order of magnitude larger than would be predicted".
- **Curvature form, snippet only:** the alternative form l/l₀ = 1 − βRi has "β of 7 to 10 for a convex surface and 4.5 for a concave". Stable and unstable curvature therefore take different coefficients.
- **Unverified:** separate α values for divergence and dilatation, and whether AG-169 says one α serves all kinds of strain. The primary sources are Smits, Eaton & Bradshaw 1979 (JFM 94, 243) and Bradshaw 1974 (JFM 63); I opened neither. Coleman et al. 2009 (JFM 639) report, from the abstract only, an asymmetry between convergence and divergence.

### 2. Strain/vorticity-sensitive models
- **Pope 1978, full text read** (author copy, 3 pp.).
  - Eq. (11) adds C_ε3·χ to the ε equation, with χ = ω_ij ω_jk s_ki, s and ω scaled by k/2ε (eqs. 9-10), and C_ε3 = 0.79.
  - Round jet: dy½/dx = 0.086 measured against 0.125 for the unmodified k-ε, and the modified model "reproduces the measured spreading rate" (p. 280).
  - Pope states "For two-dimensional flow fields ... the modification has no effect on the model", so the plane jet, plane wake and mixing layer are unchanged.
  - Pope admits these "cannot be claimed as strong supporting evidence" because C_ε3 was fitted.
- **Shih 1994 (realizable k-ε):** already logged. C_μ depends on U*, which contains both S and Ω. It fixes the round/plane ratio and was not tested on a wake.
- **Durbin 1995 (CTR ARB 1994, pp. 97-104), §2.4 read in full.** The limiter is T = min(k/ε, (2/(3C_μ))√(3/(8|S|²))), eq. (4). It was derived from a realizability condition and tested only on a stagnation point and an airfoil. No free shear flows.
- **Spalart-Shur, SA-RC (TMR page read):**
  - f_r1 = (1+c_r1)·2r*/(1+r*)·[1 − c_r3·atan(c_r2·r̃)] − c_r1, with r* = S/ω and D² = ½(S² + ω²).
  - Constants: c_r1 = 1.0, c_r2 = 12, c_r3 = 1.0 (Shur et al. 2000).
- **SST-RC (Smirnov & Menter 2009):** same f_rotation, with c_r2 = 2.0, clipped to the range [0, 1.25], and D² = max(S², 0.09ω²).
- **Hellsten 1998 (SST-RC-Hellsten):**
  - The ω destruction term is multiplied by F₄ = 1/(1 + C_RC·Ri), with Ri = (W/S)(W/S − 1) and C_RC = 1.4.
  - The TMR page says Mani et al. 2004 found a different C_RC works better; the value was not given.
- **Kato-Launder 1993:** production μ_t·S·Ω in place of μ_t·Ω² (TMR page).
- **Effect on jets, wakes and mixing layers:** I found no published spreading-rate result for SA-RC, SST-RC, Hellsten or Kato-Launder on the round jet, plane jet, plane wake or mixing layer. One NASA 2024 plume paper says only that SA-RC gave "inferior results" for rocket plumes (snippet).
- **Note from the formulas, not from a source:** in a thin parallel shear layer S ≈ Ω, so r* ≈ 1, Ri ≈ 0 and S·Ω ≈ Ω². All four corrections act only through small departures from simple shear. Hellsten's Ri is a function of the same ratio as I6's e.

### 3. Corrections built on dU/dx for the jet anomaly (Pope 1978, p. 279, eqs. 6-8)
- Launder et al.: C_ε2 = 1.92 − 0.0667·{(y½/2U_c)(|dU_c/dx| − dU_c/dx)}^0.2.
- McGuirk & Rodi: C_ε1 = 1.14 − 5.31·(y½/U_c)·dU_c/dx.
- Morse: C_ε1 = 1.4 − 3.4·(k/ε·∂U/∂x)³ at the centreline.
- Pope's verdict on these: they "produce the same desired effect for self-similar jets". They imply "action at a distance", and "the overall generality of the model has to be forfeited in order to provide accuracy for only two flows".
- Launder et al. also changed C_μ, "but this has no great effect for jets".
- These are the published dU/dx-over-shear sensitivities. They use centreline quantities, not a local invariant.
- **Rubel 1985** (AIAA J. 23(7), 1129-1130), not obtained. Per a snippet of Wilcox 2008, the Pope term trades the round-jet/plane-jet anomaly for a "round jet/radial jet anomaly".
- **Wilcox 2006/2008**, TMR page read: f_β = (1 + 85χ_ω)/(1 + 100χ_ω), β₀ = 0.0708, and χ_ω "is zero for 2-D". Its free-shear spreading table is from memory and unverified.

### 4. Known failures
- The Pope and Wilcox terms vanish in planar flows, so they cannot move the wake relative to the plane jet. They worsen the radial jet (Rubel, secondhand).
- A Flow Turb. Combust. 2020 paper calls the empirical basis of the term "fairly weak" (snippet; that report is already logged).
- The centreline corrections are non-local and tied to particular flows (Pope).
- Laboratory evidence gives O(1) rather than O(10) for α in at least one flow (Lucarelli 2018).
- Launder et al. 1973, read pp. 361-372: no single model was satisfactory for the weak wakes. Their kε2 model with C_μ = g(P/ε) did better, but only after the initial g was raised to 1.2 for case 14 (footnote 4, p. 370).

### 5. What looks untried (moderate confidence, from searches only)
- I found no published use of a local strain/vorticity-ratio factor on ν_t, Bradshaw's or any other, fitted with one function to the round jet, the plane jet and the wake together.
- I found no test of the RC corrections (SA-RC, SST-RC, Hellsten, Kato-Launder) on the canonical free shear flows.

Not opened: Craft, Launder & Suga 1996 (C_μ as a function of S̃ and Ω̃); Pope 1975 JFM (an open copy is at tcg.mae.cornell.edu/pubs/Pope_JFM_75.pdf); Spalart & Shur 1997 (citation details unverified).

### Sources
- [Pope 1978, author copy](https://tcg.mae.cornell.edu/pubs/Pope_AIAAJ_78.pdf): full text.
- [Durbin, CTR ARB 1994, NTRS 19950016026](https://ntrs.nasa.gov/citations/19950016026): full text.
- [Launder et al. 1973, NTRS 19730019433](https://ntrs.nasa.gov/citations/19730019433): pp. 361-372.
- [TMR SA page](https://tmbwg.github.io/turbmodels/spalart.html), [SST page](https://tmbwg.github.io/turbmodels/sst.html), [Wilcox page](https://tmbwg.github.io/turbmodels/wilcox.html): read.
- [Lucarelli et al. 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC6141471/): full text.
- [Coleman et al. 2009](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/numerical-study-of-laterally-strained-wallbounded-turbulence/A4B2BF07E851FB36E27AE2AC4200B4E7): abstract only.
- [AG-169 (STO)](https://www.sto.nato.int/publications/AGARD/AGARD-AG-169/AGARD-AG-169.pdf): snippets only, 404 on fetch.

### Papers to register

| Key | citation | DOI or URL | used for | PDF |
|---|---|---|---|---|
| Bradshaw1973 | Bradshaw, P. (1973). Effects of streamline curvature on turbulent flow. AGARDograph 169 (DTIC AD0768316) | https://www.sto.nato.int/publications/AGARD/AGARD-AG-169/AGARD-AG-169.pdf | prior_art (I6); snippets only | wanted (STO 404, DTIC 403) |
| Durbin1995CTR | Durbin, P. A. (1995). Turbulence modeling for separated flow. CTR Annual Research Briefs 1994, 97-104 | https://ntrs.nasa.gov/citations/19950016026 | prior_art (I6); read in full, eq. 4 | NTRS, open |
| Shur2000 | Shur, M. L., Strelets, M. K., Travin, A. K. & Spalart, P. R. (2000). Turbulence modeling in rotating and curved channels: assessing the Spalart-Shur correction. AIAA J. 38(5), 784-792 | 10.2514/2.1058 | prior_art (I6); constants via TMR | wanted |
| Smirnov2009 | Smirnov, P. E. & Menter, F. R. (2009). Sensitization of the SST turbulence model to rotation and curvature by applying the Spalart-Shur correction term. J. Turbomach. 131, 041010 | doi? | prior_art (I6); via TMR | wanted |
| Hellsten1998 | Hellsten, A. (1998). Some improvements in Menter's k-omega SST turbulence model. AIAA Paper 98-2554 | doi? | prior_art (I6); via TMR | wanted |
| Mani2004 | Mani, M., Ladd, J. A. & Bower, W. W. (2004). Rotation and curvature correction assessment for one- and two-equation turbulence models. J. Aircraft 41(2), 268-273 | doi? | prior_art (I6); via TMR | wanted |
| Kato1993 | Kato, M. & Launder, B. E. (1993). The modelling of turbulent flow around stationary and vibrating square cylinders. 9th Symp. Turbulent Shear Flows, Kyoto, paper 10-4 | doi? | prior_art (I6); via TMR | wanted |
| Lucarelli2018 | Lucarelli, A., Lugni, C., Falchi, M., Felli, M. & Brocchini, M. (2018). Extra strain rates in an unsteady spilling breaking wave. Sci. Rep. 8, 13926 | 10.1038/s41598-018-32307-3 | prior_art (I6); read in full | web (open) |
| Coleman2009 | Coleman, G. N., Fedorov, D., Spalart, P. R. & Kim, J. (2009). A numerical study of laterally strained wall-bounded turbulence. J. Fluid Mech. 639, 443-478 | 10.1017/S0022112009991042 | prior_art (I6); abstract only | wanted |
| Smits1979 | Smits, A. J., Eaton, J. A. & Bradshaw, P. (1979). The response of a turbulent boundary layer to lateral divergence. J. Fluid Mech. 94, 243-268 | doi? | prior_art (I6); not opened | wanted |
| McGuirk1977 | McGuirk, J. & Rodi, W. (1977). The calculation of three-dimensional free jets. Symp. Turbulent Shear Flows, Penn State | doi? | prior_art (I6); via Pope 1978 eq. 7 | wanted |
| Morse1977 | Morse, A. P. (1977). Axisymmetric turbulent shear flows with and without swirl. PhD thesis, Univ. London | doi? | prior_art (I6); via Pope 1978 eq. 8 | wanted |
| Craft1996 | Craft, T. J., Launder, B. E. & Suga, K. (1996). Development and application of a cubic eddy-viscosity model of turbulence. Int. J. Heat Fluid Flow 17 (details unverified) | doi? | prior_art (I6); not opened | wanted |

Fills for existing rows:
- **Pope1978:** "An explanation of the turbulent round-jet/plane-jet anomaly", AIAA J. 16(3), 279-281; open author copy at https://tcg.mae.cornell.edu/pubs/Pope_AIAAJ_78.pdf, read in full.
- **Rubel1985:** "On the vortex stretching modification of the k-ε turbulence model: radial jets", AIAA J. 23(7), 1129-1130; not obtained.
- **Wilcox2008:** "Formulation of the k-ω turbulence model revisited", AIAA J. 46(11), 2823-2838, doi 10.2514/1.36541.
- **Launder1973:** pp. 361-372 now read.
