# Prior art: signed superposition of eddy families (wildcard F2), 2026-12-12, main caea834

Verbatim report of the prior-art agent.

PRIOR-ART REPORT: "Signed superposition of eddy families" (wildcard line, main caea834). Checked 2026-12-12.

ALREADY KNOWN? Yes, as a closure, for 50 years. It is Bradshaw's "interaction hypothesis", also called "superposition" or "timesharing".
- Bradshaw, Dean & McEligot (1973) treat duct flow as two wall layers. Each layer has its own shear-stress equation (the Bradshaw-Ferriss-Atwell, or BFA, method). The two stresses, of opposite sign, are added algebraically. The paper states that the turbulence fields superpose and that the boundary-layer constants work unchanged (abstract seen).
- Morel, Torda & Bradshaw (1972/73) and Morel & Torda (1974) apply the same scheme to jets and wakes. Each side of a velocity extremum is a "simple" layer. Quote: "the algebraic sum of these profiles in the region of overlap gives the shear profile of the complete flow." Their reason is the wildcard's argument: k cannot change sign, "which precludes the use of constant a1". All thin shear flows are to be "combinations" of two basic layers, the boundary layer and the mixing layer (NTRS full text read, pp. 549-559).
- The wildcard's specific readings are not found published: k as the unsigned sum of family energies, Couette as a same-sign two-family case, and families tied to vorticity layers rather than to velocity extrema or walls.
- Townsend's attached-eddy model is a superposition of eddies attached to one wall. No published two-wall signed attached-eddy treatment of the channel or Couette flow was found (moderate confidence).

IN WHAT FORM (Morel-Torda-Bradshaw)
- Per layer: τ = a1 q², ε = τ|τ|^½/L, and convective diffusion G τ|τ_max|^½. These turn the energy equation into a transport equation for τ.
- Constants: a1 = 0.15 (so τ/k = 0.30) and L/δ = 0.09, both constant. G is a function of y/δ.
- The momentum equation uses τ⁺ + τ⁻ in the overlap. Negative production limits how far a layer reaches past the extremum.
- All functions depend on y/δ and on dδ/dx, the spreading rate normalised by the still-air jet. As published, the spreading rate is therefore an input to the structure, which is an R4/R9 problem. The BFA constants are as read in the NTRS paper; that a1 = 0.15 appears in BFA 1967 itself is unverified.

KNOWN FAILURES
- Duct: Dean & Bradshaw (1976) measured large eddies erupting across the centre line from both sides. They found superposition "a physically reasonable first approximation". Exact superposition is impossible in a nonlinear system; they suggest correlating the departures from it.
- Jets and wakes: more interaction than in ducts. The centre-line stress is about 0.55 τ_max, against 0.1 τ_max in the duct, and G had to be altered. A wake in a pressure gradient drifts away from self-preservation. The trailing-edge region (boundary-layer structure) is handled poorly, and small-deficit wakes do not forget their initial shear (Morel, Torda & Bradshaw).
- Plane jet: Weir, Wood & Bradshaw (1981) found the triple products near the centre line "greatly altered by the interaction": the eddies do not time-share there, though the maximum-shear region is unaffected. They expect that a transport equation for the triple product is needed.
- Wall jet: in a published discussion Bradshaw says the interaction of opposite-signed layers is poorly understood (search snippet only, unverified).
- Attached-eddy model: Townsend chose the eddy-size distribution so that the stress is constant (Woodcock & Marusic 2015). Perry & Marusic (1995) needed detached "wake" eddies as well as attached ones. Perry, Marusic & Jones (2002) obtained boundary-layer closure empirically and only outline closure through the attached-eddy model. So this is a stress-given-mean or spectra model, not a predictive momentum closure.

COUETTE AND STRUCTURE EVIDENCE
- Lee & Moser (2018): wall-to-wall Couette rolls carry up to half of the Reynolds shear stress near the centre, with no analogue in Poiseuille flow, and "The reason for this difference is not clear."
- Gandía-Barberá et al. (2018): the large structures disappear once the Reynolds stress changes sign anywhere in Couette-Poiseuille flow (abstract seen).
- Lozano-Durán, Flores & Jiménez (2012): wall-attached Q-structures carry most of the channel stress; detached ones cancel.
- Dong et al. (2017): stress-carrying structures in homogeneous shear are tied to shear, not to walls. This supports the R10 move to shear sources, as evidence only.
- Free-shear eddy models (Philip & Marusic 2012; Tam & Chen 1979; the vortex-street jet model, JFM 1982, authors unverified, probably Oler & Goldschmidt) fit or prescribe structure. The vortex-street model gets the sign of the stress wrong (abstract).

