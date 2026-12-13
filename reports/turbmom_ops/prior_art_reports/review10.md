# Literature follow-up for review 10, 2026-12-13

Based on independent searches at 1bcd6ac. No new full reads. All shallow searches leave the nearest work unexcluded. No claim of priority.

## D52 AFTER

[Menter (1993), AIAA 93-2906](https://ntrs.nasa.gov/citations/19960044572), equations 18 and 24, gives τ/k = a₁√(P/ε), a₁ = 0.31. With ε = τ³ᐟ²/(κy), constant stress and gradient diffusion, a symmetric Couette core with P < ε at centre predicts a central P/ε maximum for every σ_k > 0. D52 finds a minimum in the Lee & Moser (2018) and Hoyas & Oberlack (2024) budgets. The constant-Cμ link alone does not imply that maximum. N2 like I16 BEFORE, low confidence. An equivalent published extremum argument and budget comparison would lower this to N1.

## D53 AFTER

[Eisfeld & Rumsey (2019)](https://ntrs.nasa.gov/citations/20200002457), §§IV.B.1–2, tested a stress length correction on the step and hump. D53 screens peak stress, viscosity and length at matched d_pk/δ and λ with a ×1.2 tolerance. Evidence concentrates near one effective reattachment sample. Thresholds were retrospective, interpolation error unbudgeted and [NASA](https://tmbwg.github.io/turbmodels/Other_exp_Data/CFDVAL2004/case3expdata.html) cautions against absolute PIV stress readings. No BEFORE found. N2 low, an equivalent matched exclusion would lower to N1.

## I26 BEFORE

Goel & Amano (1987), AIAA 87-0289, covers third-order transport. The Hanjalić–Launder (1972) symmetric gradient form appears to omit the retained shear term. Equation details unverified. Gaussian truncation risks realizability. N2 low. Equivalent relaxation and shear terms in Goel & Amano would lower to N1.

## Existing ratings retained

- Benchmark-v3. Wilcox (2008), DOI 10.2514/1.36541, abstract only. [TMR](https://tmbwg.github.io/turbmodels/wilcox.html#w06) agrees with the seven constants, limiter and positive cross diffusion in sigma.py. Boundary conditions, reductions and metrics preclude equating published rates with project scores. R106 verdict log lines 333–340 show only four otherwise in-band cells lost to flags (jets and ratios). Plane wake and both coflow layers miss bands. Zero-ratio layer fails refinement.
- R61-wall. Johnson & King TM-86826 equations 1–4 use evolving station-maximum stress. Galbraith et al. (1977) abstract leaves exponent and cap unresolved. No change to N1.
- CS-torque-target. Modesti (2020) Eq. 4 gives the vorticity source. Sections 2–4 compare stresses, coefficients and viscosity. No a priori model–DNS torque score located. Mompean (1996) abstract leaves metric open. Target N1, scoring N2.
- Wildcard a32. Wu, Xiao & Paterson (2018) Fig. 5 maps periodic-hill misalignment. No low rotation/strain conditioning found. F3. Inagaki & Horimoto v4 Eqs. 61–63 use Jaumann tensor relaxation. Hamlington & Dahm (2008) abstract confirms strain history. Angle-only dynamics with strain-only time unconfirmed. Both N2.
- Nonlocal C-SL. Mollicone et al. (2018) §§3–5 address scale-dependent production and flux. No cross-geometry peak stress curve against shear-layer residence found. Nonlocal rapid Φ22. Jeyapaul & Rumsey (2013) §IIIA, Fig. 7 and §V separate local a priori checks from full elliptic RANS. Bentaleb et al. (2012) and Manceau et al. (2001) abstracts do not settle the separated-flow kernel question. Both N2.
