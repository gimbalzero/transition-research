# Literature leads: neg_wake_eddy_viscosity (2026-12-11, at d86fbba)

**Status: shallow search, leads only.** Produced by a fast, cheaper agent in about a minute; no paper was read in full and most numbers are from memory or search snippets. Nothing here may be cited as what a paper says until the paper has been read. The papers it names are not yet in the register for that reason.

**Prior-art report: "plane far wake needs more eddy viscosity per (width x deficit) than the jets" (D30, D44; backlog row 2)**

Limits first. I had no shell. Two scanned or compressed PDFs (Launder et al. 1973 NTRS, Cafiero 2018 PDF) were unreadable to my fetch tool. The Pope PDF link I tried is probably an unlawful copy, so I did not use it. I did not read any primary paper in full. Everything below is from search abstracts, snippets, citing papers or memory. I have NOT obtained published R_T values for wake, jets and mixing layer, nor Rodi's C_mu(P/eps) constants. Do not treat any number from me as a sourced constant.

**Already known?** Yes, as a family of findings, but I found no paper that states the exact ratio the way D30/D44 do.
- **Weak-shear free flows / C_mu not constant (Rodi).** Launder, Morse, Rodi & Spalding (1973, NASA SP-321, free shear flow prediction comparison) say Rodi found C_mu is not constant and propose a dependence on P/eps, with a figure. The same variation is used in their k-eps^2 model. Verified from a search snippet only. The functional form and constants are not read. Predecessor: Rodi & Spalding (1970, Warme- und Stoffubertragung 3, 85-95). Verified as a reference-list entry only.
- **Modern descendant.** The wind-turbine k-eps-f_P limiter (nu_t = C_mu f_P k^2/eps, with C_R = 4.5 tuned to LES) is a P/eps-type correction. It is verified from a snippet only; the paper is not identified.
- **Constant eddy viscosity in wakes.** Townsend (1949) fitted a nu_T ~ u0*delta form to the planar wake. Cafiero, Obligado & Vassilicos (2018) test this. They give no numeric prefactors and do not cover plane wakes, mixing layers or round jets. They do not cite Rodi.
- **Far-wake anomaly.** Standard k-eps is reported to be wrong in wakes (too dissipative), per the wind-turbine snippets. Pope's 1978 round-jet vortex-stretching correction (AIAA J. 16, 279; C_eps3 about 0.79) is from memory, unverified.

**Published explanations**
- **Initial-condition dependence (George 1989, "The self-preservation of turbulent flows and its relation to initial conditions and coherent structures", in Advances in Turbulence, Hemisphere, pp. 1-41).** Via citing papers only: similarity profiles are not universal unless all wakes grow at the same rate, and growth-rate differences are attributed to coherent structures. If turbulence were independent of initial conditions, no universal single-point model could exist.
- **Johansson, George & Gourlay (2003, Phys. Fluids 15, 603).** Abstract and citing papers only. Two similarity states exist, one at infinite and one at low local Reynolds number. Every axisymmetric wake eventually reaches the low-Re state. Initial conditions change the growth rates.
- **Wygnanski, Champagne & Marasli (1986, JFM 168, 31-71).** Abstract only. Large structures in the unforced small-deficit plane wake follow 2-D instability modes. This supports the large-structure-memory explanation.
- **Production/dissipation ratio.** Rodi's C_mu(P/eps) is this explanation. Pope's round-jet P/eps of about 0.8 comes from a snippet of the book, not checked.

**Published R_T (wake vs jets vs mixing layer).** Not found in any open source I could read. The Cafiero 2018 paper states only scalings. Any table of nu_T/(U_s b) per flow from Townsend, Pope, Wilcox or Rodi (1975) is unverified and must be read from the book or paper itself.

**Known failures and criticisms**
- A constant C_mu is too dissipative in wakes (snippets).
- Cafiero et al. report that the planar jet and axisymmetric wake do not follow Kolmogorov dissipation scaling. This conflicts with an eps ~ k^1.5/L closure.
- An f_P tuned to far-wake deficits does badly in the near wake, and the reverse (snippet).

