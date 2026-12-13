## Prior art: I23 KES, kinematic eddy superposition with the population set by the exact stress (BEFORE)

**Already known?** Yes, for the step the charter calls new. Nickels & Marusic (2001, JFM 448, p.376–377; I read this) describe how the Perry & Marusic (1995) model sets its weights: "the weighting functions are determined uniquely from the mean velocity flow field and the equations of motion. The procedure involves using the mean momentum and continuity equations to solve for the Reynolds shear stress which yields the weighing functions from a deconvolution calculation. No further parameters are available for adjustment."

- In a parallel flow, the exact stress profile (τ_total − νU′) is a special case of this procedure. The difference is that the charter gets the stress from exact balance; Perry & Marusic got it from a measured U.
- Marusic & Monty (2019, ARFM, read pp.49–66) confirm the same point: given U, the model could in principle reproduce the Reynolds stresses, "and hence provided the basis of a closure model".
- Perry, Marusic & Li (1994, Phys. Fluids 6, 1024) is a closure built on this; I saw the abstract only.

**In what form.** The published form is
- uᵢuⱼ/U₀² = ∫ P_H(b) I_ij(z/b) db, where I_ij is the eddy intensity function.
- The eddy is a Λ shape: two rods with Gaussian cores, height 1, legs at ±0.8 spanwise and 1 streamwise (Nickels & Marusic 2001, fig. 6b), with an image system.
- Smallest eddy about 100 wall units (Perry & Chong 1982); there is a type-A wall family and a type-B wake family.
- With constant stress, P_H ∝ 1/b. That gives uu⁺ = B₁ − A₁ln(z/δ), ww⁺ = B₂ − A₂ln(z/δ), vv⁺ = B₃.
- Woodcock & Marusic (2015; abstract and first page read) show that P_H ∝ 1/b follows from self-similarity.

**Known failures and criticisms**
- Eddy shapes are found by trial and error and are not known in advance. For that reason the model has never been implemented as a RANS model (Marusic & Monty 2019, verified).
- Wall eddies alone do not give the right stresses. Perry & Marusic (1995) needed type-B wake eddies for all components to come out right (abstract, as quoted on the Cambridge listing). Chandran, Monty & Marusic (2020) add type C_A and SS eddies because type-A eddies miss much of the energy (abstract).
- Detached eddies cannot be modelled under the hypothesis (Hu, Yang & Zheng 2020, abstract).
- Synthetic fields from the model overstate spatial coherence (Eich et al. 2020, abstract).
- What the outer boundary does at finite Re is "an open question" (Marusic & Monty 2019, verified).
- The hypothesis assumes constant stress. Heisel, Deshpande & Katul (2026, abstract) explain most of the vv differences across channel, pipe, boundary layer and Couette by the local stress. They rule out a universal constant because of low-wavenumber inactive content.
- Couette DNS (Pirozzoli et al. 2014, search snippet only): ww has a near-log layer, but uu shows a shoulder.
- The inverse problem for the kernels is posed by Duraisamy (2023, arXiv, abstract). I found no published statement on how well-conditioned the population inversion is (unverified).
- Unverified, from memory: inviscid eddies with images give uv ∝ z near the wall, not z³ (relevant to R7).

**What is untried** (medium confidence):
- the model built with two wall families of the same sign for plane Couette, with the population running to the full gap;
- the population taken from the exact linear stress in a channel, with opposite-sign mirror families;
- any attached-eddy prediction of channel-versus-Couette N/k or vv/k.

Attached-eddy scaling has been tested in Taylor–Couette (de Silva et al. 2017; Krug et al. 2017, via Marusic & Monty 2019), but only for structure functions, not for a stress-tensor model. Shen et al. (2026) build a channel from hairpin packets "calibrated to observations" (abstract); I could not see whether the calibration uses the stress.

**Sources** (read in full: Klewicki et al. 2004 only; Nickels & Marusic 2001 pp.1–13 of 20; Marusic & Monty 2019 pp.1–18 of 26; the rest abstracts or snippets)
- Nickels & Marusic 2001, JFM 448: https://people.eng.unimelb.edu.au/imarusic/publications/Journals/Nickels_JFluidMech_2001.pdf
- Marusic & Monty 2019, ARFM 51: https://people.eng.unimelb.edu.au/imarusic/publications/Edited%20Papers%202019/annurev-fluid_Marusic%20and%20Monty%202019.pdf
- Woodcock & Marusic 2015: https://hdl.handle.net/11343/55092
- Chandran et al. 2020: arXiv:2005.09180
- Heisel et al. 2026: arXiv:2510.00363
- Krug et al. 2017: arXiv:1708.08655
- Duraisamy 2023: arXiv:2301.10905
- Shen et al. 2026: arXiv:2504.06761
- Klewicki et al. 2004: https://people.eng.unimelb.edu.au/imarusic/proceedings/15/AFMC00058.pdf
- Couette DNS (Pirozzoli et al. 2014): https://newton.dma.uniroma1.it/couette/paper/paper.pdf
- Paywalled and not read: Perry & Marusic 1995; Marusic & Perry 1995; Perry, Henbest & Chong 1986; Perry, Marusic & Li 1994.

