# Prior-art log

Adopted 2026-12-11. Before a derivation or an audition starts, the `turbmom-prior-art` agent reports what the
literature already says about (a) the idea and (b) the failure it targets, and the entry is added here. Sources are
cited here and registered in [papers.md](papers.md). An idea that is already published is not dropped: it is tested
as that published idea, with its authors' constants, and said so.

## Backlog: negatives to check against the literature

Each of these was found here as a judged negative. Whether it is textbook, and under what name, has not been checked.

| Negative | Where | Suspected prior art (unverified, from memory) | Checked |
|---|---|---|---|
| No single free-shear constant serves all seven free-shear rows (decided by wall jet and mixing layer; D44 finds the plane and round jets alone compatible, so the plane/round claim rests on Results 54-68 only) | D44, Results 54-68 | the "round jet / plane jet anomaly" of two-equation models | shallow leads only: [report](prior_art_reports/neg_plane_round_jet.md) |
| The wake needs more eddy viscosity per width than the jets | D30, D44 | weak-shear / far-wake corrections | shallow leads only: [report](prior_art_reports/neg_wake_eddy_viscosity.md) |
| The outer length under adverse pressure gradient is shorter at fixed δ99 | D40, D41 | defect-layer scalings with a pressure-gradient velocity scale | shallow leads only: [report](prior_art_reports/neg_apg_outer_length.md) |
| The length after reattachment exceeds κy and recovers slowly | D42, D43 | slow recovery of the reattached layer; the dip below the log law | shallow leads only: [report](prior_art_reports/neg_reattachment_recovery.md) |
| Models under-predict plane Couette drag | D34-D37 | | shallow leads only: [report](prior_art_reports/neg_couette_drag.md) |
| Spreading rates depend on initial conditions | Result 64 and the free-shear targets | non-universality of self-similar states | shallow leads only: [report](prior_art_reports/neg_initial_conditions.md) |

## Entries

### Line `stability` (2026-12-11) — [full report](prior_art_reports/stability.md)

- Published, separately for wall flows (Malkus 1956) and free shear flows (Lessen 1974-1978). No source found applies
  one marginality condition across both.
- Known negative: measured channel profiles are far from marginal under the molecular operator (Reynolds & Tiederman
  1967, factor 25 in Reynolds number) and are stable under scalar eddy-viscosity operators (del Álamo & Jiménez 2006,
  Kashyap et al. 2024). **The charter's first channel sketch is therefore already answered for those two operators.**
- Open: anisotropic or two-point operators, a transient-growth threshold (Markeviciute & Kerswell 2024), and whether
  Lessen predicts the spreading rates or takes them from measurement (full text not read).

### Line `nonlocal` (2026-12-11) — [full report](prior_art_reports/nonlocal.md)

- Published. The exact kernel form is Kraichnan (1987) and Hamba (2004, 2005). The closest match to the charter is
  Villermaux (2025): one non-local closure for jets, mixing layers, wake and wall flows, but with integration bounds
  and the constant chosen per flow and no spreading rate predicted.
- Measured kernels exist only for the channel at Re_τ 180 (Park & Mani; Liu et al.; Hamba 2025).
- Untried, as far as a few hours of search shows: one kernel and one constant set on the plane-jet/round-jet pair or
  the wake-to-jet ratio; any non-local model on adverse pressure gradient or recovery after reattachment; a
  flow-derived width that passes the channel exam without wall distance.

**Corrected by the `nonlocal` lead after reading Villermaux (2025) in full (2026-12-11):** (a) its wall form uses a
different transfer velocity from its free-shear form (a symmetric window about y, not a one-sided average) and
assumes constant total stress even in the channel; (b) in the wake the paper drops a factor F(0) = 1/(2√(πa)), about
4, and its wake diffusivity is a quarter of Schlichting's for the same data, so the wake constant cannot be taken from
the paper; (c) only the mixing-layer rate is argued from first principles, through an asserted factor of 2.

Both reports are leads, read mostly from abstracts. A lead must read the full text before citing a claim.

### Line `wildcard`: bound on the wake/plane-jet spreading ratio (2026-12-11) — [full report](prior_art_reports/wildcard_wake_jet_bound.md)

- The class bound itself (ratio strictly inside (1/4, 1/2) for every local shape law scaled on U_s and y_half) was
  not found published. Townsend, Tennekes & Lumley, Rodi and George could not be opened, so this is moderate
  confidence.
- Two members of the class are published and were read: the uniform eddy-viscosity solutions (Pope ch. 5, via lecture
  notes) give a ratio of 0.446 at equal R_T, and Schlichting (NACA TM-1218) states that the mixing-length constant must
  differ between the wake (0.207) and the jet boundary (0.0682).
- Fixed-constant transport models, which are outside the class, under-spread the far wake by about 30% while
  matching the jet (Bardina et al. 1997).

### Line `nonlocal`: scale-free Hilbert closure; temporal vs spatial jets (2026-12-11) — [full report](prior_art_reports/nonlocal_hilbert_and_temporal_spatial.md)

- The linear version is published (Epps & Cushman-Roisin 2018): the friction velocity is imposed, the domain is simply
  truncated at the wall, and the constant is fitted (0.192); κ is not derived. Tested on a boundary layer and Couette
  only. A quadratic scale-free non-local closure exists (Cushman-Roisin & Jenkins 2006, closed access, not read): it is
  the nearest published form and should be obtained and tested as published. No Hilbert-squared form, wall mirroring
  or free-shear test was found.
- Temporal and spatial wakes are stated equivalent only at small deficit (Ghosal & Rogers 1997), with non-unique
  self-similar states. No published equivalence for jets, and no published comparison of eddy viscosity per
  (velocity × width) between temporal and spatial plane jets on the same profile was found.

### Line `stability`: transient-growth thresholds in free shear; Lessen (2026-12-11) — [full report](prior_art_reports/stability_transient_growth_and_lessen.md)

- No paper was found that uses a transient-growth or resolvent-gain threshold to predict a spreading rate or any mean
  quantity of a jet, wake or mixing layer. The nearest precedent (Markeviciute & Kerswell 2024) is a channel
  diagnostic with DNS input.
- Resolvent work on turbulent round jets (Pickering et al. 2020, 2021, read) finds the mean stable, gains and mode
  shapes dependent on the eddy-viscosity model, and that model's coefficient fitted to data. No turbulent-mean study
  of a plane jet or plane wake, and no round/plane comparison, was found.
- Lessen 1974-78 could not be opened lawfully. Whether those papers predict the spreading rates or take them from
  measurement is still unknown; no citing paper quoting his numbers was found.

### Backlog I11: short-horizon (rapid-distortion) gain and shear-time rules (2026-12-11) — [full report](prior_art_reports/sheartime_rapid_distortion.md)

- No paper was found that predicts a jet, wake or mixing-layer spreading rate, or a ratio between two of them, from a
  linear or rapid-distortion gain over a fixed horizon (moderate confidence).
- The nearest published shear-time rule is the realizable k–ε model (Shih et al. 1994, read): C_μ falls with Sk/ε,
  one constant set, and the paper reports mixing layer 0.151, plane jet 0.105, round jet 0.094. No wake was tested and
  the wall cases start at y⁺ = 80 with supplied values. It is a transported-scale model, not a wall-distance-free rule
  by itself.
- Rapid-distortion structure models (Hunt & Carruthers 1990, read in part) say the coefficients depend on the initial
  anisotropy and so can differ between flows; no spreading rates are given. Kassinos & Reynolds was tested on
  homogeneous flows only (abstracts).
- The closest fixed-horizon rapid-distortion closure is Mann (1994) for the atmospheric surface layer (read through
  Kelly 2018 only): the eddy lifetime constant is fitted per site and the length is a separate input.

### Backlog I8: one-dimensional turbulence, constants across flows (2026-12-11) — [full report](prior_art_reports/odt_constants_across_flows.md)

- In every source read, wall flows and free flows use different constants, and most free flows use a different
  large-eddy suppression rule from wall flows. No paper was found that carries one set from a wall flow to two free
  flows.
- One report with one formulation (Kerstein et al. 2001, SAND2001-8108, read): C = 3.78 (temporal mixing layer),
  5.55 (temporal wake), 12.73 (channel); Z = 0.02 (free) and 98 (channel). The free-flow values were set by matching
  the DNS growth rates; the report says these "are not stringent tests". Its suppression rule (median shear) needs no
  origin, width or elapsed time, and is the same for all three flows.
- Jets use an elapsed-time rule with an adjustable coefficient and a (virtual) origin (Lignell et al. 2018; Klein et
  al. 2019, read). Pipe and channel cap the eddy size at a calibrated fraction of the domain.
- Untried, as far as found: one C, one Z and one origin-free suppression rule applied to a channel and two free flows
  with spreading rates predicted, not fitted. The two JFM papers (1999, 2001) were not read.

### Backlog I6: extra-strain sensitivity, a strain-to-vorticity factor on the eddy viscosity (2026-12-11) — [full report](prior_art_reports/extra_strain_sensitivity.md)

