Prior-art check, stage BEFORE, standard depth: CS-torque-target (commit fcaa071, main)

I had no git access, so I read the working-tree copies of the shallow report, `PLAN_torque_reference.md`, the header of `torque_score.py`, and the `papers.md` and `prior_art.md` entries.

**Already known?**
- **(i) The target T is published.** Perot & Moin 1996 is already registered. Perot 1999, which I have now read in full, defines the scalar potential φ and the vector potential ψ by ∇φ+∇×ψ = ∇·R, ∇·ψ = 0 (eq. 2), with −∇²ψ = ∇×(∇·R) (eq. 3b). So T = −∇²ψ₃, the sign set by the convention used. In flows with one inhomogeneous direction ψ₃ = R₁₂ and φ = R₂₂. Perot states that "Only the vector potential has the ability to effect the mean vorticity". He notes that linear eddy viscosity is equivalent to ψ = ν_T ω when second derivatives of ν_T are small (p. 14).
- **(ii) Scoring closures by T, region by region, as a reference table:** not found.

**Perot 1999: exactly what is modelled and scored**
- **Modelled.** Transport equations for k, ε, φ and ψ. ν_T = C_μ φk/ε with C_μ = 0.21. σ_k = 0.79, C_p1 = 4.2, C_p2 = 3/5, C_p3 = 0.12, C_p4 = 6/7, C_ε1 = 1.5, C_ε2 = 1.83, C_ε3 = 0.17, α = 1/(1+1.5φ/k), E = 1.1.
- **Scored, all a posteriori, all on mean velocity and stresses:**
  - Channel at Re 7900 and 90660: U, k, ε, R₂₂, R₁₂.
  - Rotating channel.
  - Mixing layer: U, k, spreading rate 0.063, peak R₂₂ and R₁₂; standard k-ε is shown alongside, a posteriori only.
  - Samuel–Joubert C_f and U; Schubauer–Spangenberg U.
  - Backward step at Re 5100: reattachment 6.36h against 6.28h in the DNS, and U profiles.
- **Not scored:** ψ or T is never compared with DNS, and no other closure is evaluated a priori.
- **Perot & Wang 1999, read in full,** is the same kind of comparison (U, Nu) for the step at Re 5100 and 37500 and for an impinging jet.

**Known failures and criticisms**
- Perot 1999: "the behavior of the turbulence in the attachment zone could be improved"; additional terms are needed "when the flow has more than one inhomogeneous direction".
- Perot & Wang: at high Re, recirculation strength is underpredicted and recovery is too slow.
- Brener 2021 (abstract): explicit RANS with DNS stresses is ill-conditioned.

**Search for closures ranked by the vorticity source or the force vector**
- **(a) Ducts.**
  - Pečnik & Iaccarino 2007 (pp. 333-338 read) write the exact streamwise-vorticity equation with the Reynolds-stress source terms A2 and A3. They compare a v²-f extension only a posteriori, on velocities and stresses.
  - El Yahyaoui et al. 2002 (read in full): an a priori test of an explicit algebraic stress model on square-duct DNS (Gavrilakis), scored on stress profiles and invariant maps only.
  - Modesti 2020 (abstract): a priori tests of linear and nonlinear eddy viscosity, k-ε and v²-f, on stresses.
  - Mompean et al. 1996: a priori test of nonlinear k-ε models; not read.
  - Speziale 1982, Demuren & Rodi 1984, Huser & Biringen 1993 and Pirozzoli et al. 2018: not obtained or not read.
- **(b) Data-driven work.**
  - Cruz 2019, Brener 2021 and Amarloo 2022 (pp. 1-10 read) propagate the DNS stress tensor or the force vector into RANS. They score the resulting mean-velocity error over the duct cross-section (Amarloo eqs. 21-22) on channel, duct and hills. That is error propagation, not ranking of closures by their force or its curl.
  - Patel et al. 2024 (abstract) and Zhao et al. 2026 (abstract; adjoint weights for stress errors, duct and hills) are near.
  - Wu, Xiao & Paterson 2018: not checked.
- **(c) Error propagation.** Thompson et al. 2016 (abstract) gauge DNS statistical error by integrating the channel momentum balance with the DNS stresses. This is the 1-D analogue of the plan's E_noise identity; it is not 2-D, not torque-based and not a closure score.
- **Overall:** I found no region-resolved (shear-layer vs recirculation) table of closure error in T for separated flows.

**What is untried (medium confidence).** Scoring published closures a priori by cell-integrated T on hills and bubbles, region by region, against a noise floor taken from the vorticity flux. The main risk is that Mompean 1996 or Modesti 2020 compare model vorticity sources a priori in ducts; I did not read them.

**Sources** (read in full: Perot 1999; Perot & Wang 1999; El Yahyaoui 2002)
- Perot 1999, Phys. Fluids 11, 2645-2656, doi 10.1063/1.870126. Author copy: https://websites.umass.edu/perot/files/2021/12/BFP_pof_final.pdf (full).
- Perot & Wang 1999, 4th ICTMM. Author copy: https://websites.umass.edu/perot/files/2021/12/corsica.pdf (full).
- El Yahyaoui, Mompean & Naji 2002, C. R. Mécanique 330, 27-34, doi 10.1016/S1631-0721(02)01423-7. https://comptes-rendus.academie-sciences.fr/mecanique/item/10.1016/S1631-0721(02)01423-7.pdf (full).
- Pečnik & Iaccarino 2007, CTR ARB 333-344. https://web.stanford.edu/group/ctr/ResBriefs07/29_pecnik_pp333_344.pdf (pp. 333-338).
- Amarloo et al. 2022. https://arxiv.org/abs/2209.03911 (pp. 1-10).
- Abstract or metadata only:
  - Brener et al. 2021, doi 10.1017/jfm.2021.148 (closed).
  - Modesti 2020, doi 10.1007/s00162-020-00545-9.
  - Thompson et al. 2016, Comput. Fluids 130, 1-7, doi 10.1016/j.compfluid.2016.01.014.
  - Patel et al. 2024, arXiv 2306.01065.
  - Zhao et al. 2026, arXiv 2609.31037.
  - Foures et al. 2014, JFM 759, 404-431, https://hal-polytechnique.archives-ouvertes.fr/hal-01117094.
