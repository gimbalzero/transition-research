# Literature leads: neg_initial_conditions (2026-12-11, at d86fbba)

**Status: shallow search, leads only.** Produced by a fast, cheaper agent in about a minute; no paper was read in full and most numbers are from memory or search snippets. Nothing here may be cited as what a paper says until the paper has been read. The papers it names are not yet in the register for that reason.

**Prior-art report: "free-shear spreading rates depend on initial conditions; bands are wide; a single self-similar state may not exist" (Result 64, row 6 of the backlog table)**

Reading status: no paper was read in full. The searches returned abstracts and snippets only. The Bell and Mehta PDF returned HTTP 401. Every number below is from memory (unverified) unless it says otherwise.

**Already known?**
Yes, and at length. It is a standard result.
- George (1989), "The self-preservation of turbulent flows and its relation to initial conditions and coherent structures", in *Advances in Turbulence*. Unverified: its content, from memory. The argument is that the equations admit many self-similar solutions, each tied to its upstream conditions. It says the asymptotic state need not be universal and that the spreading rate need not be a constant of the flow.
- Wygnanski, Champagne & Marasli (1986), JFM 168, 31–71, small-deficit plane wakes. Verified from the abstract only: the study asked whether the self-preserving states are universal. Unverified: the wakes were self-similar in mean flow but with body-dependent growth, and weak forcing changed the growth.
- Bell & Mehta (1990), AIAA J. 28(12), mixing layer at velocity ratio 0.6. Verified from abstract and snippet: tripped and untripped initial boundary layers gave about a 20% difference in growth rate. The untripped layer grew faster, attributed to streamwise vortices. The snippet also says initial-condition effects persist far downstream.
- Others, all unverified: Dimotakis (1986, AIAA J.) on mixing-layer spread and Reynolds-number and initial-condition effects. Brown & Roshko (1974) gave the density-ratio and velocity-ratio dependence. Oster & Wygnanski (1982, JFM 123) showed forcing changes the spread. Hussain and Zedan (1978) studied initial-condition effects on jets. Hussein, Capp & George (1994, JFM 258) is the round-jet benchmark, and it is already in the repository.

**In what form (as published, unverified)**
- Mixing layer: δ'_ω = C_δ·λ with λ = (U1−U2)/(U1+U2). C_δ is about 0.17–0.18 (Brown & Roshko, Dimotakis). The literature scatter is about 0.14–0.22 (±20–30%). Bell & Mehta's 20% difference is the verified part. The spread is largest for low-Re or transitional starts.
- Plane jet: half-width slope about 0.100–0.115 (Gutmark & Wygnanski ≈ 0.100–0.110). The scatter is about ±10%.
- Round jet: half-width slope about 0.086–0.102. Hussein et al. give about 0.094. Older hot-wire data give 0.10–0.11, which Hussein et al. attributed to measurement error and to momentum-conservation violations. This is a scatter caused by method.
- Plane wake: the width grows as x^(1/2) with a prefactor that depends on the body. Wygnanski et al. gave a prefactor spread of tens of percent. Unverified: the often-quoted b/θ ≈ 0.3 versus the unforced value.
- Round wake: the self-similar state has a different exponent from the classical one. Unverified: this is the George/Johansson wake claim.

The spreads above are indicative only. For band edges, use the per-flow tables in `free_shear_bands.md` or the data READMEs, not these numbers.

**Known failures and criticisms (unverified)**
- Hussein et al. (1994) and Panchapakesan & Lumley (1993) show that older round-jet spreads were partly measurement artefacts, so the scatter is not all physical.
- Pope (2000, §5) presents the plane jet, round jet and mixing layer as having universal self-similar mean profiles, with spreading rates carrying a few-percent to 20% scatter.
- Mixing-layer scatter shrinks when Re_θ exceeds about 10^3 and the starting layers are turbulent. The Brown–Roshko "transition" is Re-dependent. Rogers & Moser (1994) found a DNS spread near 0.18–0.20 whose dependence on the starting condition is real.

**Counter-view: asymptotic universality reached slowly**
Unverified. Townsend, Tennekes & Lumley and Pope take the self-similar profile as the asymptote. Bradshaw (1966) argued that mixing-layer scatter reflects short, still-developing records. Ghosal and others did DNS work on temporal layers with long relaxation. Recent temporal-layer and wake DNS show the spreading rate settling to a state set by the initial conditions rather than a universal value. I could not confirm which, so treat it as unresolved.

**What this implies for a band**
These are the sources' implications, not a ranking.
- A band cannot be narrower than the initial-condition spread among comparable, well-documented experiments.
- Mixing layer: ±20% at a fixed velocity ratio is a direct published figure.
- Jets: ±10% is reasonable. Quote Hussein as the momentum-conserving anchor.
- Wakes: a band wider than ±20% is defensible.
- If the bands are not defined per start condition, the data cannot discriminate rules finer than that width.

**Untried**
I could not find a source that fixes the band using a stated initial-condition parameter such as θ0/δ or the shape factor. Confidence is moderate (about 60%), from search limits.

**Sources**
- Bell & Mehta (1990), AIAA J. 28(12): https://cfd.spbstu.ru/agarbaruk/doc/1990_Bell-Mehta_Development-of-a-two-stream-mixing-layer-from-tripped-and-untripped-boundary-layers.pdf (this is a third-party copy whose lawfulness is unclear; NTRS 19930048065 and https://ui.adsabs.harvard.edu/abs/1990aiaa.meetQQ...B/abstract are alternatives)
- Wygnanski et al. (1986): https://www.cambridge.org/core/product/identifier/S0022112086000289/type/journal_article

**papers.md register lines**
| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| BellMehta1990 | Bell, J. H. & Mehta, R. D. (1990). Development of a two-stream mixing layer from tripped and untripped boundary layers. AIAA J. 28(12), 2034–2042 (AIAA Paper 90-0505). | https://ui.adsabs.harvard.edu/abs/1990aiaa.meetQQ...B/abstract | prior art: about 20% growth-rate difference tripped vs untripped (abstract only) | ? |
| WygnanskiChampagneMarasli1986 | Wygnanski, I., Champagne, F. & Marasli, B. (1986). On the large-scale structures in two-dimensional, small-deficit, turbulent wakes. J. Fluid Mech. 168, 31–71. | https://www.cambridge.org/core/product/identifier/S0022112086000289/type/journal_article | prior art: universality of self-preserving wakes (abstract only) | ? |
| George1989 | George, W. K. (1989). The self-preservation of turbulent flows and its relation to initial conditions and coherent structures. In *Advances in Turbulence*, Hemisphere, 39–73. | doi? | prior art: non-universal self-similar states (unverified, not read) | ? |
| DimotakisBrown1986 | Dimotakis, P. E. (1986). Two-dimensional shear-layer entrainment. AIAA J. 24, 1791–1796. | doi? | prior art: mixing-layer spread scatter (unverified, not read) | ? |
| OsterWygnanski1982 | Oster, D. & Wygnanski, I. (1982). The forced mixing layer between parallel streams. J. Fluid Mech. 123, 91–130. | doi? | prior art: forcing changes spread (unverified, not read) | ? |
