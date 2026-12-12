PRIOR-ART REPORT, stage AFTER, two items. I had no git tool, so I read the working tree of /home/user/transition-research and assumed it matches main a3efc70; I did not confirm that. The project files I read were `.claude/agents/turbmom-prior-art.md`, `reports/turbmom_ops/novelty.md`, `goal.md`, `coverage.md`, `scoreboard.md`, the README progress block (by grep), and facts 11-28 in `reports/turbmom_ops/ideas/backlog.md`. I searched `papers.md` and `prior_art.md` with grep and did not read them in full. Neither item had been checked before: novelty.md lists both as "not yet rated".

**What I read.** Substantially in full: Rumsey & Coleman 2022 (17 pages; PDF pp. 9-10 unread). In part:
- Spalart 2023: pp. 1-12.
- Bardina et al. 1997: contents and the Conclusions, pp. 79-80.
- Coleman, Rumsey & Spalart 2018: abstract, introduction and pp. 57-64 (RANS section and summary).

Abstract or snippet only: the McConkey 2026 abstract; the Closure Challenge GitHub README (a third-party practice repository, not the official site); the McConkey 2021 abstract; the Bradshaw 1996 and Kline 1981 catalogue records; the Bin 2023 abstract; Wilcox 2008 (search snippet). Statements from memory are marked "unverified". By the rule, both searches are shallow, so both ratings are capped at N2.

---

## Item 1: benchmark-v3 (result)

**Already known?** Mostly. Testing one model, with frozen constants, across wall, free-shear and separated flows is a long tradition:
- **Stanford conferences.** 1968, and 1980-81 (Kline, Cantwell & Lilley). The 1981 volume concluded that zonal models were the most promising, not a universal closure (catalogue abstract).
- **Collaborative testing.** Bradshaw et al., *J. Fluids Eng.* 118 (1996). Finding: "no model was capable of predicting the full range of flows to good engineering accuracy" (record abstract).
- **Bardina, Huang & Coakley 1997.** Four models on ten flows.
- **NASA 2022 Collaborative Testing Challenge** (Rumsey & Coleman 2022, §5). Rule: "the same turbulence model must be applied to each of" five TMR cases: flat plate, high-Re channel, axisymmetric jet, NASA hump and NACA 0012. Its finding: "those who performed best for one or more of the cases produced worse results for others".

A single-number score over held-out test cases is also published: the Closure Challenge (McConkey et al. 2026, arXiv:2603.28884). According to the third-party README:
- Score: mean relative velocity error at 1,000 points, averaged over 8 held-out cases (unseen hill shapes, ducts, and the hump as an unseen geometry).
- Baseline: k-ω SST, about 0.104.
- The cases are only separated flows and ducts: no free shear, no families, no pass bands.

**In what form.** All published exercises report results flow by flow, or as a qualitative ranking. Bardina 1997 ranks SST first, then SA, then Launder-Sharma, then Wilcox k-ω 1988:
- SA is best on the mixing layer and wake and needs improvement on jets.
- Wilcox 1988 is "poor" in free shear because of freestream sensitivity.
- None of the models does well downstream of reattachment.

No published score of SA or k-ω 2006 as a pass fraction over families was found.

**Known criticisms that bear on it.** Wilcox 2008 reports k-ω 2006 free-shear spreading rates close to the measured ones (snippet; values unverified). The project's 0/11 free-shear rows for k-ω 2006 may conflict with that, and backlog fact 11 already flags those failures as solver stop-test flags. Check this before the 24-26% figures are quoted against the literature. Spalart (2023, pp. 11-12) and the 2022 panel describe universality as a goal disputed in practice (GEKO, zonal models).

**Untried, as far as I can tell (medium confidence).** None of these was found together in one benchmark:
- equal weight per family over four families;
- pass bands set by the measured or DNS spread;
- a two-resolution check;
- a sealed commit-reveal held-out set;
- standard models scored by the same rule.

