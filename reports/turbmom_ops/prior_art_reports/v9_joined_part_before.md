# Prior art, stage BEFORE: no joined part beyond s waves (Eluned, 29 December 2026)
*Stored from the report; wording kept, layout shortened.* Codes: [F] read in full, [P] partly, [A] abstract, [S] search summary only.

**1. Done before? Yes, in essence.**
- **Montgomery 1976**, "A BBGKY framework for fluid turbulence", Phys. Fluids 19, 802 [A] https://doi.org/10.1063/1.861545 , https://ntrs.nasa.gov/search.jsp?R=19760051700 . Liouville and BBGKY on the densities of Fourier coefficients, closed by neglecting five-coefficient correlation functions. **That is your s = 4.** Base case 2-D inviscid; damping and forcing "can be included". He then approximates further to a kinetic equation. He says the neglect need not mean cumulant discard or quasi-normality. His exact definition of the correlation function is unverified (body not opened).
- **Cho, Venturi, Karniadakis 2016**, JCP 305, 817 [F] https://www.cfm.brown.edu/faculty/gk/PUBS/documents/Cho_JCP_Numerical.pdf . Densities of single variables and pairs: Kraichnan-Orszag (3 variables), Lorenz-96 (40). Not your cut: the triple is replaced by p_ik p_j.
- Others: state-space-split (Er & Iu 2011 [S]) https://global-sci.org/intro/article_detail/cicp/7482.html ; cumulant-neglect (Wu & Lin 1984; Sun & Hsu 1987 [S]), by moment order, not by distinct groups; Lundgren 1967, points in space.

**2. What went wrong**
- **Morillo, Gomez-Ordonez, Casado 2013** [F] https://arxiv.org/abs/1307.0543 . Cumulant cut *by order* on noisy coupled oscillators: spurious coexisting states, dependence on the start, large errors at N = 3. Reliable where only one stationary solution exists.
- Cho et al.: small errors in mild cases; no failure reported. Montgomery: spectra stay positive after his extra approximations; the relaxation rate is undetermined. Quasi-normal: negative energies (Ogura 1963) [A]. Fan & Ahmadi 1990, title only.
- *Not found:* negative densities, or a coupling threshold, for the Ursell cut on mode densities.

**3. Rivals.** **Singer 2004**, J. Chem. Phys. 121, 3657 [F] https://web.math.princeton.edu/~amits/publications/JCP121.pdf . Maximum entropy with given pair densities gives a product of unknown pair functions; it equals the Kirkwood formula only in the infinite-volume limit. For few modes don't treat the two as one closure. He calls choosing a closure "an art". Kuehn 2015 review [P] https://arxiv.org/abs/1505.02190 : no unifying closure theory. A comparison of these rivals on modes: not found.

**4. Basis.** No treatment found where the choice of modes is forced. Bazdenkov & Kukharkin criticise Qian's 1983 Liouville closure as depending on the choice of variables [S].

**5. Reference dependence.** Standard for anchored/ANOVA truncation: Kuo et al. 2010 [A] https://www.ams.org/journals/mcom/2010-79-270/S0025-5718-09-02319-9 ; Zhang, Choi, Karniadakis [A]. *Not found:* that the Hermite or moment cut converges to this as rungs grow.

**Untried, as far as found (low to medium confidence):** the stationary law of a damped noise-driven system with whole densities under the Ursell cut at s >= 3; rivals compared on modes; an argument forcing the cut or the basis. *Not searched:* textbooks, Russian work, wave turbulence. AMS and core.ac.uk returned 403.

**Novelty.** (a) closure on densities by groups of distinct modes: **N1**, confidence medium; nearest Montgomery 1976; would change with his full text (N0 if he states this cut for the forced, damped case; N2 if his "correlation function" isn't the Ursell part). (b) the linear cut keeps the reference in its limit: **N2**, confidence low; nearest Kuo et al. 2010.
