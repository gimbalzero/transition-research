# Literature leads: neg_plane_round_jet (2026-12-11, at d86fbba)

**Status: shallow search, leads only.** Produced by a fast, cheaper agent in about a minute; no paper was read in full and most numbers are from memory or search snippets. Nothing here may be cited as what a paper says until the paper has been read. The papers it names are not yet in the register for that reason.

PRIOR-ART REPORT: D44 negative (no single spreading constant for plane and round jet; no single free-shear constant for jet/wake/mixing layer/wall jet)

Reading depth: no PDF was read in full. Two PDFs (arXiv 2310.09368, the Unimelb AFMC paper) came back as unreadable compressed streams, and the NTRS fetch was blocked. Everything below is from web-search snippets (secondary reports) or from memory. Pope 1978 itself was not accessed; only its bibliographic record was found.

**Already known?** Yes. The name is the "round-jet/plane-jet anomaly". Pope (1978, AIAA J. 16, 279-281, "An explanation of the turbulent round-jet/plane-jet anomaly") is the standard reference. The anomaly goes back to the early 1970s model comparisons (Launder, Morse, Rodi & Spalding 1972/73, NASA SP-321). I read that only as a title in your register.
- Model classes affected, per search-snippet reports: standard k-epsilon, k-omega, SST, SA. A 2023 arXiv recalibration paper (2310.09368) says a model tuned to the plane jet mispredicts the round jet, and vice versa.
- Size of the mismatch, as secondary snippets report it: with constants tuned to the plane jet, the computed round jet spreads faster than the plane jet by up to about 25%. Most experiments show the round jet slower by about 15%.
- A separate snippet says standard k-epsilon overpredicts the round-jet rate by about 40%.
- I could not check these figures against a primary source. Your own numbers (+28% plane jet, +34% round jet, round/plane ratio 0.924-0.936 vs 0.90) are therefore not comparable to the published ones until the metric (half-width rate vs S) is aligned.

**Published form and constants (secondary report; unverified against Pope 1978).**
- Pope's fix adds a vortex-stretching term to the epsilon equation. The invariant X is nonzero in round jets and vanishes in plane jets.
- The reported constant is C_eps3 = 0.79, with C_eps1 = 1.45 and C_eps2 = 1.90 in one listing. One source says this reproduces the measured round-jet delta_0.5 = 0.86.
- Wilcox (2008) uses a similar vortex-stretching factor in k-omega (f_beta). Rubel (1985) applied the Pope term to a radial jet; not obtained.
- Alternative simple fix: fixed C_eps1 = 1.6 with C_eps2 = 1.92 (Dally, Fletcher & Pollard 1998). A 2004 AFMC paper reports it matched experiments about as well as the Morse and Pope modifications. Pope himself said this goes against generality. That is a secondary report; I did not find the 1998 paper.
- Other fixes: realizable k-epsilon (reported to give both jets); the Engblom/Georgiadis variable-diffusion correction (AIAA 2005-3085, 2006-0490), reported limited to round jets.

**Known failures and criticisms (secondary).**
- A 2020 Springer article (Flow Turb. Combust., s10494-020-00223-0) calls the empirical basis of the vortex-stretching term "fairly weak". It says using its absolute value, as in Wilcox 2008, is not justified.
- Pope's X is zero for the plane jet, plane wake and plane mixing layer, so the term cannot affect the plane/round difference within planar flows. It is a flow-class switch through an invariant. This is my reading of the snippets and is unverified.
- Pope's own remark about C_eps1 = 1.6 (above) is a criticism of constant retuning.
- From memory, unverified: the standard model's planar mixing layer and wake rates also need different constants, which is the wider claim D44 makes. I found no source that states it directly.

**Does any published one-constant rule get both jets?** None found. Every published route either adds a term that is nonzero only for axisymmetric flow (Pope, Wilcox 2008, Rubel), retunes a constant per flow (C_eps1 = 1.6), or uses a modified model (realizable). I did not find a published single-constant rule that places plane jet, round jet, plane wake, mixing layer and wall jet in their bands together. Confidence: moderate, from search only. I did not check Wilcox's book (2006), Pope (2000) section 5.4, or Launder & Rodi on wall-jet spreading in full.

**Untried, as far as I can tell.** I found no published test of a rule tied to measured stress-to-energy ratio or dissipation length rather than an axisymmetric switch. Confidence is low, because the search was shallow.

**Sources (all secondary; none read in full):**
- Pope (1978), https://doi.org/10.2514/3.7521 (record at https://scilit.com/publications/3ddb7200a618578aff306d09ba300e16)
- Recalibration paper, https://arxiv.org/pdf/2310.09368
- AFMC 2004 paper citing Dally et al., https://people.eng.unimelb.edu.au/imarusic/proceedings/15/AFMC00083.pdf
- Springer 2020 critique, https://link.springer.com/article/10.1007/s10494-020-00223-0
- Engblom 2005, https://www.grc.nasa.gov/www/wind/papers/AIAA-2005-3085-Engblom.pdf
- Georgiadis 2006, https://www.grc.nasa.gov/www/wind/papers/AIAA-2006-0490-Georgiadis.pdf
- NTRS 19930018245, https://ntrs.nasa.gov/citations/19930018245 (title unknown, not read)

**Papers to register.** Pope1978, Launder1973 and Rubel1985 are already in papers.md. Their "details?" cells could be filled in as follows. The first three lines use the register's existing columns; the rest are new.

| Pope1978 | Pope (1978), AIAA J. 16, 279-281, round-jet/plane-jet anomaly; vortex-stretching term, C_eps3 = 0.79 (reported by secondary sources) | 10.2514/3.7521 | D44 literature check (record and secondary reports only) | not obtained (paywalled) |
| Launder1973 | no change | https://ntrs.nasa.gov/citations/19730019433 | D44 | NTRS, open |
| Rubel1985 | no change | doi? | D44; not obtained | not obtained |
| Dally1998 | Dally, B. B., Fletcher, D. F. & Pollard, A. (1998). Evaluation of k-epsilon variants on jets (C_eps1 = 1.6). Title and venue unverified, cited from memory | doi? | D44 literature check (via AFMC 2004 secondary report) | not obtained |
| Engblom2005 | Engblom, W. A. et al. (2005). AIAA 2005-3085, variable-diffusion jet correction | https://www.grc.nasa.gov/www/wind/papers/AIAA-2005-3085-Engblom.pdf | D44 literature check (not read) | web (NASA GRC, open) |
| Georgiadis2006 | Georgiadis, N. J. et al. (2006). AIAA 2006-0490 | https://www.grc.nasa.gov/www/wind/papers/AIAA-2006-0490-Georgiadis.pdf | D44 literature check (not read) | web (NASA GRC, open) |
| Recal2023 | Constrained re-calibration of RANS models (2023), arXiv 2310.09368; authors not checked | https://arxiv.org/pdf/2310.09368 | D44 literature check (snippet only) | web (arXiv, open) |
| Flow2020 | Springer, Flow Turb. Combust. 2020, article s10494-020-00223-0; authors and title not captured; critique of the Pope/Wilcox vortex-stretching term | https://link.springer.com/article/10.1007/s10494-020-00223-0 | D44 literature check (snippet only) | web (check access) |

The Dally1998 title and venue need checking before the row is final.
