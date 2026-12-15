# Prior-art report: one local rule that fixes the Principle's jet spreading rates without losing its wall rows

Stage BEFORE, main at 1d4edc8, 2026-12-15. Stored verbatim (prior-art agent).

I did not repeat what is already stored in `prior_art_reports/round_plane_class_statement.md`, `wildcard_wake_jet_bound.md`, `extra_strain_sensitivity.md`, `neg_plane_round_jet.md` and `neg_wake_eddy_viscosity.md`.

The Principle's free-shear branch (`sigma.py` around l.1227: ν_t = Λ²|f′| with Λ set by c × the 1% edge) is Prandtl's mixing length l = λδ.

**Already known?**
- **A single λ does not serve every free-shear flow.** This has been known since Prandtl, Schlichting and Launder et al. 1973 (stored). Published values:
  - Schlichting: wake β = 0.207 and jet boundary 0.068.
  - Launder 1973: 0.125 for plane flows and 0.11 for axisymmetric ones, on y_G.
  - A Georgia Tech course page: l_m = 0.180b (far wake), 0.080b (plane jet), 0.071b (mixing layer).
  - Wilcox's book table (plane jet 0.098, round jet 0.080) is unverified.
- **The named anomaly** is Pope 1978 (read in full). The standard k-ε gives 0.125 for the round jet against 0.086 measured. Pope's fix is a local invariant term, C_ε3·χ with χ = ω_ij ω_jk s_ki (k/ε-scaled) and C_ε3 = 0.79, fitted to the round jet. It is zero in planar flows. Pope rejects the centreline-based fixes (Launder et al., McGuirk & Rodi, Morse) as "action at a distance". He says that retuning C_ε1 to 1.6 abandons "any notion of generality".
- **The physical reason is published.** Eisfeld 2019 (read in full) shows that every self-preserving boundary-layer-type flow has a layer of constant anisotropy. The values in that layer differ by flow:
  - b_xy: boundary layer −0.150, plane jet 0.146, round jet 0.131, mixing layer 0.164–0.173.
  - b_xx − b_yy: 0.222 in the boundary layer against 0.393 in the plane jet.
  - Eddy-viscosity models force the principal axes to 45°.
  - He conjectures that the round/plane anomaly needs "an automatic classification of the flow situation and a tailored calibration of the model coefficients for each respective type of flow". That is the opposite of the project's no-switch goal, but it is stated as a conjecture, not proved.

**Q2: one constant set across all the flows**
- **Wilcox 2006/2008 k-ω** (W08 Table 1, already in `baseline_verification.md`): far wake 0.326, plane jet 0.108, round jet 0.094, radial jet 0.099, mixing layer 0.096, against a measured 0.103–0.120. The mixing layer is just outside Wilcox's own band.
  - Price: two transport equations, cross diffusion (σ_do = 1/8), a stress limiter (7/8), Pope's f_β (χ_ω) for the round jet, and the limit of vanishing free-stream k and ω.
  - Walls: attached boundary layers. Couette is not shown.
- **Shih, Chen & Lumley 1991, NASA TM-104369 (read in full):** a realizable Reynolds-stress model whose ε equation carries a Pope-type ψ_cor. With unchanged constants it gives mixing layer 0.13, plane jet 0.11 and round jet 0.09. The wake agreed "reasonably", with no number given. No wall flow was run.
- **Realizable k-ε** (Shih 1994, stored): mixing layer 0.151, plane jet 0.105, round jet 0.094. No wake was run.
- **Cho & Chung 1992, JFM 237 (abstract only):** k-ε plus an intermittency equation. Claims improved rates for the plane jet, round jet, far wake and mixing layer. Walls not tested; constants not seen.
- I found no algebraic (no transport equation) closure with one constant set that is published to pass walls, both jets, the far wake and the mixing layer.

**Q3: tried and failed**
- Centreline dU/dx corrections are non-local.
- Retuning C_ε1 gives up generality.
- Pope's term reportedly creates a round-jet/radial-jet anomaly: Rubel 1985 (secondary report, unverified), with radial jet 0.094 becoming 0.040.
- Multiple-time-scale models still give round > plane (stored).
- Spalart–Allmaras gives a round jet of 0.253.
- Fixed-constant two-equation models under-spread the far wake by about 30% (Bardina 1997, stored).
- Cafiero, Obligado & Vassilicos 2018 (abstract): l = width does not fit non-equilibrium scalings. They give l ∝ (global/local Re)^½ instead.
- Byggstøyl & Kollmann 1981 (IJHMT 24, 1811): a conditional-zone intermittency closure. Contents unverified, not opened.

**What is untried (medium confidence)**
- A single algebraic local length, with no transport equation and no wall distance in free shear, that orders plane jet > round jet and keeps a wake/jet ratio near 1 while leaving the wall rows unchanged.
- Using the measured flow-dependent normal-stress anisotropy (Eisfeld's tables) in the mean momentum balance as the lever on the spreading rate. The project's c_n idea (Result 91) is of this kind; no published counterpart was found. That the term's integral contribution in jets is a few per cent (Hussein, Capp & George 1994) is unverified.

**Sources**
- Pope, S. B. 1978, AIAA J. 16, 279–281, https://tcg.mae.cornell.edu/pubs/Pope_AIAAJ_78.pdf (read in full)
- Eisfeld, B. 2019, AIAA Paper 2019-2962, https://elib.dlr.de/128088/1/Eisfeld.AIAA-Paper.2019-2962.pdf (pp. 1–14 read, i.e. all text)
- Shih, T.-H., Chen, J.-Y. & Lumley, J. L. 1991, NASA TM-104369, https://ntrs.nasa.gov/citations/19910013211 (read in full)
- Cho, J. R. & Chung, M. K. 1992, JFM 237, 301–322, doi:10.1017/S0022112092003422 (abstract only)
- Cafiero, Obligado & Vassilicos 2018, arXiv:1811.02444 (abstract only)
- Georgia Tech AE Resources, algebraic-model theory page, https://aeresources.gatech.edu/TurbulenceModeling/Webpage/Alg_models/Theory/Theory.php (secondary)
- Wilcox 2008: values taken from `baseline_verification.md`, not re-read.

NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Wilcox 2006/2008 k-ω (AIAA J. 46, 2008) — one constant set gives plane jet, round jet, far wake (mixing layer 0.096, slightly low) and walls, via two transport equations and Pope's χ term (1978)
difference: an algebraic, transport-free local length with one constant set passing walls (incl. Couette) and both jets, wake and mixing layer was not found; its parts (a local χ invariant for round vs plane, flow-dependent l/δ, normal-stress anisotropy by flow) are published
would_change: a published algebraic/zero-equation closure scored on walls plus both jets with one constant set (toward N1); a proof that Eisfeld's per-flow calibration conjecture is necessary would make success N4

Other parts of the item, rated separately:
- The negative "a single λ fails" is N0.
- A local vortex-stretching term for round vs plane is N1 (Pope 1978).
- Using normal-stress anisotropy as the jet lever is N2, nearest work not excluded.
