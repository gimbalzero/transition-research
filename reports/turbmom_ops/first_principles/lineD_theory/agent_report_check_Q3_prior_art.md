# Independent check of Q3 against the stored reading reports (subagent report, stored verbatim)

Subagent: general-purpose, model opus, effort medium, launched by the line D session on 2026-12-13 (resumed session).
Prompt: check every factual claim of `Q3_prior_art_in_full.md` against `agent_report_prior_art_A_*.md`,
`agent_report_prior_art_B_*.md`, `agent_report_lra_factor_sources.md`; assess the proposed N0-N4 ratings; short web
search for missed prior art. Report follows verbatim.

---

CHECK OF Q3_prior_art_in_full.md AGAINST ITS READING REPORTS (independent checker, screen-grade, 2026-12-13)
Sources checked: agent_report_prior_art_A_weinstock_vsp_prm.md (A), agent_report_prior_art_B_cambon_edqnm.md (B), agent_report_lra_factor_sources.md (L); NOTES.md LOOP2-LOOP13; novelty.md (scale and rules). Nothing in the repository was written.

1. CLAIM TABLE (S = SUPPORTED, NR = NOT IN REPORTS, C = CONTRADICTED)
| # | Q3 claim | Mark | Basis |
|---|---|---|---|
| 1 | Pages read per source (sec. 1 table) | S | A table ("21/21", "20/20", "15/15 (text layer only)", "38/51", "about 10 / 51"); B table ("36/36", "27/27", "all 30 text pp", "2385-2396", "pp 1-25 of 27") |
| 2 | Weinstock 2013: abstract only, no lawful open copy | S | A: "abstract only / 26 ... No (closed)" |
| 3 | "Two delegated reading reports" | NR (minor) | A third report (L) is used for the LOOPD1 row and is not listed in sec. 1 |
| 4 | Malkus 1954/56, Busse 1970 "not read" | S as stated, but none of A/B/L searched them at all | They appear in no report |
| 5 | Sec. 2 equivalence (replacement = per-direction Rotta at second moments, "exact") | NR | The author's own derivation. A says only "structurally close to E1". No report checks it. It needs its own independent check |
| 6 | Weinstock abstract: "spectral Rotta-equation", "solution expressed in terms of the RDT solution", exponential growth, "growth rate ... determined" | S | A sec. 1, quoted from the Cambridge abstract page (I confirmed the page exists: JFM 727, 256-281) |
| 7 | "very probably the direction-only form of Weinstock (2013)" | NR / overclaim | A: "unresolved novelty risk". B and A (Zhu 2023) say Weinstock is wavenumber-resolved with isotropic EDQNM transfer, so a "direction-only form" means dropping both. B Ref 2: "Weinstock alone saturates" in pure shear (Zhu 2019), and Q3 omits this |
| 8 | Mons et al. (2016, p.27) quote Weinstock's 0.115 against measured 0.08-0.2 | S in substance, page NR | B: "Weinstock 2013 γ = 0.115; experiments 0.08–0.12; DNS 0.1–0.2". B gives p.27 only for "overestimates γ" |
| 9 | 0.115 is "closer to the data than any of ours" | C (depends on the target) | NOTES l.117 uses a measured 0.142; LOOP's 0.156 is 0.014 from it, Weinstock's 0.115 is 0.027 from it. The claim holds only against Briard's data mean of 0.114 (B Ref 3) |
| 10 | VSP97: exact RDT (eq. 34); diffusion on the sphere at a_e eps/k plus Langevin terms (50-62); drift down the gradient of e.b.e | S | A sec. 2 (i), (iv) |
| 11 | VSP97: "three or four constants per variant" | C (minor) | A: Iso has two (a_e = a_u = 0.3), plus C_eps1 and C_eps2 for every variant |
| 12 | VSP97: fitted to shear anisotropy; "convenience ... not unique"; P/eps = 1.6 built in; b12 -0.156 to -0.173 against -0.16; rotating shear "quantitatively poor"; energy grows too fast; Iso "not recommended"; no curved flow | S | A sec. 2 (ii), (iii), (v) |
| 13 | VJP98: stochastic frequency, fitted pressure transport, mixing layer 0.0114-0.0128 against 0.014, "expected benefits ... not demonstrated" | S | A sec. 3. Q3 omits the experimental range 0.014-0.022 |
| 14 | KR96/97: exact linear part (17-29); effective gradient with 2.2 and 1; randomisation at (8.5/tau) Omega* n.f.n; r12 -0.16; P/eps 1.86 against 1.47; rotating-shear growth too low | S | A sec. 4 |
| 15 | Campos: same physics on the sphere, unstable at large strain | S | A sec. 5 (v) |
| 16 | Cambon school: eta formula, A = 0.36 from K_o, degree 2 (4 in 2018), no shear-fitted constant, the listed tests, gamma 0.33 (0.28), S* 20 against 0.11 and 17, "two to three times higher" | S | B Refs 1-4 |
| 17 | Zhu 2019: exact linear terms saturate; regrowth only with Weinstock's scalar phi(k) | S | B Ref 2 |
| 18 | Mons 2016: LRA "too involved" to give an anisotropic damping | S (paraphrase) | B: "too non-Markovian" |
| 19 | Yoshida 2003: inertial range only, no adjustable number, disagrees with DNS, no growth, P/eps or stresses; direction enters through the mean strain | S | B Ref 5 |
| 20 | Kassinos 2026: wavenumber bands, band-wise structure tensors, "cascade modeling is left outside", shear tested | S (about 10 of 51 pp) | A sec. 4 |
| 21 | E1a: "not as a jump process" | S | A: "E1 ABSENT"; B: "E1 ABSENT" in every ref |
| 22 | E1a: VSP isotropic diffusion is "continuous, not equivalent" | NR | Author's assertion. NOTES l.277-285 (the earlier AFTER report) rated LOOP2/5/7 N1 on VSP97. The two stored ratings disagree on that basis and should be reconciled |
| 23 | E2: none of eight papers read in full selects a rate by maximum growth | S | A: "E2 ... ABSENT everywhere"; B: "None of the pages I read contains ... E2". Briard 2018 max-eigenvalue: B Ref 4 |
| 24 | E3: no n.R.n rate; KR n.f.n with f = 1 - r - d, so the rate "falls" where n.R.n is large | S for the absence. NR for "opposite trend" | A: "f = δ − r − d". The trend holds only at fixed n.d.n; the reports do not say this |
| 25 | E3: LRA has k.Q(q).k | S | L, conversion: "[k·Q(q,t,s′)·k]" |
| 26 | E3: EDQNM damping isotropic | S | B Refs 1-4, 7 ("no damping proportional to k_i k_j R_ij or n·R·n anywhere searched") |
| 27 | E4: fixed constants through a changing mean flow are standard; no paper read tests Holloway-Tavoularis or Chebbi | S | B Ref 1 E4 PARTLY; A: "None ... tests curved, S-bend or Holloway–Tavoularis flows" |
| 28 | Sec. 5.6: "no published model was run on the same data" | NR / overclaim | Not scoped. Neither the experimental papers nor the work citing them was read. Sec. 4 scopes it correctly |
| 29 | LOOPD1: correct kernel in Gotoh & Kaneda 2023, who note the same slip in the 1987 paper | S | L, p.7 quotation |
| 30 | LOOPD1: "at most an unreported misprint in one paper" | C | L: "YIK 2003 eq. (23) and GK1988 eq. (14) as printed are both a factor 2 too small". That is two papers, plus the acknowledged 1987 one |
| 31 | "Under the project's rules that caps every row at N2" | C (misattributed) | novelty.md: the N2 cap applies to a search weaker than standard or with fewer than three sources read in full. Q3's depth is standard. The cap is a stricter self-imposed choice, which is prudent but is not the rule |

