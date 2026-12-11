# Prior-art report: transient-growth thresholds in free shear; Lessen's marginal instability (line `stability`, 2026-12-11, at f119d62)

Stored verbatim from the `turbmom-prior-art` agent. Sources marked read were opened; the rest are leads.

## Prior-art report: stability line, items (a) and (b) (commit f119d62)

I could not run git, so I did not read the line's STATE.md on `line/stability`. I read `reports/turbmom_ops/prior_art_reports/stability.md` and grepped `papers.md` and `prior_art.md` so as not to repeat checks.

### (a) Threshold on optimal transient growth to set a free-shear spreading rate

**Already known?** I found no paper that uses a transient-growth or resolvent-gain threshold to predict a spreading rate, or any other mean quantity, of a jet, wake or mixing layer. Nearest precedent: Markeviciute & Kerswell 2024, channel only. **Read** (arXiv HTML v3, as relayed by the fetch tool):
- The threshold is a secondary energy gain on a frozen streak, G_s ≈ 50. They say LD21's figure 22 suggests "closer to 40 than 50" (§3.1).
- The horizon is an eddy turnover time t⁺_e = Re_τ q²/ε taken from DNS. They use no eddy viscosity.
- G_s ≈ 90 at Re_τ = 180 (minimal box) and ≈ 31–33 at Re_τ = 550 (large box).
- The mean profiles come from DNS. The criterion is proposed, not used, to select a profile.
- Free shear flows are not mentioned.

**What is published for jets (read).**
- Pickering et al. 2020, arXiv:1909.09737, §1:
  - "Garnaud et al. (2013a) yield a stable spectrum (for jets that are not too highly heated), and the characterization of instability mechanisms required transient (non-modal) growth."
  - Garnaud et al. 2013a used "a global transient analysis, for both incompressible laminar and turbulent jets," but "noted there was no firm evidence of lift-up."
  - I did not open Garnaud 2013a: the LaTeX copy at LadHyX returned 404. Its content here is second-hand.
- Pickering et al. 2020, §2.3, eq. (2.7): the eddy viscosity is μ_T = ρ̄ c k^{1/2} l_m. Here l_m is the width where TKE exceeds 10% of its maximum, and c = 0.0065 was chosen "considering the favourable SPOD-resolvent alignments." It is therefore calibrated to data.
- Pickering et al. 2020, §3.2–3.3 and fig. 4(b):
  - The resolvent gain σ₁² of the Mach 0.4 jet is about 10⁵–10⁶ as St → 0, with m = 1 largest. (I read these values off the figure; they are approximate.)
  - Lift-up dominates "as St/m → 0". The dominant azimuthal wavenumber is "inversely proportional to streamwise distance": above 5 near the nozzle, 1–2 beyond the potential core.
- Pickering et al. 2021, arXiv:2005.10964, Table 2 and §3:
  - Schmidt et al. 2018 used a uniform Re_T = 3×10⁴, "an order of magnitude smaller than the molecular Reynolds number, yet not consistent with the expected magnitude of an eddy viscosity (i.e. Re_T << 3×10⁴)". They call it "a regularization".
  - Other options tested: an optimal μ_T(x) found separately for each (St, m); a mean-flow-consistent μ_T; a RANS k–ε μ_T = c ρ̄ C_μ k²/ε (C_μ = 0.0874/a, with a = 1.2–1.575 tuned per jet, §3.3); and an optimal constant 1/Re_T.
  - Finding: one calibrated constant gives results "generally close to the optimal" (abstract).

**Known failures and criticisms (read).**
- Gains and mode shapes depend on the eddy-viscosity model. The authors treat it as ad hoc and fit its coefficient to SPOD, not from first principles (Pickering 2021, §1 and §3).
- Markeviciute & Kerswell list their own limits (§2.5, §4): frozen streaks, maximum rather than expected growth ("allows too much growth"), a threshold uncertain between 40 and 50, and the minimal box at Re_τ = 720 (≈90) not following the claimed downward trend with Re_τ.

**Not opened (second-hand or unverified).**
- Jiménez-González & Brancher 2017 (Phys. Fluids 29, 114101): HAL blocked the fetch. The search snippet says optimal gain ∝ Re² and optimal time ∝ Re, for laminar frozen and diffusing base flows only.
- Jeun, Nichols & Jovanović 2016: RANS base flows, M_j 0.6–1.8. A snippet attributed to Pickering 2020b, not checked, says they used a molecular-viscosity Reynolds number.
- Nogueira et al. 2019 (JFM 873): HAL blocked the fetch.
- Marant & Cossu 2018 (tanh mixing layer): seen only in a search snippet.