OVERLAPS WITH THE REPOSITORY
- D52: a constant τ/k = 0.30 is Bradshaw's a1. A constant link is Couette-incompatible per D52's own data.
- Ledger #41/#43 and D39/D42/D43 (ownership by same-sign stress): the interaction scheme is an alternative to ownership. If the families are tied to walls, the wildcard idea re-enters the wall-ownership forms already judged negative on the step. Its distinct content is the source assignment, which is untested.

UNTRIED (moderate confidence; full texts of Bradshaw-Dean-McEligot and Morel-Torda 1974 not read)
- The interaction scheme on plane Couette or Couette-Poiseuille flow.
- One constant set with no dδ/dx dependence across all rows.
- k as a separately conserved unsigned sum.
- Families seeded by vorticity layers on a separated step.
- Any test of the scheme's centre-line τ/k against DNS.

SOURCES
1. Bradshaw, Dean & McEligot 1973, J. Fluids Eng. 95(2), 214-219. Abstract only.
2. Morel, Torda & Bradshaw 1972/73, "Turbulent kinetic energy equation and free mixing", NASA Langley Free Turbulent Shear Flows conference, pp. 549-559 (SP number unverified). https://ntrs.nasa.gov/citations/19730019437
3. Morel & Torda 1974, AIAA J. 12(4), 533-540, doi:10.2514/3.49281. Not read.
4. Dean & Bradshaw 1976, JFM 78, 641-676. Abstract only.
5. Weir, Wood & Bradshaw 1981, JFM 107, 237-260, doi:10.1017/S0022112081001766. Abstract only.
6. Woodcock & Marusic 2015, Phys. Fluids 27, 015104, doi:10.1063/1.4905301. Open copy: https://hdl.handle.net/11343/55092 (pp. 1-2 read).
7. Perry & Marusic 1995, JFM 298, 361-388, doi:10.1017/S0022112095003363.
8. Perry, Marusic & Jones 2002, JFM 461, 61-91. Abstract only.
9. Perry & Chong 1982, JFM 119, 173-217, doi:10.1017/S0022112082001311.
10. Perry, Henbest & Chong 1986, JFM 165, 163-199, doi:10.1017/S002211208600304X.
11. Marusic & Monty 2019, Annu. Rev. Fluid Mech. 51, 49-74 (end page unverified), doi:10.1146/annurev-fluid-010518-040427.
12. Lee & Moser 2018, arXiv:1706.09800.
13. Gandía-Barberá, Hoyas, Oberlack & Kraheberger 2018, Phys. Fluids 30, 041702, doi:10.1063/1.5028324. Open copy: https://riunet.upv.es/handle/10251/177030
14. Lozano-Durán, Flores & Jiménez 2012, JFM 694, 100-130.
15. Dong, Lozano-Durán, Sekimoto & Jiménez 2017, JFM 816, 167-208.
16. Philip & Marusic 2012, Phys. Fluids 24, 055108, doi:10.1063/1.4719156.
17. Tam & Chen 1979, JFM, "A statistical model of turbulence in two-dimensional mixing layers". Volume not found.
18. Bradshaw, Ferriss & Atwell 1967, JFM 28, 593-616.