**Untried, as far as I can tell (moderate confidence, because the primary papers were not read)**
- I found no paper that states one P/eps-free rule across wake, jet and mixing layer with the wake offset as a prediction. I did not search for one thoroughly.
- Whether Rodi's C_mu(P/eps) closes the wake-to-jet ratio without per-flow constants is unchecked. Its form is unread.
- Prior-art row 36 (Villermaux 2025, non-local closure) already covers part of the overlap.

**Next reads for the caller (open):** Johansson et al. core.ac.uk/download/357208479.pdf (probably the 2003 paper); Launder et al. 1973 (NTRS scanned, needs OCR); George 1989 (no open copy found).

**Sources**
- Launder, Morse, Rodi & Spalding (1973), NASA SP-321: https://ntrs.nasa.gov/api/citations/19730019433/downloads/19730019433.pdf (scan, not read)
- Cafiero, Obligado & Vassilicos (2018), arXiv:1811.02444, listed in the paper register as a preprint, not a verified journal version: https://arxiv.org/abs/1811.02444 (read via the ar5iv summary)
- Wygnanski et al. (1986): https://www.cambridge.org/core/product/identifier/S0022112086000289/type/journal_article (abstract)
- Johansson et al. (2003): https://core.ac.uk/download/357208479.pdf (not read)
- Cited by title only (George 1989, Pope 1978, Townsend 1949, Rodi 1975): unverified.

**Papers to register (papers.md, 5-column: Key | Full citation | DOI or URL | Used for | PDF)**
| LaunderMorse1973 | Launder, B. E., Morse, A., Rodi, W. & Spalding, D. B. (1973). The prediction of free shear flows: a comparison of the performance of six turbulence models. NASA SP-321 (Free Turbulent Shear Flows, vol. 1). | https://ntrs.nasa.gov/api/citations/19730019433/downloads/19730019433.pdf | D30/D44 prior art: Rodi C_mu(P/eps) for weak-shear flows; scan, not read | ? |
| RodiSpalding1970 | Rodi, W. & Spalding, D. B. (1970). A two-parameter model of turbulence and its application to free jets. Warme- und Stoffubertragung 3, 85-95. | doi? | D30/D44 prior art: predecessor of Rodi's model; not obtained | ? |
| George1989 | George, W. K. (1989). The self-preservation of turbulent flows and its relation to initial conditions and coherent structures. In Advances in Turbulence (Arndt & George eds.), Hemisphere, 1-41. | doi? | D30/D44 prior art: initial-condition dependence of wake growth; not obtained | ? |
| Johansson2003 | Johansson, P. B. V., George, W. K. & Gourlay, M. J. (2003). Equilibrium similarity, effects of initial conditions and local Reynolds number on the axisymmetric wake. Phys. Fluids 15, 603-617. | doi:10.1063/1.1536976 | D30/D44 prior art: wake similarity states; abstract only | ? |
| Wygnanski1986 | Wygnanski, I., Champagne, F. & Marasli, B. (1986). On the large-scale structures in two-dimensional, small-deficit, turbulent wakes. J. Fluid Mech. 168, 31-71. | doi:10.1017/S0022112086000289 | D30/D44 prior art: large-structure memory in the plane wake; abstract only | ? |
| Cafiero2018 | Cafiero, G., Obligado, M. & Vassilicos, J. C. (2018). Length scales and eddy viscosities in turbulent free shear flows. arXiv:1811.02444 | arXiv:1811.02444 | D30/D44 prior art: eddy-viscosity scalings, wake and planar jet | ? |
| Pope1978 | Pope, S. B. (1978). An explanation of the turbulent round-jet/plane-jet anomaly. AIAA J. 16, 279-281. | doi? | D30/D44 prior art: k-eps round-jet correction; from memory, unverified | ? |
| Townsend1949 | Townsend, A. A. (1949). Momentum and energy diffusion in the turbulent wake of a cylinder. Proc. R. Soc. A 197, 124-140. | doi? | D30/D44 prior art: constant eddy viscosity in the wake; from memory, unverified | ? |