- Bradshaw (1973, AGARDograph 169) could not be opened. "α of order 10" is confirmed only secondhand and for
  curvature strains (Lucarelli et al. 2018, read; their own data give α of order 1). Values for lateral divergence
  or streamwise strain, and whether one α serves all extra strains, are unverified. A value near 5 for a spreading
  jet is therefore not a published constant.
- Published jet corrections built on dU/dx use centreline quantities, not a local invariant (Launder et al.,
  McGuirk & Rodi, Morse; through Pope 1978, read). Pope calls them "action at a distance".
- Pope's vortex-stretching term (C_ε3 = 0.79, fitted) fixes the round jet and is identically zero in planar flows,
  so it cannot move the wake against the plane jet; it is reported to worsen the radial jet (Rubel 1985, secondhand).
- Rotation and curvature corrections (Spalart–Shur, SST-RC, Hellsten, Kato–Launder): no published spreading rates on
  the canonical free shear flows were found.
- Not found: a local strain/vorticity-ratio factor fitted with one function to the round jet, plane jet and wake
  together (moderate confidence, searches only).


### Wildcard audition 4: round/plane jet ordering for closures local in (f, f′) (2026-12-12) — [full report](prior_art_reports/round_plane_class_statement.md)

- Published: the anomaly itself (Pope 1978: mean-flow and Reynolds-stress closures both give round > plane, about
  +15% against −15% measured); mixing-length calibration with a smaller constant for axisymmetric flows (Launder et
  al. 1973, Table 1: λ 0.11 against 0.125 on y_G). Every published fix leaves the local class (centreline dU/dx
  terms, retuned C_ε1, Pope's vortex-stretching term, strain-dependent C_μ).
- Uniform ν_t at equal R_T gives round/plane 3.314/3.107 = 1.067 (the agent's arithmetic from Pope 2000 eq. 5.104,
  seen as a snippet only).
- Not found: a proof that every position-free closure local in (f, f′) orders the two rates, or a statement that the
  ordering is a property of the similarity equations (moderate confidence; Wilcox, Rodi 1975 and Pope 2000 §5.4 not
  opened).

### Backlog I10: stress as the forced linear response of the mean (2026-12-12) — [full report](prior_art_reports/forced_linear_response_I10.md)

- Published negative: white-in-time forcing of the molecular-viscosity linearized NS about the turbulent channel mean
  cannot reproduce the DNS covariance (Zare, Jovanović & Georgiou 2017, §2.3, §4.1). Jovanović & Bamieh 2005 concerns
  laminar base flows (secondary source only).
- Every model that matches the stresses fits something per flow or per Re: coloured forcing (Zare 2017), Cess νT
  constants and forcing variance (Moarref & Jovanović 2012, mean updated once), or the mean itself (Hwang & Eckhardt
  2020 prescribe it). RNL is self-sustaining with no fitted forcing but gives κ 0.77 and C 14 (Farrell et al. 2016).
- Not found: a forward self-consistent solution with the forcing level fixed by an energy constraint; one forcing law
  across flows; any spreading-rate prediction for a jet, wake or mixing layer.

### Backlog I13: energy-limited parcel excursion length (2026-12-12) — [full report](prior_art_reports/parcel_excursion_length_I13.md)
- Published only for the atmosphere: Bougeault & Lacarrère 1989 (buoyancy brake); Rodier et al. 2017 (shear brake,
  C0 = 0.5 from two neutral LES; power-average combination of l_up and l_down). In neutral flow BL89's length is
  unbounded (Honnert et al. 2021); operational codes still cap it near the ground by the surface distance.
- Engineering relatives: Prandtl's extended (finite-displacement) mixing length with a U″ term (Hutchinson et al.
  2021, far wake); Egolf's difference-quotient model (Couette, channel core, jet, cylinder wake); the von Kármán
  length (SAS); Heisel et al. 2020 uniform momentum zones (ΔU_m ≈ 1.7 u_τ over H_m ≈ 0.75 z in the log region).
- Not found (moderate search): an implicit span ΔU = c√k with k transported; a wall-distance-free combination; any
  test on a wall flow, Couette, separation or free shear.

### Stability attempt 2: mixing length from the width of the local Kelvin-Helmholtz eigenfunction (2026-12-12) — [full report](prior_art_reports/kh_eigenfunction_length_stability2.md)
- No closure found that takes its mixing length from a local stability eigenfunction width (moderate search).
  Relatives: coherent-structure wave models (Liu; Liou & Morris), where the eigenfunction shapes the coherent
  stresses and the background turbulence is closed separately; Sandham & Reynolds 1990 scale mixing-layer growth
  trends with the linear amplification rate.
- For a tanh profile the eigenfunction width is a fixed multiple of δ_ω, so in a free mixing layer l_m = c w_KH is
  the same statement as l_m ∝ δ_ω; the two can differ only where the profile is not tanh (wall, bubble,
  reattachment).
- Known limits: reverse flow above about 15-20% of U∞ makes the profile absolutely unstable and local convective
  theory stops applying; near reattachment the structures are inherited (Troutt et al. 1984); global amplitude is
  poorly predicted even when local shapes match (Gaster, Kit & Wygnanski 1985).