**Sources**
- Bardina, Huang & Coakley 1997, NASA TM-110446 — https://ntrs.nasa.gov/citations/19970017828
- Rumsey & Coleman 2022, NASA/TM-20220015595 — https://ntrs.nasa.gov/citations/20220015595
- Spalart 2023, arXiv:2308.00837
- McConkey et al. 2026, arXiv:2603.28884; README: https://github.com/Basil-117/Closure-Challenge
- McConkey, Yee & Lien 2021, *Sci. Data* 8, 255, doi:10.1038/s41597-021-01034-2
- Bradshaw et al. 1996, *J. Fluids Eng.* 118(2), 243 (volume conflicts between records: 116 vs 118)
- Kline, Cantwell & Lilley (eds) 1981, Stanford — NTRS 19830049412
- Bin, Huang, Kunz & Yang 2023, arXiv:2310.09368

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Rumsey & Coleman 2022 NASA/TM-20220015595 Collaborative Testing Challenge (one model, five cross-family TMR cases); McConkey et al. 2026 Closure Challenge (single score, held-out cases, separated flows and ducts only)
difference: equal-family-weighted pass fraction over four families incl. free shear, band-based passes, sealed commit-reveal held-out set, SA/k-omega scored alike; nearest work not excluded
would_change: an official Closure Challenge or TMR/TMBWG page scoring SA and k-omega as one aggregate across wall, free-shear and separated families (down to N1)
```

---

## Item 2: F25-sep-table (observation)

**Already known?** The parts are known; the combined table was not found.
- **Free-shear layers need a larger length than attached-layer calibration gives.** This is the classical difference between the wall and free-shear mixing-length constants (Launder-Spalding, Rodi; unverified here). Fact 22 itself says so.
- **Hump and hill: too little mixing in the separated layer.** RANS calibrated on attached layers under-predict separated-layer stress and reattach late. See Rumsey 2009, NASA/TM-2009-215952 (abstract only), and Rumsey & Coleman 2022, Fig. 3d: every entry under-predicts the peak −u′v′ on the hump at x/c 1.10.
- **Flat-plate pressure-induced bubbles: the opposite direction.** Coleman et al. 2018 (pp. 61-63) find that SA, SST and RST produce an outer eddy-viscosity peak "much stronger than in the DNS". So the DNS carries less eddy viscosity than attached-calibrated models, which matches the direction of the 0.7 reading. The same models still predict bubbles too long, and freezing the DNS effective eddy viscosity gave poor C_f.

**Not found.** A closure-class-invariant statistic in (a, b, s) that orders the three groups (smooth crest 1.4-2.2, sharp step about 1.05, flat-plate bubbles about 0.7). Also not found: any documented dependence of the length or eddy viscosity on smooth-crest versus flat-plate separation. The geometry-induced versus pressure-induced classification exists, but the sources found do not compare stresses or lengths across it. Abe 2017, Wu & Piomelli, Fröhlich 2005, Breuer 2009 and Jakirlić & Maduta were not read; nearest work is not excluded.

```
NOVELTY
stage: after
rating: N2
confidence: low
depth: shallow
read_in_full: 1
nearest: Coleman, Rumsey & Spalart 2018 JFM 847 (models' outer eddy viscosity above DNS in flat-plate bubbles) with Rumsey 2009 TM / Rumsey & Coleman 2022 (shear stress under-predicted in hump separated layer)
difference: one model-free (a,b,s) statistic placing smooth-crest, sharp-step and flat-plate bubbles on one scale against the attached relation; nearest work not excluded
would_change: an a-priori DNS study comparing length or C_mu across hill/hump and flat-plate bubbles (e.g. in Abe 2017, Wu & Piomelli, or Jakirlić) would move it to N1
```

Neither rating differs from a BEFORE rating, because novelty.md has none for either item.

**Papers to register** (`reports/turbmom_ops/papers.md`)
- `| RumseyColeman2022 | Rumsey, C. L. & Coleman, G. N. (2022). NASA Symposium on Turbulence Modeling: Roadblocks, and the Potential for Machine Learning. NASA/TM-20220015595 | https://ntrs.nasa.gov/citations/20220015595 | prior_art (benchmark-v3, F25); read pp. 1-4, 7-17 | open NTRS (upload) |`
- `| Spalart2023ML | Spalart, P. R. (2023). An old-fashioned framework for machine learning in turbulence modeling. arXiv:2308.00837 | https://arxiv.org/abs/2308.00837 | prior_art (benchmark-v3); pp. 1-12 read | open (upload) |`
- `| McConkey2026 | McConkey, R., Buchanan, T., Smidt, T., Bodner, A., Dwight, R. & Cinnella, P. (2026). The Closure Challenge: a benchmark task for machine learning in RANS turbulence modelling. arXiv:2603.28884 | https://arxiv.org/abs/2603.28884 | prior_art (benchmark-v3); abstract + third-party README | open (upload) |`
- `| McConkey2021 | McConkey, R., Yee, E. & Lien, F.-S. (2021). A curated dataset for data-driven turbulence modelling. Sci. Data 8, 255 | 10.1038/s41597-021-01034-2 | prior_art (benchmark-v3); abstract | open (upload) |`
- `| Bradshaw1996CT | Bradshaw, P., Launder, B. E. & Lumley, J. L. (1996). Collaborative testing of turbulence models. J. Fluids Eng. 118(2), 243 (volume unverified) | https://tmbwg.github.io/turbmodels/bradshaw.html | prior_art (benchmark-v3); record only | wanted |`
- `| Kline1981 | Kline, S. J., Cantwell, B. J. & Lilley, G. M. (eds) (1981). 1980-81 AFOSR-HTTM-Stanford Conference on Complex Turbulent Flows, vols I-III | https://ntrs.nasa.gov/citations/19830049412 | prior_art (benchmark-v3); catalogue abstract | wanted |`
- `| Bin2023 | Bin, Y., Huang, G., Kunz, R. & Yang, X. I. A. (2023). Constrained re-calibration of RANS models. arXiv:2310.09368 | https://arxiv.org/abs/2310.09368 | prior_art (benchmark-v3); abstract | open (upload) |`
- `| RumseyColemanWang2022 | Rumsey, C. L., Coleman, G. N. & Wang, L. (2022). In search of data-driven improvements to RANS models applied to separated flows. AIAA 2022-0937 | 10.2514/6.2022-0937 | prior_art (F25); cited only, not found open | wanted |`
- Update the Coleman2018 row: open copy at https://ntrs.nasa.gov/citations/20190026476; pp. 28-29 and 57-64 read.
- Update the Bardina1997 row: open NTRS copy (scanned); contents and pp. 79-80 read.
