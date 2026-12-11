# Literature leads: neg_reattachment_recovery (2026-12-11, at d86fbba)

**Status: shallow search, leads only.** Produced by a fast, cheaper agent in about a minute; no paper was read in full and most numbers are from memory or search snippets. Nothing here may be cited as what a paper says until the paper has been read. The papers it names are not yet in the register for that reason.

**Prior-art report: mixing-length excess and slow recovery after reattachment (D42, D43)**

Reading status: no full text of any paper was read. Items marked "abstract" are from abstract pages fetched today; items marked "search" are from search-result summaries; items marked "unverified" are from memory.

**Already known?** The qualitative finding is published and old. Bradshaw & Wong (1972, JFM 52, 113-135) showed that the shear layer splits at reattachment. They report a sharp drop in eddy length scale downstream, attributed to large eddies being torn apart, and a slow, non-monotonic relaxation to a boundary layer (abstract, search; no open copy found). Eaton & Johnston (1981, AIAA J.) review it (unverified; not re-read).

**Published form and size**
- **Length-scale drop.** Bradshaw & Wong's drop is in the shear-layer length scale (L, or the Bradshaw-model L/δ). I found no published κy-normalised mixing-length ratio. The 1.2-1.4 κy excess and the "still 1.2-1.3 at x/H 20-32" figure therefore appear to be this project's own reduction of Driver & Seegmiller (1985) data. I found no published source for that number.
- **Direction of the effect.** The published statements are about the outer layer. The near-wall length "exceeds κy" has no counterpart in a published statement I found. D42's finding is the near-floor (y/H 0.15-0.6) gradient mixing length.
- **Castro & Epik (1998, JFM 374, 91-116), abstract via search.** Recovery is "even slower than previously thought." The log law only starts to reappear beyond x/x_r ≈ 2.5, where x_r is the reattachment length. There is a velocity-profile overshoot, attributed to the outer flow acting on the growing inner region. This is the published form of D43's internal-layer picture. No constants were seen.
- **Le, Moin & Kim (1997, JFM 330, 349-374), abstract fetched.** Re_h = 5100, expansion ratio 1.2, Re_θ = 610, mean reattachment at 6.28 h. Recovery-region profiles "fall below the universal log-law." The boundary layer is "not fully recovered" at 20 h. This is the published size of the dip, qualitative only in the abstract; the dip magnitude is not given there.
- **Jovic & Driver (1994 NASA TM-108807; 1995 NASA TM-108807 is the same series, dating varies).** Re_h = 5000 LDV experiment, abstract fetched. The abstract does not discuss recovery. A search summary says Cf,min = -0.19 Re_h^(-1/2), the "laminar-like" law, and that RANS recovery is too slow (second-hand, via a CTR Summer Program paper by Laurence; unverified).
- **Not found today:** Chandrsuda & Bradshaw (1981, JFM 110, "turbulence structure of a reattaching mixing layer"; a Cambridge page appeared in search, not opened). Kim/Kline/Johnston (1980, J. Fluids Eng.), Song & Eaton (2004, Exp. Fluids), and Driver & Seegmiller (1985) were not read. No source for Song & Eaton's recovery numbers was found.

**Models, which reproduce it and which fail.** Evidence found is only the Laurence search summary: two-equation and other RANS models recover too fast. I found no source giving constants or a model-by-model table. Unverified from memory: Bradshaw & Wong's own relaxation was handled with a length-scale (L) transport/dissipation equation, which is the usual remedy.

**Published explanations**
- Splitting of the shear layer at reattachment, with large eddies torn apart (Bradshaw & Wong; abstract).
- Outer-flow turbulence, still shear-layer-like, acting on a new inner layer (Castro & Epik; abstract).
- Free-shear-layer effects persisting (Le & Moin 1995 TF-58, search summary only).

**Known criticisms.** No direct criticism of the length-scale claim was found. The bias here is that all of this rests on the abstract-level qualitative statements, and no published quantitative κy-normalised ratio exists to test D42 against.

**Untried / uncertain.** I did not find a published tabulation of l/(κy) after reattachment. I am moderately sure (about 70%) that none exists in the open literature, because only abstracts were checked. The 2.5 x_r log-law return (Castro & Epik) conflicts in scale with "still 1.2-1.3 at x/H 32" only if x_r is about 6 H, where 2.5 x_r is about 15 H. That comparison is the project's to make; I did not test it.

**Sources**
- Bradshaw & Wong 1972: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/reattachment-and-relaxation-of-a-turbulent-shear-layer/AB11B442C7EA05A5F78191356B1FB4C8
- Castro & Epik 1998 abstract: https://data.zhenzhi.com/details/1/870714653
- Le, Moin & Kim 1997: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/direct-numerical-simulation-of-turbulent-flow-over-a-backwardfacing-step/645D21758E8F74568008899C17B12ADD
- Le & Moin 1995 TF-58: https://web.stanford.edu/group/tfsa/TF_reports/TF-058_Le
- Jovic & Driver 1994: https://ntrs.nasa.gov/citations/19940028784 (PDF: https://ntrs.nasa.gov/archive/nasa/casi.ntrs.nasa.gov/19940028784.pdf, open, not read)
- Laurence, CTR Summer Program 1996: https://web.stanford.edu/group/ctr/ctrsp96/laurence

**Papers to register** (papers.md 5-column format: key | citation | DOI/URL | used for | PDF)

| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Jovic1994 | Jovic, S. & Driver, D. M. (1994). Backward-facing step measurements at low Reynolds number, Re_h = 5000. NASA TM-108807 (abstract only) | https://ntrs.nasa.gov/citations/19940028784 | D42/D43 literature (backward-step recovery; Cf,min law via Laurence 1996, unverified) | wanted (open NTRS PDF, to upload to Drive) |
| Laurence1996 | Laurence, D. (1996). CTR Summer Program 1996 paper on backward-facing-step recovery (search summary only) | https://web.stanford.edu/group/ctr/ctrsp96/laurence | D43 (RANS recovery too slow, second-hand) | wanted |
| Chandrsuda1981 | Chandrsuda, C. & Bradshaw, P. (1981). Turbulence structure of a reattaching mixing layer. J. Fluid Mech. 110, 171-194 (not opened) | https://resolve.cambridge.org/core/journals/journal-of-fluid-mechanics/article/turbulence-structure-of-a-reattaching-mixing-layer/AA1D882C0B190558891D8658B27F8210 | D42/D43 literature | wanted |
| Kim1980 | Kim, J., Kline, S. J. & Johnston, J. P. (1980). Investigation of a reattaching turbulent shear layer: flow over a backward-facing step. J. Fluids Eng. 102, 302-308 (unverified, not searched) | doi? | D42/D43 literature | wanted |
| Song2004 | Song, S. & Eaton, J. K. (2004). Reynolds number effects on a turbulent boundary layer with separation, reattachment and recovery. Exp. Fluids 36, 246-258 (unverified, not found) | doi? | D43 literature | wanted |

Also update the Castro1998 and Le1997 rows: add "abstract fetched/searched 2026-12-11: log law reappears beyond x/x_r ≈ 2.5 (Castro & Epik); profiles below log law, not recovered at 20 h (Le et al.)".