**Plane jets, wakes, mixing layers.**
- I found no turbulent-mean, eddy-viscosity transient-growth or resolvent study of a plane jet or plane wake.
- Nekkanti et al. 2023 (disk wake): SPOD and bispectral analysis only, streaks at m = 2, no gain analysis (abstract read).
- I found no comparison of round and plane jet gains.

**Untried:** a growth threshold mapped to Re_T and then to S in free shear flows, and any round/plane/wake comparison of such a threshold. Moderate confidence, about 12 searches.

### (b) Lessen 1974, 1976, 1978

**I could not open any of the three primary papers lawfully.** The JFM 1978 page shows only metadata ("Get access"), and no open copy turned up. The AIP papers have no abstract online (Scilit). Lessen & Paillet is Phys. Fluids 19, 943–944, DOI 10.1063/1.861587; the register's "942" and "doi?" should be corrected.

What I did read:
- **JFM 1978 abstract, paraphrased:** the classical power laws "determine a fixed turbulent Reynolds number for each flow". The power laws are then "derived from the principle of marginal instability without the usual assumptions."
- **The 1978 reference list** includes Goertler 1942, Reichardt 1941, Townsend 1956, Schlichting 1968 and Mattingly & Chang 1974. This is consistent with measured profiles being an input (inference, unverified).
- **Lessen, Barcilon & Butler 1977, JFM 82, 449 (abstract only):** a marginal-instability stratified shear layer whose growth stops as Ri → 1/4, "confirmed" by experiment.

**I cannot say whether R_T or S is predicted or taken from measurement, and I found no published Lessen values to compare with the line's S = 0.88 / 0.14 / 0.37.** I found no citing paper, open or closed, that quotes his numbers.

### Sources
- Pickering et al. 2020, JFM 896 A2 — https://arxiv.org/abs/1909.09737 (read pp. 1–14)
- Pickering et al. 2021, JFM 917 A29 (DOI 10.1017/jfm.2021.232) — https://arxiv.org/abs/2005.10964 (read pp. 1–13)
- Markeviciute & Kerswell 2024 — https://arxiv.org/html/2206.09681v3 (read via fetch summary)
- Nekkanti et al. 2023 — https://arxiv.org/abs/2304.08679 (abstract)
- Lessen 1978 — https://doi.org/10.1017/S0022112078002268 (abstract and reference list only)
- Lessen, Barcilon & Butler 1977 (abstract only)

### Papers to register
```
| Pickering2020 | Pickering, E., Rigas, G., Nogueira, P. A. S., Cavalieri, A. V. G., Schmidt, O. T. & Colonius, T. (2020). Lift-up, Kelvin-Helmholtz and Orr mechanisms in turbulent jets. J. Fluid Mech. 896, A2 | arXiv:1909.09737 | prior_art (stability, transient growth); read pp.1-14 | ? |
| Pickering2021 | Pickering, E., Rigas, G., Schmidt, O. T., Sipp, D. & Colonius, T. (2021). Optimal eddy viscosity for resolvent-based models of coherent structures in turbulent jets. J. Fluid Mech. 917, A29 | arXiv:2005.10964 ; 10.1017/jfm.2021.232 | prior_art (stability, eddy-viscosity resolvent); read pp.1-13 | ? |
| Nekkanti2023 | Nekkanti, A., Nidhan, S., Schmidt, O. T. & Sarkar, S. (2023). Large-scale streaks in a turbulent bluff body wake. J. Fluid Mech. 974, A47 | arXiv:2304.08679 ; 10.1017/jfm.2023.783 | prior_art (stability); abstract only | ? |
| Lessen1977 | Lessen, M., Barcilon, A. & Butler, T. E. (1977). On the growth, limiting thickness and dominant eddy scale of turbulent shearing layers in the atmosphere. J. Fluid Mech. 82(3), 449-454 | doi? | prior_art (stability, marginal instability); abstract only | wanted |
```
Corrections to existing rows:
- Lessen1976: Phys. Fluids 19(7), 943–944, DOI 10.1063/1.861587.
- Markeviciute2024: now "partly read (arXiv HTML v3)".
