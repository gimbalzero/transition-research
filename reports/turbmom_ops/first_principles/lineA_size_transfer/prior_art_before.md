# Prior-art report (stage BEFORE), stored verbatim

Subagent `turbmom-prior-art`, model opus, effort medium, 2026-12-13, on commit 453e004. Text below is the agent's
report, unedited. Note for blindness: it quotes Tavoularis & Karnik values (anisotropies, `P/eps`, `S k/eps`), which
are therefore SEEN by this session from here on.

**Prior-art report: LOOPA1, pair-exchange kernel plus exact RDT for homogeneous shear (stage BEFORE, commit 453e004)**

The search was shallow. Two primary sources were read in substance: Van Slooten & Pope 1997 (pp. 1085–1097) and Chasnov 1991 (pp. 188–194). Everything else is from abstracts or search snippets. HAL was blocked by a bot wall, so the Mons and Briard numbers were not reached.

**1. Is the pair-exchange / catalyst reading published?** Largely yes.
- **Gain/loss split of closure transfer.** In EDQNM/TFM the transfer splits into an eddy-damping "drain" term proportional to k²E(k) and a "backscatter" or "eddy-noise" term proportional to E(p)E(q). Leslie & Quarini 1979 split gross drain into net drain plus backscatter (verified from the abstract). Chasnov 1991 (read) writes this as η(k|k_m) and F(k|k_m) with a(k,p,q) and b = (p/k)(xy+z³) (his eqs. 10–13).
- **Your step 4 divergence.** Chasnov's eqs. 20–21 cover it. The supergrid eddy-damping and forcing terms diverge as the large-scale cutoff k₀→0, and they cancel exactly in the net transfer. He attributes them to "random uniform convection" (sweeping) of small scales by large ones. He also gives asymptotes η⁺ = 0.44 Ko^-3/2 and F⁺ = 0.49 Ko^-3/2 (k/k_m)⁴, and notes that Kraichnan 1976 found both parts diverge with a cusp at k→k_m.
- **"Catalyst" language.** Domaradzki & Rogallo 1990 described local energy transfer carried by nonlocal triads whose large-scale leg catalyses the exchange; this comes from abstracts and secondary summaries. Leith 1967 gave a diffusion approximation to spectral transfer (unverified).
- **2D-3C triad.** Moffatt 2014 (JFM 741, R3) rotates each triad into a plane. The flow is then 2D with a passive out-of-plane component (verified only through papers that cite it). Waleffe 1992 (helical triads, instability assumption) is unverified beyond its abstract. The 2D triad coefficient (p²−q²)(k²−q²), and its sign change when the catalyst is the middle leg, is classical Fjørtoft/Kraichnan 2D theory (unverified).
- **Backscatter-to-net ratio.** I did not find a published figure for gross forward flux ≈2.2ε and backward ≈1.2ε in EDQNM or LRA. I could not read the Kraichnan 1971 full text or Leslie & Quarini's numbers. Kraichnan 1971 reports C = 1.40 in 3D from its turbulence model (abstract).

**2. Two-point closures applied to homogeneous shear**
- **Mons, Cambon & Sagaut 2016** (JFM 788, 147–182, doi 10.1017/jfm.2015.705), from the abstract: anisotropic EDQNM, truncated at the first relevant angular order, with directional and polarisation anisotropy. It reproduces eventual exponential growth of kinetic energy. No numbers were visible.
- **Briard et al. 2016** (J. Turbul. 17, 699): DNS and experimental growth rates scatter between γ = 0.07 and 0.33 (snippet).
- **Zhu, Cambon & Godeferd:** they state the MCS model needs improvement for quantitative comparison with DNS. Exponential growth in non-rotating shear came out only with a hybrid of anisotropic EDQNM and Weinstock's return-to-isotropy model (snippet, unverified detail).
- **Weinstock 2013** (JFM 727, 256–281): nonlinear pressure–strain is taken as first order in spectral anisotropy as an extension of RDT, and "the nonlinear growth rate is determined" (abstract; no numbers seen).
- **Not checked:** Cambon, Jeandel & Mathieu 1981, Bertoglio 1982, Clark & Zemach 1995 and Canuto–Dubovikov. All their numbers and constants are unverified.

