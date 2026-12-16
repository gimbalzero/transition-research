# Prior art (AFTER): D73 outer-length finding and R1/R4, commit 2d8ef4d

Stored verbatim. Note added by the coordinator, not part of the report: the conclusion sent to the checker included
"grows with β", which the D73 audit forbids claiming; the checker rated only the sign claim.

PRIOR ART, D73 outer-length finding and R1/R4 (stage AFTER, commit 2d8ef4d). This is a working-tree read; I had no shell, so I did not check out the commit. No BEFORE rating for D73 is recorded in `novelty.md`. The nearest earlier row is `neg-apg-outer-length`: N1, low confidence, shallow.

**Already known?** Yes, in substance.
- **Bi 2026** (arXiv:2604.26225, pp. 1–12 read):
  - Eq. 5 is D73's own construction: u⁺ = ∫(−1+√(1+4τ⁺ℓ⁺²))/(2ℓ⁺²)dy⁺.
  - Fig. 3 gives the measured wake-region λ = ℓ_m/δ against β. It falls from about 0.09–0.10 at β≈0 to about 0.074–0.08 at β ≥ 2, and K39 (Kitsios, β=39) is 0.066.
  - The fit is λ = λ₀ − (λ₀−λ∞)√G, with λ₀ = 0.1125 (κ=0.45) and λ∞ = 0.074, eqs. 10–11.
  - Data: Lee–Sung, Bobke, Kitsios, Pozuelo, Skåre–Krogstad and others, all equilibrium or near-equilibrium.
  - Whether his δ is δ99 is unverified.
- **Consequence.** A ZPG-calibrated constant λ is too long under APG. By D73's own E2, a longer length means a larger velocity defect, so D73's sign is this statement rearranged.
- **Correction for the register.** This also supplies the "tabulated l/δ against pressure gradient" that `neg_apg_outer_length.md` said it could not find.
- **Johnson & King 1985** (TM read in an earlier check) multiply the equilibrium outer eddy viscosity by σ(x) < 1 on rising APG. They attribute this to non-equilibrium, which is R4 in mechanism. But they apply it as a local cut, which is R1 in form.

**Known failures and criticisms**
- Bi's λ(β) undershoots at low Re: K39 and L9 sit below his curve.
- Coleman, Rumsey & Spalart 2018 (pp. 28–30, 59–63 read):
  - Freezing the DNS stresses in a RANS solver gives near-perfect C_f.
  - Freezing the DNS effective ν_t gives poor C_f, with separation too late.
  - Model ν_t differs widely in the outer layer, yet C_f and C_p stay clustered: "indications given by the eddy viscosity in the outer region are not reflected in the same direction by the wall pressure and skin friction" (p. 62).
  - Baldwin–Lomax separates too early.
  - This was done on Case C with transport models, not on Case B or an algebraic outer length.
- Unverified: Granville 1990 makes the Baldwin–Lomax constants depend on pressure gradient (secondary NASA snippet only). The Clauser and Mellor–Gibson constant outer eddy viscosity (0.016–0.018 U_eδ*) is from memory.

**R1 against R4, tested before?** Only on statistics, never on a mixing length.
- Schlatter, Vinuesa, Bobke & Örlü 2018 (arXiv:1812.03676), comparing at matched β and Re_τ:
  - wing against m13 or m18: the outer layer differs while the inner layer agrees;
  - constant-β b2 against m16 at β=2: they agree, with about 6.5 δ99 enough to forget the inlet.
- Gungor, Gungor & Maciel 2025 (arXiv:2505.10011, abstract only): local disequilibrium (dβ/dx) and accumulated history change outer profiles at the same β_ZS.
- Mahajan et al. 2026 (IJHFF 117, abstract only): accumulated β̄ fails as a history measure under strong disequilibrium.
- Shu & Xu 2025 (abstract only) add a dβ/dx history term to the total stress.
- Not found: an algebraic outer length tested on equilibrium against non-equilibrium layers at matched β, or any frozen-stress test on Coleman Case B.

**What is untried (medium confidence):** the R1/R4 separation for a δ99-scaled mixing length.