- Unverified:
  - Cruz 2019: DOI 10.1016/j.compfluid.2019.104258.
  - Mompean 1996: Phys. Fluids 8, 1856, doi 10.1063/1.868968, from search snippets.
- Blocked hosts (not retried): DTIC, core.ac.uk, research.tudelft.nl, Springer.

**Papers to register**
```
| PerotWang1999 | Perot, B. & Wang, H. (1999). Modeling separation and reattachment using the turbulent potential model. 4th Int. Symp. Engineering Turbulence Modelling and Measurements | https://websites.umass.edu/perot/files/2021/12/corsica.pdf | prior_art (CS-torque-target): read in full | open author copy (upload) |
| ElYahyaoui2002 | El Yahyaoui, O., Mompean, G. & Naji, H. (2002). Evaluation a priori d'un modèle non-linéaire de turbulence. C. R. Mécanique 330, 27-34 | 10.1016/S1631-0721(02)01423-7 | prior_art (CS-torque-target): read in full | open (upload) |
| PecnikIaccarino2007 | Pečnik, R. & Iaccarino, G. (2007). Predictions of turbulent secondary flows using the v2-f model. CTR Annual Research Briefs 2007, 333-344 | https://web.stanford.edu/group/ctr/ResBriefs07/29_pecnik_pp333_344.pdf | prior_art (CS-torque-target): pp. 333-338 | open (upload) |
| Mompean1996 | Mompean, G., Gavrilakis, S., Machiels, L. & Deville, M. O. (1996). On predicting the turbulence-induced secondary flows using nonlinear k-ε models. Phys. Fluids 8(7), 1856-1868 | 10.1063/1.868968 (unverified) | prior_art (CS-torque-target): not read | wanted |
| Thompson2016 | Thompson, R. L., Sampaio, L. E. B., de Bragança Alves, F. A. V., Thais, L. & Mompean, G. (2016). A methodology to evaluate statistical errors in DNS data of plane channel flows. Comput. Fluids 130, 1-7 | 10.1016/j.compfluid.2016.01.014 | prior_art (CS-torque-target): abstract | wanted |
| Patel2024 | Patel, Y., Mons, V., Marquet, O. & Rigas, G. (2024). Turbulence model augmented physics informed neural networks for mean flow reconstruction. Phys. Rev. Fluids (accepted) | https://arxiv.org/abs/2306.01065 | prior_art (CS-torque-target): abstract | open (upload) |
| Zhao2026 | Zhao, Z., Wang, H., Kim, Y., Jee, S. & Xiao, H. (2026). Goal-oriented weighting of Reynolds-stress data for learning turbulence models in complex flows (preprint) | https://arxiv.org/abs/2609.31037 | prior_art (CS-torque-target): abstract | open (upload) |
| Foures2014 | Foures, D., Dovetta, N., Sipp, D. & Schmid, P. J. (2014). A data-assimilation method for Reynolds-averaged Navier-Stokes-driven mean flow reconstruction. J. Fluid Mech. 759, 404-431 | https://hal-polytechnique.archives-ouvertes.fr/hal-01117094 | prior_art (CS-torque-target): metadata | open HAL (upload) |
```
**Rows to update:**
- Perot1999: URL as above; read in full; open author copy (upload); DOI 10.1063/1.870126.
- Cruz2019: DOI as above (unverified).
- Brener2021, Modesti2020a and Amarloo2022: add CS-torque-target with the depth read.

**Still unread:** Mompean 1996, Modesti 2020, Cruz 2019 and Brener 2021 in full; Speziale 1982; Demuren & Rodi 1984; Huser & Biringen 1993; Wu, Xiao & Paterson 2018; Berrone & Oberto 2022; Perot 1999 figure pages 25-29.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Perot 1999 Phys. Fluids 11, 2645 (T = -Lap psi_3 as closure variable, a-posteriori tests incl. backward step); Modesti 2020 / El Yahyaoui 2002 (a-priori closure tests on duct DNS, scored on stresses); Brener 2021 / Amarloo 2022 (force vector propagated, mean-velocity error)
difference: a-priori score of published closures by cell-integrated T, region-resolved (shear layer vs recirculation) on separated-flow DNS, with a vorticity-flux noise floor; not found, nearest work not excluded (Mompean 1996, Modesti 2020 unread in full)
would_change: Mompean 1996 or Modesti 2020 full text comparing model and DNS streamwise-vorticity source a priori would move scoring to N1; reading both and finding none would support N3
```
**Sub-ratings:**
- (i) T as the closure target and quantity: N1, high confidence. Perot & Moin 1996 and Perot 1999 eq. 3b; equivalent after rearrangement.
- (ii) Scoring closures by T as a reference table: N2, as above. This agrees with the shallow N2 and is now at standard depth.

All files read are under /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/ (the downloaded PDFs; untrusted, not committed).