**Papers to register**
| Key | citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| NickelsMarusic2001 | Nickels, T. B. & Marusic, I. (2001). On the different contributions of coherent structures to the spectra of a turbulent round jet and a turbulent boundary layer. J. Fluid Mech. 448, 367–385 | 10.1017/S002211200100619X ; https://people.eng.unimelb.edu.au/imarusic/publications/Journals/Nickels_JFluidMech_2001.pdf | prior_art (I23); pp.1–13 read | open (upload) |
| MarusicMonty2019 (update) | as registered | add https://people.eng.unimelb.edu.au/imarusic/publications/Edited%20Papers%202019/annurev-fluid_Marusic%20and%20Monty%202019.pdf | prior_art (I23); pp.49–66 read | open (upload) |
| Woodcock2015 (update) | Woodcock, J. D. & Marusic, I. (2015). The statistical behaviour of attached eddies. Phys. Fluids 27, 015104 | 10.1063/1.4905301 ; https://hdl.handle.net/11343/55092 | prior_art (I23); abstract | open (upload) |
| PerryMarusicLi1994 | Perry, A. E., Marusic, I. & Li, J. D. (1994). Wall turbulence closure based on classical similarity laws and the attached eddy hypothesis. Phys. Fluids 6, 1024–1035 | 10.1063/1.868336 | prior_art (I23); abstract | wanted |
| MarusicPerry1995 | Marusic, I. & Perry, A. E. (1995). A wall-wake model for the turbulence structure of boundary layers. Part 2. J. Fluid Mech. 298, 389–407 | doi? | prior_art (I23); not read | wanted |
| PerryHenbestChong1986 | Perry, A. E., Henbest, S. M. & Chong, M. S. (1986). A theoretical and experimental study of wall turbulence. J. Fluid Mech. 165, 163–199 | 10.1017/S002211208600304X | prior_art (I23); not read | wanted |
| Chandran2020 | Chandran, D., Monty, J. P. & Marusic, I. (2020). A spectral-scaling based extension to the attached eddy model of wall turbulence. Phys. Rev. Fluids 5, 104606 | arXiv:2005.09180 | prior_art (I23); abstract | open (upload) |
| Eich2020 | Eich, F., de Silva, C. M., Marusic, I. & Kähler, C. J. (2020). Towards an improved spatial representation of a boundary layer from the attached eddy model. Phys. Rev. Fluids 5, 034601 | 10.1103/PhysRevFluids.5.034601 | prior_art (I23); abstract | ? |
| HuYangZheng2020 | Hu, R., Yang, X. I. A. & Zheng, X. (2020). Wall-attached and wall-detached eddies in wall-bounded turbulent flows. J. Fluid Mech. 885, A30 | 10.1017/jfm.2019.980 (unverified) | prior_art (I23); abstract | ? |
| Krug2017 | Krug, D., Yang, X. I. A., de Silva, C. M., Ostilla-Mónico, R., Verzicco, R., Marusic, I. & Lohse, D. (2017). Statistics of turbulence in the energy-containing range of Taylor–Couette compared to canonical wall-bounded flows. J. Fluid Mech. 830, 797–819 | arXiv:1708.08655 | prior_art (I23); abstract | open (upload) |
| Duraisamy2023 | Duraisamy, K. (2023). The minimal attached eddy in wall turbulence: statistical foundations, inverse identification and influence kernels. arXiv | arXiv:2301.10905 | prior_art (I23); abstract | open (upload) |
| Shen2026PRF | Shen, W., Ge, Y., Han, Z., Zhao, Y. & Yang, Y. (2026). Constructing wall turbulence using hierarchical hairpin vortices. Phys. Rev. Fluids 11, 044604 | 10.1103/q3gt-v8jm ; arXiv:2504.06761 | prior_art (I23); abstract | open (upload) |
| Klewicki2004AFMC | Klewicki, J., McMurtry, P., Fife, P. & Wei, T. (2004). A physical model of the turbulent boundary layer consonant with the structure of the mean momentum balance. 15th AFMC, Sydney | https://people.eng.unimelb.edu.au/imarusic/proceedings/15/AFMC00058.pdf | prior_art (I23); read in full | open (upload) |

**Rating.** The rating is for the step the charter names as new, the population taken from the exact stress, which is published as Perry & Marusic's deconvolution. Other parts, rated separately:
- the two-wall, same-sign Couette population: N2;
- the channel-versus-Couette N/k prediction: N2 (the nearest work is Heisel et al. 2026 for vv, which is semi-empirical, not a superposition model).

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Perry & Marusic 1995 (JFM 298), weighting functions from deconvolving the Reynolds shear stress given by the mean momentum and continuity equations (as described by Nickels & Marusic 2001)
difference: the stress comes from the exact parallel-flow balance rather than a measured U, and is applied to a two-wall channel and to same-sign Couette families, which were not found
would_change: Perry & Marusic 1995 full text showing the stress came from fitted mean-flow formulas, not deconvolved stress, would raise to N2; any published two-wall attached-eddy model of Couette with stress-derived weights would lower to N0
```