**Possible held-out datasets with stress profiles** (open availability unverified except the first two):
- Coleman 2018 Cases A, C and E on NASA TMR (page verified);
- KTH/FAU Bobke m13/m16/m18/b1/b2 (already in the repo);
- Kitsios 2016/2017 β=1 and β=39, the self-similar equilibrium counterpart to Case B's β range;
- Pozuelo 2022 (β≈1.4);
- Lee & Sung 2008/2011;
- Skåre & Krogstad 1994 (β≈20, experiment);
- Spalart & Watmuff 1993;
- Gungor 2016 (large defect).

Mean-only data (no stress): Sanmiguel Vila 2020, per Bi. Non-equilibrium experiments: Volino 2020, Parthasarathy & Saxton-Fox 2023 (unverified).

**Scope note (records, not a verdict):** the judge audit forbids claiming a β-trend, but the conclusion sent to me states "grows with β". Bi's λ saturates above β≈5. I have rated only the sign claim.

**Sources**
- Bi 2026: https://arxiv.org/pdf/2604.26225
- Coleman, Rumsey & Spalart 2018, JFM 847: https://ntrs.nasa.gov/citations/20190026476
- Kitsios et al. 2017, JFM 829: https://arxiv.org/abs/1708.03039 (pp. 1–14 read; no mixing length in them)
- Schlatter et al. 2018: https://arxiv.org/abs/1812.03676
- Gungor, Gungor & Maciel 2025: https://arxiv.org/abs/2505.10011
- Mahajan et al.: https://arxiv.org/abs/2505.11787
- Shu & Xu: https://arxiv.org/abs/2508.07663
- Skåre & Krogstad 1994, JFM 272:319 (abstract only)
- Devenport & Lowe 2022, Prog. Aerosp. Sci., doi 10.1016/j.paerosci.2022.100807 (abstract only)
- Glowacki & Chi: DTIC AD0783942 returned 403, not read.

**Papers to register**
| Bi2026 (update) | Bi, W.-T. (2026). Revisiting the mixing length scaling in pressure-gradient turbulent boundary layers via a symmetry approach. arXiv:2604.26225 (title differs from register; PRF version 10.1103/89yz-2l6f unverified as same) | arXiv:2604.26225 | D73 AFTER (eq. 5, λ(β) fig. 3); pp. 1–12 read | open |
| Coleman2018 (update) | §1, §4.2, §5 read: frozen stress / frozen ν_eff tests, Case C ν_t comparison | NTRS 20190026476 | D73 AFTER | open |
| Kitsios2017a (update) | pp. 1–14 read | arXiv:1708.03039 | D73 AFTER (β=39 dataset) | open |
| GungorGungorMaciel2025 | Gungor, T. R., Gungor, A. G. & Maciel, Y. (2025). The three effects of the pressure force on turbulent boundary layers. arXiv | arXiv:2505.10011 | D73 AFTER (R4), abstract | open |
| Mahajan2026 | Mahajan, A., Deshpande, R., Gungor, T. R., Maciel, Y. & Vinuesa, R. (2026). Upstream history quantification … APG TBLs. IJHFF 117 | arXiv:2505.11787 | D73 AFTER (R4), abstract | open |
| DevenportLowe2022 | Devenport, W. J. & Lowe, K. T. (2022). Equilibrium and non-equilibrium turbulent boundary layers. Prog. Aerosp. Sci. | 10.1016/j.paerosci.2022.100807 | D73 AFTER, abstract | wanted |

```
NOVELTY
stage: after
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Bi 2026 (arXiv:2604.26225): same frozen-stress integral (eq. 5) and measured wake l_m/delta falling with beta (0.09-0.10 to ~0.074), so a ZPG-calibrated outer length is too long under APG
difference: applied to the Principle's harmonic delta99 cap on non-equilibrium Coleman Case B (beta 6.6-40) with an exact region split and ZPG-referenced sign test; R1/R4 left open (history effect on outer layer published only for statistics)
would_change: a published mixing-length test on matched-beta equilibrium vs non-equilibrium layers separating R1/R4 (toward N0 for the full item); evidence that Bi's delta is not delta99 or that lambda does not fall at beta>5 in non-equilibrium flow (toward N2)
```

The central claim is N1. The R1/R4 open-question part is N2: history effects on the outer layer are published, but a mixing-length test of them was not found.
