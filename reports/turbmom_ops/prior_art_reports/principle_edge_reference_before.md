## Prior-art check: Principle free-shear edge reference (stage BEFORE, commit 8d5b534)

I read the item in `principle_failure_map.md` (G5) and in `turbmom_derivations.md` (the D55–D61 synthesis, D63 and D64), together with the stored reports `principle_jet_fix_before.md` and `wildcard_wake_jet_bound.md` and the entries in `prior_art.md`. I have not repeated what those already cover.

**Already known?**
- **Width definition.** Choosing the width that the mixing length is tied to so as to avoid the edge and the low-velocity tail is published. Rudy & Bushnell 1973 (pp. 67–88, read) define δ from an inner velocity level, not from the 1% edge, because the edge is ill-conditioned numerically:
  - two-dimensional shear layers (eq. 12): δ = 1.425 (ȳ.95 − ȳ.05);
  - jets and wakes past the core (eqs. 14 and 16): δ = 2 × 1.2 (ȳ.95 − ȳ_cl). The factor 1.2 comes from the Wygnanski & Fiedler profile and maps the width to the "true" 1% width.
- **That width still needs two constants.** With it, the paper finds l/δ = 0.07 for all planar flows and 0.05 for all axisymmetric flows, a ratio of 0.71 (p. 84). A tail-insensitive velocity-level width therefore did not remove the split between round and plane jets.
- **Half-velocity width with one constant fails.** Harsha used one l/δ = 0.082 with δ = 2 × the half-velocity radius and got "poor overall agreement". This is second-hand (via Rudy & Bushnell p. 74); Harsha's report was not read.
- **Half-width constants differ by flow.**
  - Schlichting: wake 0.207 against jet boundary 0.068 (already stored).
  - Georgia Tech page (secondary): l_m = 0.180 b for the far wake, 0.080 b for the plane jet and 0.071 b for the mixing layer, with b the half-width.
  - Wilcox's book table (plane jet 0.098, round jet 0.080) is unverified.
  - Uniform ν_t on the half-width gives wake/jet 0.446 at equal R_T (Pope ch. 5, already stored).
- **Integral length per width differs by flow.** Cafiero, Obligado & Vassilicos 2018 (pp. 1–8 read) measure L/δ of about 0.4 in a plane jet against 0.75–0.8 in axisymmetric wakes. They say there is "no reason to expect any sort of universality for this ratio", and that l_m ∝ δ fails non-equilibrium scalings.
- **Free-stream sensitivity of the edge.** Menter 1992 (TM-103975, pp. 1–4 read) reports that k-ω eddy viscosity changes by more than 100% with ω_f. He says algebraic models are "ambiguous, mainly because of the difficulty to define an algebraic length-scale". His fix is a blend toward k-ε (BSL/SST). Kok 2000 and Wilcox 2008 fix it with cross-diffusion (σ_d = 1/8). The repo's D63 already shows this edge balance in k-ω.

**Arithmetic on committed numbers (same first-order method as D64, A80; not a judgement).** The needed edges in half-widths are plane jet 1.38–1.45, round jet 2.04–2.22 and wake 1.56–2.75. A reference of c × y½ with one c would need disjoint c for the two jets. This matches Rudy & Bushnell's two-constant outcome.

**Already ruled out in the repo:**
- local algebraic shape laws (class bounds D45, D48, D51);
- Pope's χ invariant (D58);
- the interface edge at γ = 0.5 with one c (D64);
- one β for Result 61's front (D44);
- the requirements.md L5 row on spreading rates together.

D59 rev 1 leaves the stress-weighted width l = λW open; D45 does not cover it.

**Known failures and criticisms.**
- Width-tied lengths need a different constant per class: planar against axisymmetric (Rudy & Bushnell 1973; Launder et al. 1973, stored), and wake against jet (Schlichting).
- They fail in non-similar development regions (Rudy & Bushnell abstract).
- The ratio of length to width is not universal (Cafiero et al. 2018).
- Edge-based lengths are ambiguous (Menter 1992).