### Backlog I14: exact constraints on momentum transport from the nonlinear term (2026-12-12) — [full report](prior_art_reports/exact_nonlinear_constraints.md)
- Upper-bound theory (Busse 1970; Doering & Constantin 1992-1995; Kerswell 1998; Plasting & Kerswell 2003, Couette
  c_ε ≤ 0.008553): the bounds tend to a constant while measured friction keeps falling; against the committed
  Pirozzoli Couette data the bound is 11-16 times too high (prior-art agent's arithmetic). Extra integral constraints
  barely tighten it (Kerswell & Soward 1996).
- Exact identities (FIK 2002, Renard & Deck 2016, Ricco & Skote 2022) decompose C_f but need the stress profile.
  Klewicki's κ = 0.382 needs an added self-similarity hypothesis. Extremum closures: Malkus refuted; Camassa-Holm
  closures fit α.
- No rigorous bound found for jets, wakes or mixing layers. Untried: free-shear bounds; a bound with an added
  momentum or stress-transport constraint within a factor of 2 of data.

### Backlog I16: wall-owned dissipation length with transported stress (2026-12-12) — [full report](prior_art_reports/dissipation_length_transport_I16.md)
- The frame is Bradshaw, Ferriss & Atwell 1967 (τ transport, prescribed dissipation length). Menter 1993 eq. 18
  writes the same imbalance as τ = √(P/ε) a1 k (SST limiter). A one-sided cap of the transported length at the log
  length after reattachment is the Yap correction (Eisfeld & Rumsey: improves C_f after the step, worsens the hump).
  Two-layer models prescribe l_ε ∝ y near the wall.
- Slow recovery after reattachment is generic (Menter 1993: "all models fail"). Michelassi, Durbin & Mansour 1996
  (v2f vs Le-Moin-Kim DNS): the modelled k budget (P, ε, advection) is right in the recovery, yet ν_t is too low,
  so the failure there sat in the stress-energy link, not in ε/P.
- Not found: a dissipation length scaled by the stress ratio min(τ/τ_w, 1); an always-on algebraic wall dissipation
  length inside τ transport in the reattached region; a published reading of the recovery excess as ε/P > 1 at a
  wall-sized length; any test of these models on Couette core mixing lengths.

## Signed superposition of eddy families (wildcard F2), 2026-12-12 — [report](prior_art_reports/signed_eddy_families_F2.md)
- Known for 50 years as Bradshaw's interaction (superposition) hypothesis: Bradshaw, Dean & McEligot 1973 (duct, two wall layers with signed BFA stresses added); Morel, Torda & Bradshaw 1973 and Morel & Torda 1974 (jets and wakes, one simple layer on each side of a velocity extremum, overlap stresses summed; a1 = 0.15, L/δ = 0.09, G(y/δ), with the spreading rate dδ/dx an input, an R4/R9 problem).
- Known failures: Dean & Bradshaw 1976 (eruptions across the duct centre; superposition only a first approximation); stronger interaction in jets and wakes (centre-line stress ~0.55 τ_max); Weir, Wood & Bradshaw 1981 (triple products near the jet axis greatly altered). The attached-eddy model (Townsend; Perry & Marusic 1995; Perry, Marusic & Jones 2002) gives stress given the mean, not a predictive momentum closure.
- Not found: k as a separately conserved unsigned sum; Couette as a same-sign two-family case; families tied to vorticity layers; the scheme on Couette or on a separated step; one constant set with no dδ/dx input.

## Phase-correlation claims from the imported workstream, 2026-12-12 — [report](prior_art_reports/phase_correlation_claims.md)
- Claim A (four-mode random-phase start; the generated triad correlation changes sign at t = 0.2235 in the full equations
  but stays positive under Galerkin truncation; cubic coefficient 440 − 222m² against 160): the method is standard
  (Wyld/MSR, DIA, one-loop bispectrum, Picard tree series of Sinai, Gubinelli, Morosi & Pizzocchero). Moffatt 2014
  says truncated and full triad evolutions differ markedly but states no sign reversal; Biferale et al. 2012 reverse the
  flux by helical decimation, a different mechanism. Not found: C(t), the crossing, the coefficients, or any sign
  reversal by truncation of a generated phase correlation. Web search only; Kraichnan 1963 and Orszag & Bissonnette
  1967 not read.
- Claim B (two ensembles with equal two-point covariance, energy and dissipation in every realization; opposite t²
  coefficients of ⟨u_x u_y⟩, +34 and −398): the principle is the closure problem (Millionshchikov; Proudman & Reid
  1954; Ogura 1963; Orszag 1970; Kraichnan's few-mode tests). Only the explicit opposite-sign witness appears new;
  Monin & Yaglom vol. 2 not checked.

## Two-band energy (backlog I19), 2026-12-12 — [report](prior_art_reports/two_band_energy_I19.md)
- Known since 1978-80 as the multiple-time-scale (split-spectrum) model: Launder & Schiestel 1978, Hanjalić, Launder &
  Schiestel 1980 (Turbulent Shear Flows 2; not J. Fluids Eng. 102, which is Hanjalić & Launder on irrotational
  strains). Later variants: Fabris et al. 1981, Chen 1985, Schiestel 1987, Kim & Chen 1987/89, Duncan, Liou & Shih 1993.
  Every one read builds ν_t from the total k, and all use wall functions or a y-based near-wall layer.
- Round/plane jet: not fixed with one constant set. In Duncan's Table 2 the round jet spreads faster than the plane in
  HLS (0.106/0.076), Kim-Chen and Duncan, as in k-ε. HLS's round-jet gain partly came from added irrotational-strain
  terms.
- Backward-facing step: better than k-ε (Kim & Chen 6.3H, Chen 6.7H, against k-ε 5.2H; measured 7 ± 1H); recovery
  still under-predicted.
- Fell out of use for sensitivity to the initial k partition, constants that do not transfer between groups (C_p1 0.21,
  1.6 or 2.2), and wall functions.
- Not found: ν_t from k_P alone; a wall-distance-free, wall-integrated form; any hump, hill or Couette test.

## Stress-curvature ω source (wildcard companion candidate, 2026-12-12)

Full report: [prior_art_reports/stress_curvature_source.md](prior_art_reports/stress_curvature_source.md). The
candidate died at its a-priori test (wildcard audition 15) before this report arrived; the entry is kept so that
nobody re-derives it.

- It is Rotta's (1968) third-derivative term in another form: his kL equation has a natural length
  L² ∝ |U′/U‴|, which equals the stress-curvature length when ν_t is uniform (the checker's own arithmetic).
- Menter and Egorov dropped that term as non-intuitive and numerically problematic and used U″ instead, which gives
  the von Kármán length and the SAS and KSKL models. Their source has the opposite sign: it raises ω.
- k-kL (Abdol-Hamid 2013) keeps the von Kármán length with a wall-distance cap: step reattachment 6.3H, hump
  reattachment 1.24c against 1.1c on the TMR page, with poor steady convergence.
- Separation corrections that lower ω exist (Rumsey 2009, a P/ε factor; GEKO's C_SEP, which needs wall distance);
  results are not consistent across flows.
- Not found: a source built on ∇²τ_tot/τ_tot or ∇² ln τ, a source that vanishes identically on parallel wall
  flows, or any test of a stress-curvature model on the round/plane jet pair.


## Elliptic wall-blocking field as the attached/detached discriminator (2026-12-12)

Report: [prior_art_reports/elliptic_blocking_field.md](prior_art_reports/elliptic_blocking_field.md) (verbatim). The
checker read four sources in full and the rest as abstracts; primary papers were blocked.

- The proposed field is the published elliptic-blending parameter α (α − L²∇²α = 1, α = 0 at walls, L from
  k^{3/2}/ε with a Kolmogorov floor): Manceau and Hanjalić 2002, from Durbin's elliptic relaxation.
- It is already used in eddy-viscosity models (BL-v²/k, Lag-EB k-ε) as a gate on terms that are not wall terms.
- Known problems: the operator acts in the log layer, not only the sublayer; EB-SMC over-predicts the hump bubble
  (1.30 against 1.11, a figure reading, unverified); v2-f recovers slowly after step reattachment.
- Not found: any score on the flat-plate bubbles or on free shear flows; any α profile across a detached shear
  layer; α evaluated on DNS to separate crest separations from flat-plate bubbles; α as the sole gate in a
  one-equation or algebraic closure scored on walls, jets and wakes together.
- Away from walls these models are said to revert to their homogeneous form (unverified), so the round-jet anomaly
  would persist.

## Mixing length set by the dissipation length, item F27-lmL (2026-12-12, stage before; novelty N2, shallow)

Report: [prior_art_reports/dissipation_length_relation_F27.md](prior_art_reports/dissipation_length_relation_F27.md)
(verbatim). One source read in full (Launder, Morse, Rodi and Spalding 1973).

- Each part is published: Prandtl's mixing-length stress; l_m = C_μ^{3/4} k^{3/2}/ε in the equilibrium log layer;
  Bradshaw's dissipation length. The relation as a law out of equilibrium was not found.
- It implies a C_μ that rises with P/ε, opposite to Rodi's g(P/ε), realizable k-ε and the SST limiter.
- Known objection: any l_m² stress vanishes where dU/dy = 0, and l_m/L diverges toward a channel centre.
- The relation was refuted here by its own frozen test (carried fact 28) before this report arrived.

## Result 61, the best single rule (2026-12-12, stage after; novelty N2, standard depth)

Report: [prior_art_reports/result61_rule.md](prior_art_reports/result61_rule.md) (verbatim). Three sources read in
full (Xu and Xu 2026; Labarre et al. 2025; Luchini 2017), She, Chen and Hussain 2017 in large part.

- The parts are published. The damping in local stress units is the Cebeci-Smith pressure-gradient damping with a
  cap (N1 for that part). A power of the stress ratio on κy is in Xu and Xu 2026 for channel, open channel and
  pipe, with constants fitted per flow.
- Not found: one stress-ratio exponent and one radius factor with one constant set carried to pressure-gradient
  layers and free shear; the production-site axis factor; the entrainment-set edge length (searched shallowly).
- Scoring: no algebraic model with one constant set scored on wall flows, pressure-gradient layers and free shear
  together was found; transport models (k-ω, Spalart-Allmaras) are scored that way.
- Would lower the rating: the full text of Johnson-King 1985 or Galbraith, Sjolander and Head 1977 (not read)
  showing the same stress-power form.

## The benchmark as a contribution, and the separated-flow table (2026-12-12, stage after; both N2, shallow)

Report: [prior_art_reports/benchmark_and_separated_table.md](prior_art_reports/benchmark_and_separated_table.md)
(verbatim). One source read substantially in full (Rumsey and Coleman 2022); both ratings are capped by depth.

- **Benchmark.** Testing one model with frozen constants across wall, free-shear and separated flows is a long
  tradition (Stanford 1968 and 1980-81; Bradshaw, Launder and Lumley 1996; Bardina et al. 1997; the NASA 2022
  Collaborative Testing Challenge), and each found that no model covers the range. A single score over held-out
  cases is published for separated flows and ducts only (McConkey et al. 2026). Not found together: equal weight
  per family, band-based passes, a sealed held-out set and standard models scored by the same rule.
- **Correction after R109.** Only four in-band free-shear cells lost credit to stop flags. Published
  Wilcox rates remain unverified. See the [review 10 comparison](prior_art_reports/review10.md).
- **Separated-flow table.** The two directions are published separately: stress under-predicted in the hump's
  separated layer (Rumsey 2009; Rumsey and Coleman 2022), and model eddy viscosity above DNS in flat-plate bubbles
  (Coleman, Rumsey and Spalart 2018). One model-free statistic placing smooth-crest, sharp-step and flat-plate
  separations on one scale was not found; Abe 2017, Wu and Piomelli, Fröhlich 2005, Breuer 2009 and Jakirlić were
  not read.

## Clean-slate paper negatives A18 and A22 (2026-12-12, stage after; N1 and N0, shallow)

Report: [prior_art_reports/cleanslate_A18_A22.md](prior_art_reports/cleanslate_A18_A22.md) (verbatim). Nothing read
in full.

- **A18** (no rule −u′v′ = f(y, |dU/dy|, ν) holds across a whole channel): the textbook objection that a mixing
  length gives zero eddy viscosity at a velocity maximum, generalised by one step of dimensional analysis. N1.
- **A22** (inner scaling of the total stress fails by y⁺/Re_τ): the exact channel balance; its role as the
  first correction to the inner expansion is in Afzal and Yajnik 1973 and Monkewitz and Nagib 2023. N0.

## Clean-slate paper rows A36 and A37 (2026-12-12, stage after; both N1, shallow)

Report: [prior_art_reports/cleanslate_A36_A37.md](prior_art_reports/cleanslate_A36_A37.md) (verbatim). One source
read in full (Perot and Moin 1996), one nearly in full (Sliwinski and Rigas 2023).

- **A36** (in parallel flow the realised mean fixes the shear stress exactly): the exact balance, used this way by
  Wu et al. 2019; Perot and Moin 1996 state that with one inhomogeneous direction only R12 acts on the mean and R22
  goes into an effective pressure. The "selection, not existence" wording was not found.
- **A37** (in a steady 2-D mean flow one scalar field of the stress is left free): Perot and Moin 1996, eq. (7):
  only one potential, with Lap ψ₃ = R12,22 − R12,11 + (R11 − R22),12, acts on a 2-D mean flow; Sliwinski and Rigas
  2023 count four unknown fields for two equations; the data-assimilation literature (Foures et al. 2014) recovers
  only the solenoidal part of the Reynolds force. The explicit count "one free scalar" was not found verbatim.
- Not checked by this report: whether anyone has compared the data's torque with the torque a scalar eddy
  viscosity implies on the same mean field in separated flows (the line's next test).

## Clean-slate idea: the turbulent torque as the closure target (2026-12-12, stage before; N1, shallow)

Report: [prior_art_reports/cleanslate_torque_target.md](prior_art_reports/cleanslate_torque_target.md) (verbatim). Two
sources read in full (Perot and Moin 1996; Wu, Zhou and Wu 1996).

- **Closing the torque, its potential or the force vector instead of the stress:** published. Perot and Moin 1996
  propose abandoning the stresses for a "turbulent vorticity" ψ₃ with Lap ψ₃ = T, compute it from DNS of a separating
  boundary layer and a backward-facing step, and give a transport model (their eq. 12b, C_μ = 0.09, tested on channel
  flow); Perot 1999 extends it to a mixing layer, an adverse-pressure-gradient layer and the step. Wu, Zhou and Wu
  1996 propose modelling the mean Lamb vector. Force-vector targets in machine learning: Cruz et al. 2019, Berrone
  and Oberto 2022, Amarloo et al. 2022. N1.
- **Measuring T from DNS:** N1 (Perot and Moin 1996; the duct analogue, Brundrett and Baines 1964).
- **Known failures:** double differentiation of data and spurious far-field values on inversion; the Perot-Moin model
  needs wall distance and is singular where the vorticity vanishes; small force errors give large velocity errors
  (Brener et al. 2021, secondhand); k and the normal stresses are not predicted; realisability cannot be imposed.
- **Not found (medium confidence, shallow search):** T itself, rather than its potential or the force vector, used
  as a local score for arbitrary closures on a fixed mean field in separated flows; a published split of T into its
  normal-stress and shear parts inside 2-D recirculation zones. Rated N2 for that sub-part, nearest work not excluded.

## Nonlocal candidate C-SL: one relaxation curve for the separated shear layer (2026-12-12, stage before; N2, shallow)

Report: [prior_art_reports/nonlocal_C-SL.md](prior_art_reports/nonlocal_C-SL.md) (verbatim). One source read in full;
parts of five others.

- **The parts are published.** A free shear layer needs a long development distance that depends on its initial
  state (Bradshaw 1966, about 1000 initial momentum thicknesses; Bell and Mehta 1990). Scaling separated layers by
  ΔU and δ_ω is standard (Jovic 1996, Castro and Haque 1987, Stella et al. 2017-18, Wu et al. 2019). A relaxation
  of the maximum stress toward an equilibrium value is the Johnson-King 1985 model (N1 for that part).
- **Not found:** one curve of peak −uv/ΔU² against ∫dx/δ_ω across step, hump, crest and flat-plate separations.
- **Published counterexamples to the expected shape** (monotone approach from below): Jovic 1996 (step, Re_h
  37 000) reports high initial values that fall, fail to recover the plane-layer profiles, and overshoot beyond
  6 step heights (hot-wire uncertainty ±18% there); Castro and Haque 1987 report stresses well above plane-layer
  values; Le and Moin 1995 show the step DNS near its plateau by one to two step heights and decaying after
  reattachment.

## Nonlocal diagnostic: is the separated layer's excess stress carried by v′² at fixed −uv/v′²? (2026-12-12, stage before; N2, shallow)

Report: [prior_art_reports/nonlocal_uv_over_v2.md](prior_art_reports/nonlocal_uv_over_v2.md) (verbatim). One source
read in full (Guerin, Knopp et al. 2024); parts of four others.

- **Published:** pressure-strain feeds v′² in separated shear layers (Fröhlich et al. 2005 for the hill; Le and Moin
  1995 for the step); the separated layer's structure differs from the attached one (Guerin et al. 2024: R_uv 0.5-0.6
  in a step's separated layer against 0.4 attached; Eisfeld 2021: plane-layer anisotropies).
- **Values (reviewer's arithmetic from Eisfeld's tables):** −uv/v′² is 0.66-0.69 in the plane mixing layer and 0.68
  in the boundary layer, so this ratio hardly separates the two flow types; R_uv and −uv/k do.
- **Pitfalls:** in 2-D the exact production of −uv is u′²∂V/∂x + v′²∂U/∂y, and the item uses only the thin-layer
  part; curvature, re-entrainment (Castro and Haque 1987) and low-frequency motion are published rival causes of
  elevated normal stresses.
- **Not found:** −uv/v′², v′²/ΔU² and R_uv at the stress peak compared on one footing across hump, step and hill
  against the plane layer.

## Wildcard candidates F1 and F2: mean-field-only closures for both stress components (2026-12-12, stage before; N2 and N1, shallow)

Report: [prior_art_reports/wildcard_F1_F2.md](prior_art_reports/wildcard_F1_F2.md) (verbatim). Gatski and Speziale
1993 read nearly in full; parts of Girimaji 1996 and Wallin's thesis.

- **F1** (quadratic law with a strain-gradient von Kármán length): the tensor form is Spalart's QCR (2000), with
  c_cr1 = 0.3 giving N/(−R12) = 1.2 in simple shear; a zero-equation quadratic mixing-length law exists (Aydın
  2009, geometric length). Known failures: QCR normal stresses much too small in channel flow; larger constants give
  non-physical corner vortices; gains modest outside corner flows. F1 scales the quadratic term by l², so its
  N/R12 grows with |Ω|/|S| where QCR's saturates. The strain-gradient length was not found. N2.
- **F2** (equilibrium EARSM with the time scale fixed by P = ε): that the equilibrium anisotropy depends only on
  the rotation-to-strain ratio is classical (Speziale and Mac Giolla Mhuiris 1989; Gatski and Speziale 1993;
  Girimaji 1996; the "fixed P/ε = 1" curve is drawn in Wallin's thesis). Known failures: worse than a constant-C_μ
  eddy viscosity where P/ε is far below 1; fails with curvature; over-predicts the hump bubble (Jeyapaul and Rumsey
  2013); the coefficients depend on invariants that do not change when the velocity is reversed. Pointwise
  mean-field-only use in separated flow was not found, but it is an application, not a new statement. N1.
- **Not found for either:** an a-priori test of N/R12, or of the stress-strain axis angle, against |Ω|/|S| on
  separated-flow DNS.

## Result 61, wall part: follow-up on the owed papers (after, standard; 2026-12-13)

Report: [prior_art_reports/result61_wall_followup.md](prior_art_reports/result61_wall_followup.md). The wall part of the
rule (κ·y·damping times a power of the local stress ratio) is published in another form: Galbraith, Sjolander & Head
1977 use ℓ = κ·y·D·√(τ/τ_w) with the local stress (seen through Griffin & Fu 2020, not in the original). Ours differs
in constants only (exponent 0.639 against 0.5, a cap at 1, the radius factor). Rating of the wall part: **N1**. Johnson &
King 1985 use the per-station maximum stress and do not lower the rating. The whole rule stays N2 (free-shear length and
one constant set across wall and free-shear flows not found).

## Wildcard audition 32: misalignment at vanishing rotation as a class test (before, shallow; 2026-12-13)

Report: [prior_art_reports/wildcard_a32_misalignment.md](prior_art_reports/wildcard_a32_misalignment.md). Stress-strain
misalignment as a diagnostic is published (Schmitt 2007), and so is the lag explanation (Gence & Mathieu 1979; Revell et
al. 2006). The angle conditioned on |Ω|/|S| → 0 in separated-flow DNS as a test of the whole class was not found: **N2**.
Limit on the class: EARSMs with a strain-rotation correction are outside it.

## Wildcard F3: lag of the stress direction only (before, shallow; 2026-12-13)

Report: [prior_art_reports/wildcard_F3.md](prior_art_reports/wildcard_F3.md). Every part is published separately:
relaxation of the anisotropy direction through an effective strain history (Hamlington & Dahm 2007, time scale k/ε,
history also acts on the magnitude), scalar stress-strain lag (Revell et al. 2006), whole-tensor lag (lagRST, with
known failures: mixing-layer spreading about half the measured rate, separation too long), and the parallel-shear
misalignment has the weak-equilibrium EARSM form. Lagging the angle only, with a time set by the mean strain and a
local magnitude, was not found: **N2**. Edeling et al. 2016 cite Spalart 2015 arguing lag is not the cause of the
failures.

## Nonlocal line: non-local rapid pressure-strain for v′² (before, shallow; 2026-12-13)

Report: [prior_art_reports/nonlocal_rapid_phi22.md](prior_art_reports/nonlocal_rapid_phi22.md). The exact non-local
integral is classical (Chou 1945, Rotta 1951); a closed non-local rapid form with an integral length is published
and untested (Hamlington & Dahm 2009, no wall term); elliptic relaxation is the implicit-kernel version, and its
isotropic kernel is known to be wrong near walls (Manceau, Wang & Laurence 2001, secondary). On the periodic hill
and the curved step, local pressure-strain models were tested a priori and all fail near separation (Jeyapaul &
Rumsey 2013). A non-local kernel tested a priori on separated-flow budgets was not found: **N2**.

## Wildcard: active/inactive split as a closure foundation (before, standard; 2026-12-13)

Report: [prior_art_reports/wildcard_active_inactive.md](prior_art_reports/wildcard_active_inactive.md). The split and
the idea that the outer flow's pressure imposes the inactive motion are published (Townsend 1961, Bradshaw 1967).
Reading the modelled k of two-equation models as the active k, with a transport equation for the inactive k in the
log layer, is published (Yang et al. 2026, abstract only). Non-local pressure terms in closures are published
(wall-echo terms, elliptic relaxation; Manceau, Wang & Laurence 2001). Not found: an inactive energy computed from a
domain pressure integral with a wall image, a single constant -uv/k_a used across Couette, channel and mixing layer,
or any active/inactive decomposition of Couette flow or a mixing layer: **N2**. A named conflict with the proposal's
picture: the Couette rolls are reported to carry up to half of -uv at the centre (Lee & Moser 2018; Pirozzoli et al.
2014), so in Townsend's sense they are partly active. Heisel, Deshpande & Katul 2026 find w'^2 over the local stress
close to 1.55 across channel, pipe, boundary layer and Couette, but not exactly universal.

## I23: eddy superposition with the population from the exact stress (before, shallow; 2026-12-13)

Report: [prior_art_reports/I23_eddy_superposition.md](prior_art_reports/I23_eddy_superposition.md). The step the
charter called new is published: Perry & Marusic 1995 set the eddy weighting functions by deconvolving the Reynolds
shear stress obtained from the mean momentum and continuity equations (as described by Nickels & Marusic 2001, read):
**N1**. Known weaknesses: the eddy shape is found by trial and error, wall eddies alone do not give all components
(wake-type and further eddy families were added), detached eddies are outside the hypothesis. Not found (N2 parts):
two wall families of the same sign for plane Couette running to the full gap, and any attached-eddy prediction of
channel-against-Couette N/k or vv/k.

## I24: energy-constrained stochastic linear response (before, standard; 2026-12-13)

Report: [prior_art_reports/I24_stochastic_linear_response.md](prior_art_reports/I24_stochastic_linear_response.md).
The eddy-damped linear operator with white forcing and stresses from the covariance is published for the channel
(N0 for that part). Forcing tied to the eddy dissipation is published with a free amplitude (Gupta et al. 2021), and
energy conservation fixing forcing against dissipation is published for quasigeostrophic jets (DelSole 2001). The
quasi-linear line (Hwang & Eckhardt 2020; Holford, Lee & Hwang 2023, 2024) fixes the forcing by the shear stress, not
by energy. **Known failure of this family:** the streamwise stress is strongly over-predicted and the wall-normal and
spanwise stresses under-predicted (peak u_rms/v_rms 13.9 in the minimal quasi-linear model against 2.67 in DNS). Not
found: one constant across channel and Couette, an energy-closed amplitude in a wall flow, or any
Couette-against-channel normal-stress comparison: **N2**.

**D54 AFTER.** [Independent search](prior_art_reports/D54_after.md), shallow N2 for the comparison. Algebra N1. No BEFORE rating located.

[Review 10](prior_art_reports/review10.md) records D52 and D53 AFTER, I26 BEFORE (all shallow N2) and the outstanding literature checks.

**LRA-T a‴ BEFORE.** [Prior-art report](prior_art_reports/lra_t_a3_before.md).
- The a‴ structure is the Markovianized LRA (Gotoh, Kaneda & Bekki 1988; Kitamura 2020): N1 for isotropic turbulence. The log-layer application is N2 (shallow).
- Consequence for 9.8: in isotropic turbulence, θ from the LRA response integral gives K = 2.47, against 1.72 for exact LRA (Gotoh & Kaneda 1988). So the a‴ closure has its own K_o, and C_s = 0.441/K_o must use it (owed: the a‴ K_o).
- Correction (same day): the 2.47 is the DSTA with the LRA θ, not the MLRA. The MLRA equals the LRA in steady turbulence, so K_o ≈ 1.72, and the 9.6 C_s = 0.256 is consistent with a‴ (see the report's correction).

**LRA-T RMC BEFORE.** [Prior-art report](prior_art_reports/lra_t_rmc_before.md). The realisable operator Markovian memory is published (Bowman, Krommes & Ottaviani 1993), and its multi-field form covers inhomogeneous indices. As the fuller version of the wall-grid scalar memory: N2 (shallow). The full form needs a Θ tensor with n⁶ entries per triad.

**LRA-T 9.17 BEFORE (operator-projected memory).** [Prior-art report](prior_art_reports/lra_t_opmem_before.md). The
Jensen/cumulant bias is standard mathematics, and it was not found named as a closure bias. The tensor response is
published in DIA, QDIA and multi-field RMC. "Exact linear operator × scalar eddy damping" is EDQNM2 (Cambon; Godeferd
2012 eq. 12). The trace projection with lift-up in a log-layer LRA θ was not found. N2, shallow, low confidence. The
Jensen statement alone is N1 at most.


**LRA-T 9.19 BEFORE (two memories, three θ).** [Prior-art report](prior_art_reports/lra_t_twomem_before.md).
Leg-specific triad times are the multiple-rate Markovian closure (MRMC) of Hammett & Bowman 2002 (eqs. 55, 59-69):
- response on one leg and correlation on two;
- the same Θ in the noise of one mode and the damping of another.

This structure is already implicit in the DIA and the RMC. New here: non-exponential, operator-projected memories in an
inhomogeneous wall LRA. N1, medium confidence, shallow.

**Principle jet fix BEFORE (one local rule for walls and jets).** [Prior-art report](prior_art_reports/principle_jet_fix_before.md).
- A single mixing-length ratio l/δ does not serve every free-shear flow (Prandtl, Schlichting, Launder et al. 1973): N0.
- Round against plane jet: Pope 1978's local vortex-stretching invariant, fitted to the round jet: N1.
- Eisfeld 2019: each self-preserving flow has its own constant-anisotropy layer (b_xy and b_xx − b_yy differ by flow);
  he conjectures per-flow calibration is needed. Not proved.
- One constant set across walls and free shear exists only with transport equations (Wilcox 2006 k-ω, with Pope's
  term and cross diffusion). No algebraic closure was found that passes walls, both jets, wake and mixing layer.
- Untried: a transport-free local length that orders plane > round and keeps wake/jet near 1 without moving walls;
  normal-stress anisotropy as the jet lever (the c_n idea of Result 91). N2, medium confidence, standard depth.

**Transported a1 BEFORE (D60: the jet/wake length ratio is carried by a1).** [Prior-art report](prior_art_reports/transported_a1_before.md).
- The identity l_m = a1^{3/2} L_k/(P/ε) is Bradshaw's dissipation length: N0.
- "a1 differs between free flows at P = ε" is published for jets and the mixing layer (Eisfeld 2017-2021): N1. No plane-wake a1 was found.
- Transporting v² or a1 is a known model class (v2-f, Reynolds-stress models): N0. Measured round-jet data (higher v²/k, lower a1) contradict a v²-based remedy.
- Overall N2, medium confidence, shallow search.

**Transported-scale hybrid BEFORE (D62).** [Prior-art report](prior_art_reports/transported_scale_hybrid_before.md).
- The parts are published: two-layer models, the BSL/SST blend, the k-kL length cap, and S-A's wall-distance destruction.
- Yoder et al. 2013 Table 2: S-A gets the wake right and misses the jets (plane 0.157, round 0.248), with one constant set. This is the published precedent for an advected one-equation scale (N0 for that sub-statement).
- No hybrid found that keeps an algebraic length bit-identical in every parallel wall flow. N2, low confidence, shallow search.

**LRA-T operator triad with checked realisability BEFORE (DERIV_LRA_T 9.21-9.22).** [Prior-art report](prior_art_reports/lra_t_optriad_checked_before.md).
- Quasi-Lagrangian closures are not guaranteed realisable (Frederiksen, Kitsios & O'Kane 2024, p. 19). No proof either way was found for the stationary LRA.
- Checking realisability rather than constructing it is published practice: EDQNM with waves, the MIC variants (N1). Known failures: quasi-normal (Ogura 1963), EDQNM with waves.
- A realisable auxiliary-OU embedding of a matrix memory exists outside turbulence (Ceriotti et al. 2010). This is option 2, N2.
- Overall N2, medium confidence, shallow search.

**The Principle AFTER Result 115 (2026-12-15).** [Prior-art report](prior_art_reports/principle_after_r115.md).
- Not found published as a whole. Each factor has a counterpart: van Driest damping; Cebeci–Smith stress-scaled damping;
  Galbraith, Sjolander & Head 1977 ℓ = κyD√(τ/τ_w) (secondary source only); Xu & Xu 2026 stress-ratio power with
  per-flow constants; Mellor–Yamada 1982 harmonic two-surface length, but as a wall-proximity function inside a q²l
  transport model; Rudy & Bushnell 1973 velocity-level edge widths with separate planar/axisymmetric constants.
- Not found: the harmonic two-surface distance used directly as the algebraic length with turbulent edges as surfaces;
  the laminar-forcing stress as τ; the (r/R)^q axis factor; one algebraic constant set scored across walls, boundary
  layers and free shear. N2, medium confidence, standard depth (unchanged from the R61 AFTER rating).
- Open: Galbraith 1977, Johnson & King 1985, Pirozzoli 2014, Wolfshtein 1970 primaries not read.


### D70 history variable: Johnson–King and lag models (BEFORE, ad04f18, 2026-12-15)
Report: [d70_history_lag_jk_before.md](prior_art_reports/d70_history_lag_jk_before.md). A history state variable in an
algebraic stress-length rule for APG is **N1** (Johnson & King 1985; Shang–Hankey relaxation). The published lags
(JK, Shang–Hankey, SST limiter) all lower the stress on a rising APG, the inferred sign being lower early-ramp C_f, the
same direction as the D69 deficit; no published history variable raising C_f at APG onset was found (medium-low
confidence). The sign-matched variant is N2 (β̄ of Vinuesa 2017 is a correlation). Schlatter et al. 2018 report β
constant only for x 500–2300 (b1), x ≳ 1000 (b2), and about 6.5 δ99 to forget the initial development: published
support for rival Z0 (early-ramp LES out of equilibrium). Coleman, Rumsey & Spalart 2018 §4: eight RANS models give
C_f low ahead of APG separation and in their low-Re ZPG entry.

### D72 APG inner length (BEFORE, 22aedab, 2026-12-16)
Report: [d72_apg_inner_length_before.md](prior_art_reports/d72_apg_inner_length_before.md). **N1**, medium confidence,
shallow: Bi 2026 (arXiv:2604.26225) already uses ℓ_m = κy√τ⁺ with τ⁺ ≈ 1 + αp⁺y⁺ held to the log region, with exact ZPG
reduction; the premise is Galbraith, Sjolander & Head 1977. D72 differs in a fixed 0.15 δ99 cut-off (Bi's shrinks as
0.15β_c/β at large β), α = 1 from the model's own balance, and the freeze into the harmonic edge cap (N2 for that
combination). Known failure that bears on A72.2: the log-region extent shrinks as the APG grows (Huang & Bradshaw 1995,
Knopp et al. 2021, Bi eq. 17). No published test of such a length on Rkein 2023 or Coleman 2018 was found.

**D73 APG outer-layer excess (AFTER, 2026-12-16, N1, medium, shallow;
[report](prior_art_reports/d73_outer_length_after.md)).** Bi 2026 (arXiv:2604.26225) uses the same frozen-stress
integral (eq. 5) and tabulates the measured wake l_m/δ against β: it falls from about 0.09–0.10 at β≈0 to about 0.074
at β ≥ 2, so a ZPG-calibrated outer length is too long under APG and D73's sign follows. Coleman, Rumsey & Spalart 2018
froze DNS stresses (near-perfect C_f) and DNS ν_t (poor) on Case C. History effects on the outer layer at matched β are
published for statistics (Schlatter et al. 2018; Gungor, Gungor & Maciel 2025; Mahajan et al. 2026) but no
mixing-length test separating local outer length (R1) from history (R4) was found (N2 for that part). Candidate
held-out data with stresses: Kitsios β=1/39, Pozuelo 2022, Lee & Sung, Skåre & Krogstad 1994, Spalart & Watmuff 1993,
Coleman Case E.

**APG outer length from the momentum balance (BEFORE, 2026-12-16, N1, medium, shallow;
[report](prior_art_reports/apg_outer_length_before.md)).** Mellor's 1966 effective-viscosity hypothesis (read in
Herring & Mellor 1968, eq. 11a) is nu_e = min(kappa y sqrt(tau), 0.016 U_e delta*) with ZPG constants only and no beta
function, applied to equilibrium layers over -0.5 < beta < infinity; as a mixing length it is l = min(kappa y,
K U_e delta*/sqrt(tau)). Bi, Chen & She 2023 fit lambda_12(beta); Sekimoto et al. 2019 give a momentum-balance velocity
scale and shear thickness but no closure. A total-stress-shape or Zagarola-Smits outer closure without a fitted beta
was not found (N2 for those parts). No test of the Mellor form on Coleman 2018, Rkein or Gungor/Maciel was found.
requirements.md rules out a geometric outer length in pressure gradient (D40, D41); integral thicknesses are for the
judge to place.

**Principle after the Sun 2023 re-check (AFTER, 2026-12-16, N2, medium, standard;
[report](prior_art_reports/principle_after_sun_recheck.md)).** Sun 2023 (read in full) uses l = kappa y (1 - y/2h) with
two-wall van Driest damping for the channel, which equals kappa d1 d2/(d1+d2) there: the wall harmonic form is N0 in
form (N1 with constants), traced to the diagonal of the Pomeau & Le Berre 2021 Dirichlet kernel. Pomeau & Le Berre's
mixing-layer paper (PRF 2021) uses a nonlocal free-space vorticity kernel with no edge distance; Labarre et al. 2025
solve a PDE for the length with solid boundaries only and re-tune constants between channel and pipe. Turbulent edges
as surfaces (N3, low-medium), (r/R)^q (N3, low), laminar-forcing tau^p (N2) and one constant set across families (N2)
were not found. Whole rule unchanged at N2.

**Principle, component novelty audit (AFTER, 2026-12-16, N2, medium, deep;
[report](prior_art_reports/novelty_audit_principle.md)).** Audited against the code, not the one-line statement. In
channels and pipes the scored length is kappa D y tau^p (r/R)^q; the two-wall harmonic distance is not used there (the
Sun 2023 precedent bears on the harmonic form only). Published: the harmonic two-surface length (Lenderink & Holtslag
2004, eqs. 6-8; Sun 2023), the BL edge as a surface (Lenderink & Holtslag 2004 capping inversion, N1), sqrt(tau) in the
damping (Rotta via Julien, Kays & Moffat 1969, N0), the stress-ratio power on the length (Galbraith 1977; Xu & Xu 2026,
N1), the edge as a multiple of a velocity-level width (Rudy & Bushnell 1973, N1) and an inner length capped by an outer
one (N1). Not found: free-shear edges as harmonic surfaces with the wall kappa (N3, unconfirmed, needs a second model
family) and one algebraic constant set across walls, BLs and free shear (N2). The (r/R)^q factor is PENDING on three
papers requested from the owner.

**D77 (after) and marginal stability sets the coefficients (before), 2026-12-16**
([report](prior_art_reports/d77_after_and_marginal_stability_before.md)). D77, N2 (shallow): centreline regularity
(She, Chen & Hussain 2017) and p = 1/2 from an exact log law (Bi 2026) are published (N0), as are statements that
kappa is not derivable; not found: the sweep of conditions inside one form, W(p) as a harmonic number, the edge-branch
far wake and c > 1. Marginal stability as the source of the coefficients, N1 (shallow): Malkus 1956 claims kappa with
no empirical parameter but an intercept that is too small; Reynolds & Tiederman 1967 and Kashyap et al. 2024 find the
mean profile stable under every one-point closure; Sen & Veeravalli (2000, 2007) are cited as making marginality work
with an anisotropic eddy viscosity (not obtained). Papers needed are listed in the report and asked of the owner.

**D78 (after), 2026-12-16** ([report](prior_art_reports/d78_after.md)). N2 (standard depth, 3 sources read in full).
That B is invisible to log-layer conditions is the classical overlap argument in another form (N1). That modal
neutrality lands far from the measured kappa is Reynolds & Tiederman 1967 for the molecular operator (N1); Malkus 1956
already reported an extremum B that is too small. Re_c = 0 for the parallel mixing layer is Betchov & Szewczyk 1963.
Not found: kappa from eddy-viscosity energy neutrality (0.624/0.564) and energy statements for parallel free layers;
Bhattacharya et al. 2006 argue a non-zero critical Re for the 2-D spreading layer (a tension, not a conflict). Sen &
Veeravalli's anisotropic operator carries a coefficient matched to data and gives unstable wall modes, not a derived
kappa, so it is not a zero-fitted-constant counterexample. Nearest works not read in full (Malkus 1956, Reynolds &
Tiederman 1967, Joseph 1976, Lessen 1978) could lower the rating; they are asked of the owner.

**D79 (before) and the charter-3 kill test, 2026-12-16** ([report](prior_art_reports/d79_before_and_charter3_kill_test.md)).
D79, N2 (standard, medium confidence): fixing two-equation constants by decay, homogeneous shear and the log layer is
the textbook route; RNG k-epsilon (Yakhot et al. 1992) took its constants from theory and set its last one by
kappa = 0.4, and was never tested on channel drag; Baumert (2009) notes that Wilcox's decay ratio is the theoretical
6/5 and gives a parameter-free k-omega-like closure with kappa 0.399; Rubinstein (2011) warns that homogeneous-shear
coefficients differ from those of other flow classes. Not found: shear constants from a constant-free EDQNM in k-omega.
Charter 3, N0: Bae et al. (2019) is the method itself; no constant is fitted, but the test-filter shape alone moves the
error from 2.5% to 32%, and the reported mean-velocity error is 2-6% for Re_tau below 8000 and about 15% at 20 000.
By the scout's frozen rule (error above 1.5% kills it for the bar) charter 3 is KILLED on accuracy, not on tuning.

**The smooth-wall intercept B with no fitted and no measured number (BEFORE, 2026-12-16; [report](prior_art_reports/wall_offset_before.md)).** N2, medium confidence, standard depth, 3 sources read in full. No source found derives B without a fitted or measured number; every attempt that sets the inner layer from theory alone misses (Malkus too small; Gioia et al. 2010 give B = (ln 4κ − 1)/κ, which is D78's closed form (e), so that sub-item is published; unrestricted RNL gives B 11 to 14 with κ 0.71 to 0.77). The exact near-wall limits are published (Wilcox 1992: k ~ y² needs β*/β → 1/3; Speziale, Abid & Anderson 1992: the exact viscous cross-diffusion term), and both then fit a damping number to B. Baumert's papers contain no smooth-wall or viscous treatment. Untried, as far as found: a closure whose near-wall coefficients are all exact limits, solved for B. Papers that would change the rating are listed in the report (Wilcox 1988 and the 2006 book ch. 4, Kalitzin et al. 2005, Durbin 1991, Malkus 1956).

**D80, core mixing in Couette against channel (BEFORE, 2026-12-16; [report](prior_art_reports/core_mixing_before.md)).** N2, low confidence, shallow (1 source read in full). Couette has production in its core and large-scale rolls carrying up to half of −uv near the centre (Lee & Moser 2018); standard k-ε, k-ω and SST under-predict Couette Cf by 6 to 8% with the centre slope about twice the DNS value (Sherikar & Disimile 2020, read); resolving the rolls in steady RANS with a fitted nonlinear stress (QCR) restores Couette Cf (Spalart, Garbaruk & Strelets 2014, abstract). Exact eddy-viscosity kernels from forced Navier-Stokes (macroscopic forcing method) exist for the channel only; none for Couette. No constant-free closure tested on both families was found.

**D81, resolved Couette rolls from a derived anisotropy (BEFORE, 2026-12-16; [report](prior_art_reports/couette_rolls_before.md)).** N2, medium confidence, standard depth, 3 read in full. Steady streamwise-invariant RANS sustains Couette rolls only with the fitted QCR term; linear eddy viscosity and an EARSM damp them (Spalart, Garbaruk & Strelets 2014, abstract). The rolls carry up to half of the core momentum transfer, and the result depends strongly on the spanwise period, chosen (Coleman, Garbaruk & Spalart 2014, read). Exact small-time rapid-distortion expansions give rational coefficients for the quadratic tensor terms, with one time scale left open (Piquet 2005, read). TSDIA and the Speziale nonlinear k-ε use fitted constants; an RNG quadratic model claims no adjustable constants and was tested on a duct only (Rubinstein & Barton 1990; Barton 2000, abstracts). No published Couette roll solve with derived coefficients, no channel run of a roll-resolving model, and no derived spanwise period were found.

**Baumert π-only closure, premise check under the owner's published-theory ruling (BEFORE, 2026-12-16; [report](prior_art_reports/baumert_premises_before.md)).** N2 for the combination (RDT series hosted in the π-closure), low confidence, standard depth, 3 read in full; the closure's own numbers are N0. Every π-number rests on ζ = 1, which Baumert sets by a geometric interpretation (a vorticon "fully compressed into a square") with no equation behind it. α = ½ rests on Tennekes' hypothesis, and β = β* on binary annihilation with decay as t⁻¹, which measured decay exponents contradict (Kantha 2004 §9.2). σ = σ* = 1 assumes equal particle diffusivities. ν_t = K/(πΩ) uses the 1-D Einstein form, a selected branch. No independent wall-flow test or critique was found. An untuned homogeneous-shear and decay DNS gives a route to β*, α and β/β* in principle. Consequence for the ruling: condition 2 (no other way) is not met, and ζ = 1 is not a theory output. The numbers stay labelled chosen; the closure may host screen-grade tests but cannot carry a "taken from published theory" claim.

**D81 follow-on: time-accurate (URANS) rolls in Couette and channel, shear-driven Couette walls (BEFORE, 2026-12-17; [report](prior_art_reports/d81_urans_before.md)).** N2, medium confidence, shallow (1 read in full: Rawat et al. 2015).
- Steady 2D-3C RANS Couette rolls are published, with QCR only. An EARSM fails to make them (Spalart, Garbaruk & Strelets 2014).
- Time-accurate RANS that resolves roll cells is published for Rayleigh–Bénard convection (Kenjereš & Hanjalić 1999, T-RANS with an algebraic closure).
- Over-damped LES sustains Couette large-scale motions at λ_z ≈ 4–5h (Rawat et al. 2015). Streamwise-uniform rolls cannot self-sustain in Navier–Stokes (Waleffe 1995), so a 2D-3C roll must be carried by the closure's anisotropy.
- Artefacts to design against:
  - the box period changes Cf;
  - several states exist, so the result depends on the seed;
  - unforced URANS tends to relax to the steady state (Israel 2022).
- A fixed-stress Couette drive is a reparametrisation (N1).
- Not found: a time-accurate RANS of Couette or channel rolls with a derived nonlinear stress; a smooth-channel roll test.

**Charter 3 (scout 12-18), componentwise-lossless robust marginality (BEFORE, 2026-12-18).** N2, medium confidence, shallow (2 read in full). The QC framework is published with a total lossless constraint on laminar bases (Kalur, Seiler & Hemati 2021: recovers the WKH Re_c), as are componentwise gain or sector structure (Liu & Gayme 2020, 2021; Wei & Liu 2025) and structured I/O on a turbulent mean with the molecular viscosity in the disturbance operator (Mushtaq, Luhar & Hemati 2023). Per-component multipliers resemble component-weighted energy functions (our reading): x-independent perturbations are then stable at every Re (Falsaperla, Giacobbe & Mulone 2019), so k_x = 0 may give no threshold. No general 3-D improvement on the energy method was found (Fuentes et al. 2022); in upper-bound theory, an extra poloidal power constraint left Busse's bound unchanged at leading order (Kerswell & Soward 1996). Not found: any such criterion with an eddy viscosity, or κ or a spreading rate obtained from one. Full report: `prior_art_reports/charter3_robust_marginality_before.md`.

**F-a, κ not fixed by exact limits in constant-coefficient one-point closures (BEFORE, 2026-12-18).** N2, low-medium confidence, shallow (1 read in full: Yakhot et al. ICASE 91-65; partial: Speziale 1991, Oberlack 1996 CTR).
- **Published:** the κ-coefficient identities (N0); constants set from experiment (Speziale 1991); invariance leaves the log slope free (Oberlack 1996/2001); "no fundamental basis" for κ (Farrell et al. 2016).
- **RNG:** Y-O 1986 obtains κ 0.372 with no fitted number from approximate premises (random-force correspondence, ε-expansion at ε = 4). It is the log-layer identity with constants from spectral theory. Y-O 1992 calibrates β to κ = 0.4.
- **Scope:** the claim holds only if "exact limits" excludes approximate spectral theories and chosen premises (RNG, Baumert).
- **Not found:** a class proof against the listed limits.
Full report: `prior_art_reports/d84_kappa_impossibility_before.md`.

### Principle free-shear edge reference (BEFORE, 2026-12-18, N2)
- **Published:** a width tied to an inner velocity level instead of the edge (Rudy & Bushnell 1973), which still needs one constant per class (0.07 planar, 0.05 axisymmetric); one half-width constant fails (Harsha, second-hand); length/width is not universal (Cafiero et al. 2018); edge free-stream sensitivity is the k-ω lever (Menter 1992, Kok 2000, Wilcox 2008).
- **Committed arithmetic:** needed edges in half-widths: plane jet 1.38-1.45, round jet 2.04-2.22, wake 1.56-2.75, so one c × y½ needs disjoint c for the two jets.
- **Untried:** an integral (momentum or vorticity thickness) or stress-profile width as the reference, scored on both jets, wake and mixing layer with one constant.
Full report: `prior_art_reports/principle_edge_reference_before.md`.

### Principle as a 2-D/3-D tensor closure, D85 part A (BEFORE, 2026-12-18, N2)
- **Published:** replacing an algebraic closure's profile inputs (δ, δ*, U_e) by field quantities for 2-D/3-D separated flow is Baldwin & Lomax (1978); local total stress in the van Driest damping is Visbal & Knight (1984); a harmonic multi-wall distance is Launder, Reece & Rodi (1975) and Tucker et al. (2004), who also give wall distance from PDEs; separated-flow lag is Johnson & King (1985).
- **Known failures:** the F_max search becomes ambiguous in separation; recovery after reattachment fails; constants are refitted per flow class (Sakowski et al. 1992).
- **Untried, as far as found:** the Principle's own factors (stress-ratio power, turbulent edges as harmonic surfaces with the wall κ, (r/R)^q) written pointwise; a threshold-free local edge criterion (D39's open premise); one frozen constant set across walls, free shear and separated rows. The edge reference is the hardest open part.
- **What the rating means:** the field-quantity generalisation itself is N0 (Baldwin–Lomax) and must be cited as such; only the Principle-specific factors and the single frozen set are ours.
Full report: `prior_art_reports/principle_2d_tensor_form_before.md`.

## Label-free edge: lobe-end anchor and quiescence stream detector (BEFORE, 2026-12-18; inventor report ideas/inventor/2026-12-18_label_free_edge.md)

- **Published:** the organising idea of the lobe-end anchor is Bradshaw's interaction hypothesis (Morel, Torda & Bradshaw 1973; Bradshaw, Dean & McEligot 1973): the boundary layer and the mixing layer are the simple one-signed layers, jets, wakes and wall jets are two simple layers joined at the velocity extremum, with one L/delta = 0.09 across mixing layers and jets/wakes. A 1%-of-max stress edge is Wei & Knopp (2023); a parameter-free inviscid-region detector for internal and external flows is Griffin, Fu & Moin (2021).
- **Known failures:** the interaction is stronger in free flows than in ducts; Baldwin-Lomax F_max has multiple peaks and is ambiguous in and after separation (Sakowski et al. 1992); every threshold edge is arbitrary and sensitive to free-stream turbulence and noisy tails (Griffin 2021; Lozier et al. 2025); vorticity-integral edges fail in channels and pipes.
- **Untried, as far as found (shallow search):** the lobe end as the anchor of a c-stretched 1%-velocity edge with one c across wall layers, jets, wakes and mixing layers; the stress-gradient term as a stream/axis discriminator; either applied to a step under a top wall.
- **Ratings:** lobe-end anchor N1 (medium confidence; cite Morel, Torda & Bradshaw 1973 as its source); quiescence detector N2 (low confidence).
Full report: `prior_art_reports/edge_lobe_anchor_before.md`.

## I27 self-excited young layer (BEFORE, 2026-12-19; charter ideas/scout_2026-12-19.md)

- **Published (parts):** carried coherent energy with eigenfunction stress and a sink to fine-grained turbulence is the Liu-Merkine energy-integral method (1976-1989; convective, free shear); eigenmode stress fed back to the mean is Mantič-Lugo et al. 2014 (laminar); stability of turbulent separated mean flows with an eddy viscosity is published as global analysis (Kitsios 2011; Klopsch 2026; Rukes 2016); a stability-derived source in RANS exists for convective transition only (SA-AI 2026).
- **Thresholds:** Huerre & Monkewitz 1985 R > 1.315 (13.6% counterflow) verified; bubble thresholds 15-20% (Alam & Sandham 2000; Rist & Maucher 2002), Hammond & Redekopp about 30% (the charter's 15-20% attribution is wrong); Avanci et al. 2019: peak-backflow criteria generally invalid, inflection point inside the recirculation decides (as low as 10%).
- **Known failures:** linear theory on turbulent means gets shapes not amplitudes; results depend on the eddy viscosity (Rukes 2016); spurious modes from eddy-viscosity modelling (Klopsch 2026); a local pinch point is not the global-mode criterion.
- **Untried, as far as found (shallow):** an ω₀ᵢ-gated coherent-energy source in RANS for turbulent separation; an absolute/convective classification of measured turbulent bubbles across sharp, thin and smooth flows.
- **Ratings:** I27 N2 (medium confidence); carried coherent energy with eigenfunction stress N1; bubble classification N2.
Full report: `prior_art_reports/I27_self_excited_young_layer_before.md`.

## Separated-layer growth set by young-layer turbulence (AFTER, 2026-12-19; inventor reports ideas/inventor/2026-12-19_separated_growth_rate*.md)

- **Published:** algebraic mean-flow models fail in separated flow and the stress must be carried (Bradshaw, Ferriss & Atwell 1967; Johnson & King 1985; Simpson 1996); RANS under-predicts the separated-layer stress on smooth bodies so bubbles run long (Rumsey 2009; Simmons 2024 citing Rumsey); in flat-plate TSBs the models are over-viscous (Coleman, Rumsey & Spalart 2018: bubbles ~3Y vs 1.85Y DNS; frozen DNS stresses fix C_f, a frozen scalar ν_t does not).
- **Possible conflicts (different measures, unresolved):** Wu, Meneveau & Mittal 2020 find TSB δ_ω growth equal to plane layers (C_δω 0.16); Simmons 2024 find smooth-ramp growth comparable to canonical free shear layers.
- **Untried, as far as found (shallow):** one growth statistic across sharp, smooth-deep and thin-TSB separations; ten mean-flow forms falsified against it; young-layer −uv/ΔU² ordering growth and shown not inherited.
- **Ratings:** whole item N2 (medium confidence); the implication "a turbulence quantity must be carried" N1 (Johnson & King; Simpson), not ours; the three-tier direction N1 in its parts.
Full report: `prior_art_reports/separated_growth_young_layer_after.md`.

## Separated shear layer: detachment-origin growth bound (BEFORE, 2026-12-18; inventor report ideas/inventor/2026-12-18_separated_shear_layer.md, candidate C2)

- **Published:** the separated layer as a mixing layer starting at the separation point is the Chapman-Korst base-flow model (1958); linear growth with an offset from the incoming layer is Stella, Mazellier & Kourta (2018, eq. 4.3); an algebraic length set by the step geometry is Kwon (1983, abstract only); freezing the outer length through separation is Visbal & Knight (1984); the step's layer resembles a plane mixing layer over the first half of the bubble (Simpson 1996).
- **Known failures:** zero wall shear is too narrow a separation criterion in 3-D (open separation; Simpson 1996); the smooth-wall separation point is unsteady over twice the mean extent (Simmons et al. 2024); algebraic models fail on separating flow without lag (Simpson 1996); published fixes raise the eddy viscosity in the bubble, C2 only lowers it.
- **Untried, as far as found (shallow search):** the cap at the closure's own derived mixing-layer slope with the temporal-to-spatial ΔU/U_c mapping; gating by wall-shear topology inside an algebraic closure; a quantitative sharp-versus-smooth growth ratio (possible conflict with Simmons et al. 2024, not checked).
- **Ratings:** C2 N2 (medium confidence); its parts (mixing layer from the separation point, linear growth with offset, step l/δ_h at the plane value) N1.
Full report: `prior_art_reports/detachment_origin_bound_before.md`.


## 3-D stress-strain misalignment plus the free-shear branch, one extension of the Principle (BEFORE, 2026-12-20)

- **Item:** one extension that (a) lets the stress point away from the strain in 3-D mean flows (duct secondary flow, skewed layers), (b) improves the free-shear edge branch, (c) leaves parallel wall flows bit-identical.
- **Known:** non-linear and algebraic-stress models give duct secondary flow (Speziale 1982, 1987; QCR, Spalart 2000; Gatski & Speziale 1993; Wallin & Johansson 2000). A pure quadratic term adds only normal stresses in parallel shear, so (c) holds almost by construction for it; EARSM and cubic forms change the effective C_mu. 3-D boundary-layer direction lag (Rotta 1979) added little to Johnson-King in one evaluation (DTIC ADA229495).
- **Untried, as far as found (shallow search, nothing read in full, constants from memory):** a length-based rule with a stress-direction term tied to the same length that also fixes free shear.
- **Ratings:** N2, low confidence. Moves to N1 if one frozen EARSM set already gives duct and jets/wakes with the channel unchanged (Wallin & Johansson 2000, Pettersson Reif 1999 to be read in full).
Full report: `prior_art_reports/2026-12-20_3d_misalignment_freeshear_BEFORE.md`.

## Carried or algebraic Reynolds stresses for the whole 1-D set (BEFORE, 2026-12-22) — [full report](prior_art_reports/stress_closure_1d.md)

- Adopting such a closure is N0 (Launder, Reece & Rodi 1975; Wallin & Johansson 2000; Manceau & Hanjalic 2002). Deriving one
  with fewer constants that covers the set is N2 as an aim; no form exists yet.
- No single frozen published closure was found tested on most of these flows together.
- Published misses: Reynolds-stress models relaminarise the rotating channel and pipe too early; one set does not give both
  jets; plane Couette drag is attributed (as a conjecture) to large streamwise rolls that a 1-D mean closure cannot contain.
- Rotating pipe: the swirl profile needs a v'w' that is not proportional to d(W/r)/dr, which a linear eddy viscosity cannot give.
