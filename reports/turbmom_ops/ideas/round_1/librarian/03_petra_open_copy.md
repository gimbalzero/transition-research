**Answer: no open copy of the JFM 790 paper was found. A later open preprint by the same authors reuses part of its simulation (flow-rate time history only).**

**The JFM paper (Russo & Luchini 2016, doi:10.1017/jfm.2016.4)**
- [Cambridge page](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/linear-response-of-turbulent-flow-to-a-volume-force-comparison-between-eddyviscosity-model-and-dns/68E0E46EBB3B6AD0A04CCF9BD68E17C6): paywalled.
- Unpaywall and OpenAlex: closed. OpenAlex lists a "submittedVersion" at [University of Salerno IRIS](https://www.iris.unisa.it/handle/11386/4663688), but that record has no file.
- No arXiv version turned up in searches.
- ResearchGate and a CORE search both returned 403, so I left them.
- PhD thesis: S. Russo, "Linear response of turbulent flow to an undulated wall", Università di Salerno, 2013, is cited by Luchini, but I found no copy. I did not search the thesis repository directly.
- Related 2011 conference items by the same authors on the volume force have records with no file: [abstract](https://www.iris.unisa.it/handle/11386/4027927) and [proceedings paper](https://www.iris.unisa.it/handle/11386/3037032).
- I therefore cannot list the JFM paper's own tables, figures, axes, units, number of cases, force shapes or error bars.

**Open preprint that reuses the simulation**
S. Russo & P. Luchini, "A fast algorithm for the estimation of statistical error in DNS (or experimental) time averages". This is the preprint dated 29 March 2017, submitted to J. Comput. Phys. (published 2017, vol. 347, 328-340): [IRIS PDF, 27 pages](https://www.iris.unisa.it/bitstream/11386/4705890/6/454%20Luchini%20Pre-print.pdf). I read pages 1-10 and 16-27, not 11-15.

Input settings (pp. 17-18):
- Plane channel with an external volume force; DNS compared with a RANS solution closed by an algebraic model.
- Bulk Reynolds number 1450, friction Reynolds number 100.
- Force amplitude parameter epsilon; the values named are 0.00125 and 0.0025.
- For 0.00125, about 1.2e6 time steps of size 0.02 (time units not stated on those pages).
- I saw no force-shape formula, box size or resolution on the pages read.

What it plots or tabulates from the channel DNS (flow rate Q only):

| Item | Page | Quantity and axes | Units / error information |
|---|---|---|---|
| Fig. 1, stated to be Fig. 6 of the JFM paper | 5 | time-averaged flow rate <Q> against N (length of the simulation) | no units; no error bars; the amplitude and case it belongs to are not stated there |
| Fig. 3 | 19 | ratio S1/S0 (an estimator diagnostic) against batch size M | dimensionless |
| Fig. 4 | 19 | N times the variance of the sample mean against N, four estimators | no units |
| Table 3 | 20 | N times the variance estimate for the DNS flow rate at N = 1e6, four estimators | no units |

- Tables 1-2 and Fig. 2 (pp. 16-17) are for a synthetic test signal, not the channel. Table 4 (p. 20) is computing time.
- So statistical-uncertainty estimates are given for a flow-rate series. I saw no velocity profile or response profile in the pages read.

**Another open paper, by Luchini alone**
"An elementary example of contrasting laminar and turbulent flow physics", [arXiv:1811.11877v1](https://arxiv.org/abs/1811.11877), 2018. I read it in full.
- It does not tabulate or plot this simulation. Its one figure is of other flows.
- As input, it describes the force as a profile F(z) with zero integral, equivalent to a slowly undulating wall.
- It refers to Figures 2 and 11 of the JFM paper as concerning the response to that force.

**Blindness warnings**
- **Do not let the blind side open arXiv:1811.11877.** Its text states the authors' conclusion.
- In the preprint, pages 5, 19 and 20 show result values. Pages 17-18 hold the settings listed above.
- Search summaries and index abstract pages for the JFM paper also state conclusions.
- I saw all of these, and none of it is passed on here.

**Files:** I did not fetch or save the JFM paper. The fetch tool automatically saved copies of the preprint, the arXiv letter and an unrelated arXiv paper (2012.12143, which I did not read) in this session's tool-results folder.

**Other pages consulted:** [Russo's IRIS publication list](https://www.iris.unisa.it/cris/rp/rp10999?open=all), [Luchini's university publication list](https://docenti.unisa.it/001834/en/research/publications?anno=0&tip=262).