**3. Linearised versions: exact RDT plus stochastic wave-vector relaxation.** This has been published. Van Slooten & Pope 1997 (Phys. Fluids 9, 1085, read) carry an exact RDT particle system for velocity and wave vector, adapted from the Kassinos–Reynolds PRM.
- **Their "Iso" model** puts the wave direction e* on an isotropic random walk on the unit sphere at rate a_e ε/k, with a Langevin velocity term at rate a_u ε/k. Their eq. 54 has a_e = a_u = 0.3, set by convenience.
- **Constants fitted to shear:** C_ε1 = 1.5625 and C_ε2 = 1.9 are chosen to force P/ε = 1.6.
- **Asymptotic shear results (their Table I).** Iso model: b11 = .223, b12 = −.156, b22 = −.203, b33 = −.020, Sk/ε = 5.12. Comparison data:
  - Tavoularis & Karnik: b11 .18±.04, b12 −.16±.01, b22 −.11±.02, b33 −.06±.03, P/ε 1.47±.14, Sk/ε 4.60±.14.
  - Rogers–Moin–Reynolds DNS: .215, −.158, −.153, −.062, P/ε 1.80, Sk/ε 5.7.
- **Stated failures:** Iso gives the wrong 22/33 split, and k grows much faster than DNS, which they attribute to the dissipation model.

Related work:
- Dubrulle, Laval, Nazarenko & Zaboronski 2004 (arXiv physics/0304035) evolve small scales under stochastic large-scale distortion and drop local interactions.
- Mann 1994 combines RDT with an eddy lifetime ∝ k^-2/3 that is fitted (unverified).

**4. What looks untried.** I found no published wave-vector jump kernel derived term by term from the LRA/EDQNM triad coefficient with a fixed Kolmogorov catalyst. Such a kernel would be signed, scale-similar, carry the 2D-3C polarisation and have no constants fitted to shear. I also found none that replaces the fitted isotropic diffusion of the PRM/Van Slooten-type models, coupled to exact RDT. Confidence is low, because the HAL full texts (MCS, Briard) and the older Cambon/Bertoglio work went unread.

**Sources**
- Van Slooten & Pope 1997, Phys. Fluids 9:1085, https://tcg.mae.cornell.edu/pubs/VanSlooten_P_PF_97.pdf
- Chasnov 1991, Phys. Fluids A 3:188, https://www.math.hkust.edu.hk/~machas/cv/backscatter.pdf
- Mons, Cambon & Sagaut 2016 (abstract); Weinstock 2013 (abstract)
- Leslie & Quarini 1979, JFM 91:65 (abstract)
- Domaradzki & Rogallo 1990, Phys. Fluids A 2:413 (secondary)
- Moffatt 2014 (secondary)
- Kraichnan 1971, JFM 47:525 (abstract)

**Ratings.** (i) The pair-exchange kernel as a derivation is N1, because the drain/backscatter split, the divergent sweeping terms that cancel, catalyst triads and the 2D-3C triad are all published. (ii) Its use with exact RDT as a shear model is N2, as below.

```
NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 0
nearest: Van Slooten & Pope 1997 (exact RDT + isotropic wave-vector random walk, fitted constants); Mons-Cambon-Sagaut 2016 (anisotropic EDQNM with RDT terms)
difference: kernel derived from LRA triads with a fixed Kolmogorov catalyst (signed, scale-similar, 2D-3C polarisation) instead of fitted diffusion or full nonlinear closure; nearest work not excluded
would_change: Cambon-Jeandel-Mathieu 1981 / Bertoglio 1982 / MCS full text showing a linearised fixed-spectrum EDQNM+RDT shear solution would move (ii) to N1
```
Sub-rating (i), pair-exchange kernel: N1, confidence medium. Nearest is Chasnov 1991 together with Leslie & Quarini 1979.

(The agent's proposed register rows are entered in `reports/turbmom_ops/papers.md` by this session where the paper was used.)
