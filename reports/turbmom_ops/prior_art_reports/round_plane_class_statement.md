# Prior art: round-jet/plane-jet anomaly as a class statement (wildcard audition 4)

Stored verbatim (prior-art agent, 2026-12-12, checked against main d0e490b). Wildcard items marked "from memory" or "snippet" are unverified.

---

PRIOR-ART REPORT: wildcard audition 4, a class statement that S_round > S_plane for every closure local in (f, f′) in similarity units (checked against main d0e490b)

I did not repeat what earlier reports already cover: neg_plane_round_jet.md, extra_strain_sensitivity.md (I6) and wildcard_wake_jet_bound.md. This time I read Pope 1978 in full (author scan, 3 pages) and the Launder et al. 1973 scan at pp. 361–372 and Tables 1–4 (pp. 408–411).

**Already known?**
- **The anomaly: yes.** Its name is the "round-jet/plane-jet anomaly" (Pope 1978). Pope (p. 279, read) writes: "The discrepancy between calculated and measured values is found with both mean-flow and Reynolds-stress closures."
  - With boundary-layer constants, k-ε overestimates the round-jet rate by about 40%: 0.125 computed against 0.086 measured.
  - "Experimental data indicate that the round jet spreads about 15% less rapidly than the plane jet, while its calculated spreading rate is 15% greater."
- **That local mixing-length closures need a smaller constant for the round jet: yes, as a calibration fact.** Launder, Morse, Rodi & Spalding (1973), Table 1 (p. 408, read) gives l_m = λ·y_G, where y_G is the 10–90% width:
  - λ = 0.11 for axisymmetric flows and 0.125 for plane flows.
  - Table 2 (Prandtl energy model, p. 409): λ_s = 0.625 axisymmetric against 0.875 plane.
  - Table 3 (kε1, p. 410): the axisymmetric case changes C_μ and C_ε2 through centreline dU/dx.
  - p. 365: "a different constant of proportionality is adopted for plane and axisymmetric flows."
  - p. 370: a more elaborate pressure-strain model "will be needed if the axisymmetric and plane flows are to be well predicted with a single set of constants."
- **Uniform ν_t.**
  - Plane jet: S·R_T = 4 asinh²1 = 3.107, with R_T = U_s y_½/ν_t (already logged, SternPope7a).
  - Round jet: ν̂_T = S/(8(√2−1)), Pope (2000) eq. 5.104, seen only in a search snippet. This gives S·R_T = 3.314.
  - At equal R_T the ratio is 3.314/3.107 = 1.067. That is my arithmetic and is stated in no source.
- **The class theorem: not found.** I found no published proof, by Kamke comparison, monotonicity or anything else, that every closure local in (f, f′) orders the two rates. I also found no statement that the anomaly is a property of the similarity equations themselves. Confidence is moderate: the search covered web searches and the two primary papers above. Wilcox's book, Rodi 1975 and Pope (2000) §5.4 were not opened.

**In what form, to test as published.**
- Mixing length: λ = 0.125 (plane) and 0.11 (round) on y_G (Launder 1973).
- Uniform ν_t: the R_T relations above.
- k-ε (Launder 1973 kε1 plane constants): C_μ = 0.09, C_ε1 = 1.43, C_ε2 = 1.92, σ_k = 1.0, σ_ε = 1.3.
- Pope's fix: an extra C_ε3·χ term, χ = ω_ij ω_jk s_ki, with C_ε3 = 0.79 fitted to the round jet (eq. 11). Pope's constants are C_ε1 = 1.45 and C_ε2 = 1.90.

**Known failures and criticisms.**
- All published fixes leave the local class. Some use centreline quantities (Launder 1973; McGuirk & Rodi; Morse; Pope calls these "action at a distance"). Others retune C_ε1 to 1.6, which Pope says gives up "any notion of generality". Pope's own term is identically zero in planar flows.
- Unverified (snippets only): realizable k-ε gets both jets; Rubel 1985 reports a round-jet/radial-jet anomaly under the Pope term.
- Unverified, from memory: Wilcox's tables give
  - mixing length: α ≈ 0.098 (plane jet) and 0.080 (round jet);
  - standard k-ε: plane jet 0.109, round jet 0.120;
  - k-ω 2006 with f_β: plane jet 0.108, round jet 0.094;
  - measured: plane jet 0.100–0.110, round jet 0.086–0.096.

  These need checking against the book.

**Mechanisms published for round < plane.**
- Vortex stretching of turbulent vorticity by the axisymmetric mean strain (Pope 1978).
- Centreline dU/dx corrections (Launder; McGuirk & Rodi; Morse).
- Strain/rotation-dependent C_μ (realizable model, Shih 1994, already logged).

I found no mechanism inside the local (f, f′) class that gives round < plane.

**What is untried, as far as I can tell.**
- A general ordering theorem for this closure class.
- An explicit statement that position-free local closures cannot reproduce the measured ratio.

Confidence: moderate for the published record (I found none). Low that Townsend, Tennekes & Lumley, or Pope (2000) do not state it informally, because none of them were opened.

**Sources**
- Pope, S. B. (1978). An explanation of the turbulent round-jet/plane-jet anomaly. AIAA J. 16(3), 279–281. https://tcg.mae.cornell.edu/pubs/Pope_AIAAJ_78.pdf (read in full).
- Launder, B. E., Morse, A., Rodi, W. & Spalding, D. B. (1973). NASA SP-321, pp. 361–372 and 408–413 read. https://ntrs.nasa.gov/citations/19730019433
- Pope, S. B. (2000). Turbulent Flows, CUP, eq. 5.104 (search snippet only).
- Stern lecture notes (SternPope7a, already registered).
- Kim, S. K., Chung, M. K. & Cho, J. R. (1992). NTRS 19930018245. Abstract read only; a search snippet attributes the "25% faster" statement to it, unverified.
- Kamke, E. (1932). Acta Math. 58: the comparison theorem for cooperative systems. Citation details unverified; not opened.

**Papers to register**
| Launder1973 | (existing row) add: Tables 1–4 read (pp. 408–411): λ = 0.11 axisymmetric / 0.125 plane | — | prior_art (wildcard audition 4) | in Drive |
| Pope1978 | (existing row) add: prior_art (wildcard audition 4) | — | — | in Drive |
| Pope2000 | Pope, S. B. (2000). Turbulent Flows. Cambridge University Press (eq. 5.104, round-jet uniform ν_T; snippet only) | ISBN 9780521598866 | prior_art (wildcard audition 4) | wanted |
| Kim1992 | Kim, S. K., Chung, M. K. & Cho, J. R. (1992). Analysis of the effect of initial conditions on the initial development of a turbulent jet. NTRS 19930018245 | https://ntrs.nasa.gov/citations/19930018245 | prior_art (wildcard audition 4); abstract only | web (NTRS, open) |
| Kamke1932 | Kamke, E. (1932). Zur Theorie der Systeme gewöhnlicher Differentialgleichungen II. Acta Math. 58 (details unverified) | doi? | prior_art (wildcard audition 4); not opened | wanted |
