PRIOR ART, Stage BEFORE, commit 4fe858d. Item: one extension of the Principle for 3-D mean flows (a), free shear (b), parallel wall flows unchanged (c).
Caveat: I had no file-write tool, so the full report is NOT at /tmp/claude-0/s/755704392552/scratchpad/prior_art_3d/report.md. This message is the whole report. Depth is shallow: 0 sources read in full, only search snippets plus the repo's own prior_art.md. Constants marked unverified are from memory.

**Already known?** Parts of (a) are published, and the repo has already logged most of them.
- Quadratic/non-linear eddy viscosity (NLEVM), the Speziale line: Speziale 1982 (Int. J. Eng. Sci. 20, 863; square duct); Speziale 1987 (JFM 178, 459, doi 10.1017/S0022112087001319). Both give secondary flow in non-circular ducts. Constants: C_D=C_E≈1.68 (unverified).
- Mompean et al. 1996 compared nonlinear stress models against square-duct DNS (snippet only). Gnanga, Naji & Mompean 2009 (C. R. Mécanique, 10.1016/j.crme.2009.02.001) tested a cubic eddy-viscosity model in a square duct.
- Cubic: Craft, Launder & Suga 1996 (Int. J. Heat Fluid Flow 17, 108; unverified).
- QCR: Spalart 2000 (c_cr1=0.3, c_cr2=2.5; unverified). Known failures: normal stresses too small in a channel, corner vortices if constants are raised (prior_art.md).
- EARSM: Gatski & Speziale 1993 (NTRS 19930006292), Wallin & Johansson 2000 (JFM 403, 89; unverified), Pettersson Reif et al. 1999 (unverified). Linear models cannot give duct secondary flow.
- 3-D boundary-layer direction lag: Rotta's anisotropy modification (1979; unverified) and the Cousteix direction-transport equation. A critical evaluation (DTIC ADA229495, snippet) found Johnson-King isotropic much better than Cebeci-Smith in strong crossflow, and Rotta's modification added to Johnson-King had little effect.
- Lag models: Revell et al. 2006 and lagRST. Failures: mixing-layer spreading about half the measured rate, separation too long (prior_art.md).

**(a)+(b) in one rule.** Only the EARSM/NLEVM families touch both 3-D anisotropy and free shear. I found no statement of a mixing-length rule with a stress-direction extension that also fixes free-shear width. I did not read the EARSM jet/wake results, so "EARSM does not fix free shear" is unverified.

**(c).** Quadratic (QCR-type) terms leave uv and the mean profile unchanged in parallel shear, because they only add normal stresses. That makes (c) nearly automatic for a pure quadratic term. EARSMs and cubic models change the effective C_mu, so they fail (c) unless it is imposed. Our D54 and the Couette-roll results (Spalart, Garbaruk & Strelets 2014) concern a different test.

**Untried (low-medium confidence).**
- A mixing-length (zero- or one-equation) rule whose length carries the geometry (r/r_w, r/r_b), with a quadratic or direction-lag term whose coefficient is tied to the same length. QCR with a length-scaled coefficient (F1) was already found N2 in the repo.
- A free-shear edge-width effect arising from the same extension. The repo's own D55-D64 negatives apply.

**Papers to register (all unverified, not read):**
- Speziale1982: Int. J. Eng. Sci. 20, 863.
- Mompean1996: nonlinear stress models vs square-duct DNS (details unverified).
- GnangaNajiMompean2009: 10.1016/j.crme.2009.02.001.
- CraftLaunderSuga1996.
- WallinJohansson2000.
- PetterssonReif1999.
- Rotta1979 (3-D BL).
- DTIC ADA229495 (3-D BL model evaluation).

NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 0
nearest: Speziale 1987 / Gatski-Speziale 1993 non-linear and algebraic-stress models with duct secondary flow; Spalart 2000 QCR (nearest work not excluded)
difference: a single length-based rule combining the 3-D stress-direction term with the free-shear edge branch, with parallel wall flows unchanged by construction; not found, nearest work not excluded
would_change: reading Wallin-Johansson 2000 and Pettersson Reif 1999 on jets, wakes and mixing layers. If one frozen EARSM set already gives (a)+(b) with the channel unchanged, the rating moves to N1.