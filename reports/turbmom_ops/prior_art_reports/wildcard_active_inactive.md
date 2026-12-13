**Prior art, BEFORE stage: active/inactive split as a closure foundation (wildcard STATE.md HANDOVER, Step 2, commit 985f2c5)**

**Already known?** The split, and the idea that the outer flow's pressure imposes k_i, are published: Townsend 1961 and Bradshaw 1967 (the "inactive" motion is irrotational and set by the outer-layer turbulence). Bradshaw found its main effect to be extra dissipation in the sublayer. Building k_a into a RANS model is also published. Yang, Hu, Deshpande, Kunz & Huang 2026 (PRF) show that the modelled k of two-equation models in the log layer scales like k_a, not the total k. They derive separate budgets for k_a and k_i under the attached-eddy hypothesis and give a transport equation for k_i, for the log region only (abstract only). Nonlocal pressure terms inside a closure are also published: the LRR wall-echo term, Durbin's elliptic relaxation (from memory, unverified) and Manceau, Wang & Laurence 2001. Green's-function splits of the pressure into volume and wall-echo parts in a channel exist as diagnostics (Kim 1989, unverified; Gerolymos et al. 2013, not read).

**Not found:**
- k_i computed from a domain-integral Poisson Green's function with a wall image, used to close k;
- a constant -uv/k_a used across Couette, channel and mixing layer to give an ordering of -uv/k;
- any active/inactive decomposition of Couette flow or of a mixing layer.

**Evidence on universality of -uv/k_a:**
- Deshpande, Monty & Marusic 2021 (read nearly in full). The boundary layer at Re_τ 2000 and 14,000 is split by spectral LSE. The active u² has an integrated value of about 2.7 (wall units) across the inertial region and scales with z. They give no ratio of active k or u² to -uv. They say Panton 2007 assumed that the active part scales with the shear stress and that their method differs. The w² and uw are attributed to active motions.
- Heisel, Deshpande & Katul 2026 (JFM 1033 A30, read nearly in full). Across channel, pipe, boundary layer and Couette (Hoyas & Oberlack), w²/τ_local tends to B3 ≈ 1.55 ± 0.1. Couette matches the enclosed flows once compensated for local stress. Small differences at low wavenumber rule out a universal constant, which they attribute to weak inactive wall-normal motion. Townsend's assumption that the wall-normal motion is purely active is therefore only approximate.

**Known failure against the item's premise.** The Couette rolls are reported to carry stress: "a substantial fraction of the turbulent shear stress" in the core (Pirozzoli et al. 2014, abstract), and up to half of -uv at the centre (Lee & Moser 2018, read). In Townsend's sense that makes them partly active. The item assigns Couette's large k_i to the rolls. This is a named conflict with the item's physical picture, not with any published closure, and I make no judgement of correctness.

**Box length.** Lee & Moser 2018 (Lx 20π against 100π, Lz 5π, Re_τ ≤ 500) found the box effect on the Reynolds stresses negligible, except for a modest u² difference away from the wall and up to 14% in the centreline dU/dy at Re_τ 500. The natural roll length was not resolved. Hoyas & Oberlack 2024 (read) cite Alcántara-Ávila et al. 2019 (not read): at Re_τ 180 the spanwise box changes the near-centre intensities strongly. Their own intensities carry up to 7% statistical error, and their rolls are 6π-16π h long at Re_τ 2000. Gandía-Barberá et al. 2018 (Couette-Poiseuille, snippets only) say boxes under 100h miss the longest structures at Re_τ ≈ 130.

**Untried, as far as found (medium confidence):**
- a Green's-function k_i in a predictive closure;
- the split applied to free shear;
- N/(-R12) derived from active kinematics.

Hunt & Morrison 2000, Panton 2007, Bradshaw 1967 and Townsend 1961 were seen as abstracts only. Katul's inactive-motion papers (atmospheric surface layer) were not checked.

**Sources**
- Townsend 1961, JFM 11, 97-120, doi:10.1017/S0022112061000883 (abstract)
- Bradshaw 1967, JFM 30, 241, https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/inactive-motion-and-pressure-fluctuations-in-turbulent-boundary-layers/984617AFD0E8C1AAD7D7F00E390CB804 (abstract)
- Deshpande, Monty & Marusic 2021, JFM 914 A5, https://arxiv.org/abs/2009.02691
- Heisel, Deshpande & Katul 2026, JFM 1033 A30, https://arxiv.org/abs/2510.00363
- Yang et al. 2026, PRF 11, 064606, doi:10.1103/wk3c-xrdn (no open copy found)
- Lee & Moser 2018, JFM 842, https://arxiv.org/abs/1706.09800
- Hoyas & Oberlack 2024, JFM 987 R9, https://www.cambridge.org/core/product/47B287D4A14108F9E1BEF64E56A9599B/core-reader
- Pirozzoli, Bernardini & Orlandi 2014, JFM 758 (abstract)
- Manceau, Wang & Laurence 2001, JFM 438, 307, https://hal.archives-ouvertes.fr/hal-02990731/file/Manceau2001.pdf (abstract)
- Hunt & Morrison 2000, Eur. J. Mech. B 19, 673, doi:10.1016/S0997-7546(00)00129-1 (abstract)
- Panton 2007, Phil. Trans. R. Soc. A 365, 733 (abstract)
- Gandía-Barberá et al. 2018, Phys. Fluids, doi:10.1063/1.5028324, https://riunet.upv.es/handle/10251/177030 (snippets)
- Deshpande, Vinuesa & Marusic 2024, TSFP13, https://arxiv.org/abs/2404.18506 (abstract)