**What is untried** (medium confidence):
- an integral width (momentum or vorticity thickness) or a stress-profile width used as the reference of a harmonic-edge Principle length;
- such a reference scored on both jets, the wake and the mixing layer together with one constant, with the parallel wall rows left bit-identical.

Separately, a velocity-level (inner) width is published (Rudy & Bushnell; N1), and it is published to need separate planar and axisymmetric constants.

**Sources**
- Rudy, D. H. & Bushnell, D. M. 1973, NASA SP-321, pp. 67–87. https://ntrs.nasa.gov/citations/19730019426 (pp. 67–88 read).
- Menter, F. R. 1992, NASA TM-103975. https://ntrs.nasa.gov/citations/19930013620 (pp. 1–4 read).
- Menter, F. R. 1992, AIAA J. 30(6), 1657–1659, doi:10.2514/3.11115 (record only; content not read).
- Cafiero, G., Obligado, M. & Vassilicos, J. C. 2018, arXiv:1811.02444 (pp. 1–8 read).
- Georgia Tech AE Resources, algebraic-model theory page (secondary). https://aeresources.gatech.edu/TurbulenceModeling/Webpage/Alg_models/Theory/Theory.php
- Kok 2000, Wilcox 2008, Schlichting 1949 and Pope 1978: already registered, not re-read here.
- Harsha's eddy-viscosity survey (Rudy & Bushnell ref. 19): unverified, not obtained.

**Papers to register** (in `reports/turbmom_ops/papers.md`)
- Update the Rudy1973 row: "prior_art (edge reference BEFORE): pp. 67–88 read; δ from ȳ.95 (eqs. 12–16), scaling factor 1.2 (jets and wakes) and 1.425 (shear layers); l/δ 0.07 planar, 0.05 axisymmetric".
- `| Menter1992AIAA | Menter, F. R. (1992). Influence of freestream values on k-omega turbulence model predictions. AIAA J. 30(6), 1657–1659 | doi:10.2514/3.11115 | prior_art (edge reference BEFORE); record only | wanted |`
- Update the Menter1992TM row: "pp. 1–4 read (ω_f changes ν_t >100%; algebraic length-scale ambiguity)".
- Update the Cafiero2019a row: "prior_art (edge reference BEFORE): pp. 1–8 read; L/δ jet ≈0.4, wake ≈0.75–0.8".
- `| Harsha1971 | Harsha, P. T. (c.1971). Free turbulent mixing: a critical evaluation of theory and experiment. AEDC report (details unverified) | doi? | prior_art (edge reference BEFORE), via Rudy1973 ref. 19 | wanted |`

The PDFs read are open NTRS and arXiv copies; they still need uploading to Drive.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Rudy & Bushnell 1973 (NASA SP-321) — mixing length tied to an inner velocity-level width (ȳ.95, ×1.2) instead of the edge, one l/δ per class (0.07 planar, 0.05 axisymmetric)
difference: an integral- or stress-defined reference inside the Principle's harmonic-edge length, one constant across both jets, the wake and the mixing layer, parallel wall rows bit-identical; nearest work not excluded
would_change: a published algebraic model using momentum or vorticity thickness (or a stress-profile width) with one constant across jets and wakes (toward N1); Launder et al. 1973 or Wilcox ch. 3 showing such a width already tried and failed (toward N1 for the negative)
```

Other parts, rated separately:
- velocity-level or half-width reference: N1 (Rudy & Bushnell 1973; Harsha via R&B), published as needing separate planar and axisymmetric constants;
- edge free-stream sensitivity as the lever: N1 (Menter 1992; Kok 2000; Wilcox 2008).

Files: `/home/user/transition-research/reports/turbmom_ops/prior_art_reports/principle_jet_fix_before.md` and `/home/user/transition-research/reports/turbmom_derivations.md` (D64 table, around line 7396).