PAPERS TO REGISTER (lines for reports/turbmom_ops/papers.md)
| BradshawDeanMcEligot1973 | Bradshaw, P., Dean, R. B. & McEligot, D. M. (1973). Calculation of interacting turbulent shear layers: duct flow. J. Fluids Eng. 95, 214-219 | doi? | prior_art (wildcard superposition); abstract only | wanted |
| MorelTordaBradshaw1973 | Morel, T., Torda, T. P. & Bradshaw, P. (1973). Turbulent kinetic energy equation and free mixing. NASA Langley conf. Free Turbulent Shear Flows, pp. 549-559 | https://ntrs.nasa.gov/citations/19730019437 | prior_art (wildcard superposition); read | ? |
| MorelTorda1974 | Morel, T. & Torda, T. P. (1974). Calculation of free turbulent mixing by the interaction approach. AIAA J. 12, 533-540 | 10.2514/3.49281 | prior_art (wildcard); not read | wanted |
| DeanBradshaw1976 | Dean, R. B. & Bradshaw, P. (1976). Measurements of interacting turbulent shear layers in a duct. J. Fluid Mech. 78, 641-676 | doi? | prior_art (wildcard); abstract only | wanted |
| Weir1981 | Weir, A. D., Wood, D. H. & Bradshaw, P. (1981). Interacting turbulent shear layers in a plane jet. J. Fluid Mech. 107, 237-260 | 10.1017/S0022112081001766 | prior_art (wildcard); abstract only | wanted |
| Bradshaw1967 | Bradshaw, P., Ferriss, D. H. & Atwell, N. P. (1967). Calculation of boundary-layer development using the turbulent energy equation. J. Fluid Mech. 28, 593-616 | doi? | prior_art (wildcard; D52 a1) | wanted |
| PerryMarusic1995 | Perry, A. E. & Marusic, I. (1995). A wall-wake model for the turbulence structure of boundary layers. Part 1. J. Fluid Mech. 298, 361-388 | 10.1017/S0022112095003363 | prior_art (wildcard) | wanted |
| PerryMarusicJones2002 | Perry, A. E., Marusic, I. & Jones, M. B. (2002). On the streamwise evolution of turbulent boundary layers in arbitrary pressure gradients. J. Fluid Mech. 461, 61-91 | doi? | prior_art (wildcard); abstract only | wanted |
| MarusicMonty2019 | Marusic, I. & Monty, J. P. (2019). Attached eddy model of wall turbulence. Annu. Rev. Fluid Mech. 51, 49-74 | 10.1146/annurev-fluid-010518-040427 | prior_art (wildcard) | wanted |
| GandiaBarbera2018 | Gandía-Barberá, S., Hoyas, S., Oberlack, M. & Kraheberger, S. (2018). The link between the Reynolds shear stress and the large structures of turbulent Couette-Poiseuille flow. Phys. Fluids 30, 041702 | 10.1063/1.5028324 ; https://riunet.upv.es/handle/10251/177030 | prior_art (wildcard); abstract only | ? |
| LozanoDuran2012 | Lozano-Durán, A., Flores, O. & Jiménez, J. (2012). The three-dimensional structure of momentum transfer in turbulent channels. J. Fluid Mech. 694, 100-130 | 10.1017/jfm.2011.524 | prior_art (wildcard); abstract only | ? |
| Dong2017 | Dong, S., Lozano-Durán, A., Sekimoto, A. & Jiménez, J. (2017). Coherent structures in statistically stationary homogeneous shear turbulence. J. Fluid Mech. 816, 167-208 | 10.1017/jfm.2017.78 | prior_art (wildcard); abstract only | ? |
| PhilipMarusic2012 | Philip, J. & Marusic, I. (2012). Large-scale eddies and their role in entrainment in turbulent jets and wakes. Phys. Fluids 24, 055108 | 10.1063/1.4719156 | prior_art (wildcard); abstract only | ? |
Update the existing rows Perry1982, Woodcock2015 and Lee2018 with the details above.

The DOIs in the LozanoDuran2012 and Dong2017 rows (10.1017/jfm.2011.524 and 10.1017/jfm.2017.78) are from memory and unverified; the Dong2017 DOI was inferred from the PII S0022112017000787.

Files read: /home/user/transition-research/reports/turbmom_ops/requirements.md, /home/user/transition-research/reports/turbmom_ops/prior_art.md, /home/user/transition-research/reports/turbmom_ops/papers.md (grep), /home/user/transition-research/reports/turbmom_ops/discriminator/assumptions.md (#2, #7, #18, #41-#44), and the head of D52 in /home/user/transition-research/reports/turbmom_derivations.md. Not read: AGENTS.md (its content was supplied as CLAUDE.md) and the wildcard STATE.md on branch origin/line/wildcard.