**Papers to register**
```
| Townsend1961 | Townsend, A. A. (1961). Equilibrium layers and wall turbulence. J. Fluid Mech. 11, 97-120 | 10.1017/S0022112061000883 | prior_art (wildcard active/inactive); abstract only | wanted |
| Bradshaw1967a | Bradshaw, P. (1967). 'Inactive' motion and pressure fluctuations in turbulent boundary layers. J. Fluid Mech. 30, 241-258 | https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/inactive-motion-and-pressure-fluctuations-in-turbulent-boundary-layers/984617AFD0E8C1AAD7D7F00E390CB804 | prior_art (wildcard active/inactive); abstract only | wanted |
| Deshpande2021 | Deshpande, R., Monty, J. P. & Marusic, I. (2021). Active and inactive components of the streamwise velocity in wall-bounded turbulence. J. Fluid Mech. 914, A5 | 10.1017/jfm.2020.884 ; arXiv:2009.02691 | prior_art (wildcard active/inactive); read | ? |
| Heisel2026 | Heisel, M., Deshpande, R. & Katul, G. G. (2026). On the wall-normal velocity variance in canonical wall-bounded turbulence. J. Fluid Mech. 1033, A30 | 10.1017/jfm.2026.11450 ; arXiv:2510.00363 | prior_art (wildcard active/inactive); read | ? |
| Yang2026PRF | Yang, X. I. A., Hu, R., Deshpande, R., Kunz, R. & Huang, G. (2026). Physical meaning of k in the logarithmic layer for RANS models. Phys. Rev. Fluids 11, 064606 | 10.1103/wk3c-xrdn | prior_art (wildcard active/inactive); abstract only | wanted |
| LeeMoser2018Couette | Lee, M. & Moser, R. D. (2018). Extreme-scale motions in turbulent plane Couette flows. J. Fluid Mech. 842, 128-145 | arXiv:1706.09800 | prior_art (wildcard active/inactive); read | ? |
| Manceau2001 | Manceau, R., Wang, M. & Laurence, D. (2001). Inhomogeneity and anisotropy effects on the redistribution term in RANS modelling. J. Fluid Mech. 438, 307-338 | https://hal.archives-ouvertes.fr/hal-02990731 | prior_art (wildcard active/inactive); abstract only | ? |
| HuntMorrison2000 | Hunt, J. C. R. & Morrison, J. F. (2000). Eddy structure in turbulent boundary layers. Eur. J. Mech. B 19, 673-694 | 10.1016/S0997-7546(00)00129-1 | prior_art (wildcard active/inactive); abstract only | wanted |
| Panton2007 | Panton, R. L. (2007). Composite asymptotic expansions and scaling wall turbulence. Phil. Trans. R. Soc. A 365, 733-754 | doi? | prior_art (wildcard active/inactive); abstract only | wanted |
| GandiaBarbera2018 | Gandía-Barberá, S., Hoyas, S., Oberlack, M. & Kraheberger, S. (2018). Letter on the link between the Reynolds shear stress and the large structures of turbulent Couette-Poiseuille flow. Phys. Fluids | 10.1063/1.5028324 ; https://riunet.upv.es/handle/10251/177030 | prior_art (wildcard active/inactive); snippets | ? |
| Deshpande2024TSFP | Deshpande, R., Vinuesa, R. & Marusic, I. (2024). Characteristics of active and inactive motions in high-Re TBLs. TSFP13 | arXiv:2404.18506 | prior_art (wildcard active/inactive); abstract only | ? |
```
Lee & Moser 2018 pages 128-145 are from memory (unverified). The exact Gandía-Barberá title and the Bradshaw page range are from snippets.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 4
nearest: Yang, Hu, Deshpande, Kunz & Huang 2026 (PRF 11, 064606), RANS k read as k_a with a log-layer k_i transport equation; Townsend 1961 / Bradshaw 1967 for the split
difference: k_i from a whole-domain pressure Green's function with a wall image, plus a universal -uv/k_a giving one ordering across Couette, channel and mixing layer; not found
would_change: full text of Yang et al. 2026 (or of a Katul or attached-eddy RANS paper) showing a nonlocal k_i applied across flows would lower it to N1; Couette roll -uv (Lee & Moser 2018) is a named conflict with the item's picture, not with a published closure, so no N4
```
Other parts: the split and pressure-imposed inactive motion are N0 (Townsend, Bradshaw). The nonlocal elliptic pressure term in a closure is N1 (Durbin, Manceau).