2. OVERCLAIMS AND OMISSIONS
- (a) Sec. 2 / item 7: "very probably the direction-only form of Weinstock" goes beyond the evidence. The basis is the abstract plus two second-hand lines. Q3 does say that Weinstock was read as an abstract only, and the rating is hedged ("low confidence"). The prose in sec. 2 and sec. 5.1 ("probably Weinstock's") is stronger than report A's "structurally close". Q3 also omits Zhu 2019's finding that Weinstock's term alone saturates in pure shear, which is in tension with the reliance on Weinstock's 0.115.
- (b) Q3 omits a source read in full that is closer to E1a's moment form than Weinstock. Zhu 2019 eq. 2.13-2.15 (B Ref 2) adds T^(E) = T^(E)2 - phi^RTI (E - E^(2)) to exact linear terms: a per-wave-vector linear relaxation at a rate that does not depend on direction. If E^(2) is the isotropic target, which report B does not define, this is a primary source read in full that supports N1 for E1a without relying on Weinstock. Q3 should cite it or say why it differs.
- (c) Item 9: the comparison "closer than any of ours" depends on the target and fails against the project's own 0.142.
- (d) Item 30: the LOOPD1 row understates the published inconsistency (two printed sources with the factor-2 slip). The N0/N1 rating is unaffected.
- (e) Negative claims: E1-E3 are scoped to "papers read", which is correct. Their breadth, however, is the RDT-closure family only (Pope, Kassinos-Reynolds, Cambon, LRA). Not searched: the eddy-lifetime RDT literature (Mann 1994 and its successors; Townsend 1970/1976 finite-strain RDT), extremum-principle closures (Malkus/Busse; maximum entropy production; Tao's maximum-information closures), and the curved-shear modelling literature. "Not found" for E2 is fair at this depth, but it is not grounds for more than N2.
- (f) Sec. 2's "exact" equivalence is unreviewed, and Q3 rests its main downgrade on it. The downgrade is conservative, but the derivation still needs an independent check before it is quoted as exact.

3. RATING ASSESSMENT (scale in novelty.md: N3/N4 need standard depth, at least three sources read in full and, at the "after" stage, a second check from a different model family)
- E1a, uniform replacement, N1 low confidence: consistent and probably correct, but on a better basis than Q3 gives: Zhu 2019 (read in full; see 2b), Mann 1994 (isotropic eddies sheared by RDT over a finite lifetime; see 4) and Townsend. The strongest rating the evidence allows is N1 at the moment level. The jump formulation as such is N2 at most, because it is a restatement unless it predicts something that differs at second moments, and Q3 itself says it does not.
- E1b, direction-dependent hazard, N2: consistent.
- E2, maximum-growth selection, N2 nearest work not excluded: consistent. Formally the depth would allow N3 (UNCONFIRMED). But Q1 maps E2 onto the Malkus maximum-transport family, which was not read, and that is a named, unexcluded neighbour. The strongest defensible rating is N2. N3 is not justified until Malkus/Busse and the MEP and maximum-information closures (Tao) have been checked.
- E3, 3 s n.R.n/q^2, N2: consistent. Direction-dependent slow rates from one-point tensors are published (KR n.f.n; VSP n.b.n drift; Yoshida S_mn k_m k_n). The depth formally allows N3 (UNCONFIRMED, second check needed). My one search found no n.R.n-proportional damping. N2 is the prudent maximum. N3 would need the second check and a reading of Kassinos 2026 in full, since its band-wise structure tensors are an unexcluded neighbour.
- E4, carried constants N0/N1 and S-bend test N2: consistent. The S-bend item is a test on a data set, not a mechanism. N2 ("domain") is the ceiling, and sec. 5.6 must be scoped as in item 28.
- E5, size-carrying, N2: consistent, but N1 is arguable. Mann (1994) already sheared isotropic eddies with a size-dependent lifetime set by the spectrum (tau ~ k^-1 (int_k^inf E)^-1/2, about k^-2/3 in the inertial range), and EDQNM time scales were discussed as the alternative (Kelly 2018). The new part is at most "lifetime from LRA constants with no fitted number". The point is moot, since E5 failed its frozen test.
- LOOPD1, N0/N1: consistent. The correct equation is published (GK2023), so N0 for the equation. The factor-2 observation is an erratum-level remark, not a result.
- LOOP6 negative, N2: consistent at this depth.

4. POSSIBLE MISSED PRIOR ART (web search, abstracts and secondary pages only; nothing downloaded)
- Mann, J. (1994) J. Fluid Mech. 273, 141-168, "The spatial structure of neutral atmospheric surface-layer turbulence": RDT of isotropic turbulence with an eddy lifetime that depends on size, and three parameters including a lifetime constant. This is the nearest unread work for E1 and E5. https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/spatial-structure-of-neutral-atmospheric-surfacelayer-turbulence/ACFE1EA8C45763481CBEB193B314E2EB
- Kelly, M. (2018) Wind Energ. Sci. 3, 533-543: the lifetime was "prescribed, not derived" by Mann; the paper derives a shear dependence and contrasts it with EDQNM time scales. https://wes.copernicus.org/articles/3/533/2018/
- Townsend, A.A. (1970) J. Fluid Mech., "Entrainment and the structure of turbulent flow": shear-flow structure resembles a finite plane shearing of isotropic turbulence (the equilibrium-strain idea; also in Townsend's 1976 book). This is the historical root of "isotropic births distorted for a finite time". https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/entrainment-and-the-structure-of-turbulent-flow/8D711A61BCDA3C846852B5673BCF2242
- Maxey, M.R. (1982) J. Fluid Mech., "Distortion of turbulence in flows with parallel streamlines": RDT moments in uniform shear with an equation for the effective distortion strain, intended for a turbulence model. It is close to E4's "carried" quantity. https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/distortion-of-turbulence-in-flows-with-parallel-streamlines/6D5131818FA939FF8AC0B9B36D980863
- Kida & Hunt (1989) J. Fluid Mech., random-distortion RDT, a neighbour for the renewal picture: https://data-ww3.ifremer.fr/BIB/Kida_Hunt_JFM1989.pdf
- For E2: no source found that selects a relaxation or eddy-damping rate by maximum growth, maximum entropy production, marginal stability or maximum transport in an RDT or Kelvin-mode model. The nearest leads are Tao's maximum-information closure for homogeneous shear (it imposes max sigma = 0 on the correlation growth rate, which is the opposite constraint; arXiv:1408.0376, https://arxiv.org/pdf/1408.0376v4) and MEP admissibility arguments (arXiv:2003.05517). Neither was read.
- For E3: no damping proportional to k_i R_ij k_j or n.R.n was found. EDMAC (arXiv:2407.10129) is direction-dependent through the wave frequency, not R_ij, which agrees with report B Ref 7.

5. VERDICT
Q3 is largely faithful to its reading reports: 24 of 31 claims are supported. Two errors in it are factual: the "one paper" misprint statement and the "closer than any of ours" growth-rate comparison. It also misstates the N2-cap rule (stricter than the rule, so harmless). It overclaims in two places: "very probably Weinstock's direction-only form", and the unscoped "no published model was run on the same data". It omits Zhu 2019's own per-wave-vector relaxation and the Mann 1994 eddy-lifetime RDT line, which bear on E1 and E5. The proposed ratings are consistent with the scale and should not be raised. E1a should rest on Zhu 2019 and Mann 1994 rather than on the unread Weinstock, and E5 is closer to N1 than Q3 says.
VERDICT: PASS WITH CORRECTIONS (fix items 9, 28, 30, 31 and sec. 2's "very probably"; add Zhu 2019 eq. 2.13 and Mann 1994 as nearest work; no rating above N2 for any element).
