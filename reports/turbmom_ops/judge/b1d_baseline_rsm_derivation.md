JUDGE REPORT  mode=DERIVATION  item=B1D baseline RSM  commit=82eaaae
(full: 82eaaae6e995ef51e3b2952e48ccf428421049a5)

VERDICT: UNSOUND as written, on two narrow points (findings 1 and 2). The incompressible equations, constants and curvature/rotation terms are correct and need no change.

FINDINGS

1. **decides. The Yin check line (section 8, C_f within 1%) would reject a correct solver.**
   - Yin's numbers are not grid-converged. He used y1⁺ = 0.12 and reports more than 10% drift over y1⁺ 0.01 to 1, and about 2% from the tenfold wall value (his section 4.2).
   - I wrote my own off-row channel solve. C_f×10³:

   | Re_τ | Yin | mine, his wall cell and y1⁺ | mine, page's s = 0 wall |
   |---|---|---|---|
   | 178.1 | 8.80 | 8.81 | 9.00 (not fully converged) |
   | 392.2 | 6.69 | 6.695 | 6.820 |
   | 587.2 | 5.93 | 5.934 | 6.042 |

   - At 392.2, his wall treatment gives 6.076, 6.373, 6.695, 6.786, 6.808 at y1⁺ = 0.95, 0.5, 0.12, 0.03, 0.01. It approaches 6.82, so the page's wall limit is right.
   - The comparison is valid only with Yin's own wall cell and grid. The converged value differs by about +2%.
   - My solve needed a floor on CD in the core (finding 3), so its U_c⁺ (about 0.9% above Yin) tests nothing.

2. **decides. Sink flow: shear-only production is not the published model.** TMR: "The production term is exact". For an eddy viscosity the dropped terms are second order; for a stress model they are first order. My rough estimate is 5 to 15% of P in the outer layer. With e = f + ηf′, stresses in U_e², rates in U_e/x, s downstream:
   - P_ss = −2 r_sy f′ − 2 r_ss e
   - P_yy = +2 r_yy e
   - P_zz = 0
   - P_sy = −r_yy f′ (dropping O(η))
   - P = −r_sy f′ − (r_ss − r_yy) e
   - Π uses S_ss = e, S_yy = −e, S_sy = f′/2.
   - The decay terms −2fr and −2fw are correct.
   - SPEC's frozen sentence says shear-only, so this needs a recorded amendment, as rotation had. Otherwise the row must be labelled "modified model".
   - The same objection applies to "shear production only" in jets and mixing layers. It does not apply to small-deficit wakes.

3. **limits. Channel centre.** ∇k = 0 there, so CD = 0 and F1 returns towards 1 (0.8 to 0.99 in my unconverged runs), giving near-wall LRR constants in the core. This follows from TMR's text, but the page does not say so. With published CD my solve never settled; with a floor on CD it did. Expect "unconverged" or "not unique". Any floor must be disclosed.

4. **limits. Rough walls (13 rows): "cannot run" is right, the reason is incomplete.** A NATO AVT-349 review (10.1080/14685248.2024.2360186) says no roughness models for Reynolds-stress models are proposed in the open literature. It also reports this model run with Wilcox's rough ω: close to SST up to k_s⁺ about 80, deteriorating above. This must be cited. Such a run is a labelled variant, never this model's score.

5. **limits. Supersonic pressure.** The source implies p + ρR_nn uniform in the channel, and d(p + ρR_rr)/dr + ρ(R_rr − R_θθ)/r = 0 in the pipe. SPEC's uniform p governs. It may stand if disclosed as a departure with its effect printed beside. My rough size is 1 to 2% of p at Mach 3.

6. **limits. Energy diffusion.** TMR is explicit: include ½D_ii with generalised gradient diffusion. SPEC's exclusion names only k-ω and SST. The author's reading is correct.

7. **limits. Verification.**
   - The second code is written from the same page, so it repeats any error in the page.
   - No published number tests rotation, curvature or the pipe.
   - Published numbers available:
     - Yin Table 1, including peak R11⁺ 2.13/2.43/2.54 and R22⁺ 1.01/1.16/1.22.
     - Yin section 4.3: Re_τ 1523 at Re_b 31600, Ro = 0.
     - Yin Fig. 3 inset: Re_b 20000, Ro 0.15 and 0.45 (off-row).
     - TMR flat plate, C_f at x = 0.97, finest grid: CFL3D 0.0026899, TAU 0.0026904.
   - I found no published pipe or curved-channel values.

8. **limits. Not covered by the script:** sink, compressible, free-shear, axis conditions. They need their own check before coding.

9. **minor.**
   - `d` should read "nearest wall" for channels, annulus and curved channel. The shear-free Cheng wall counts as a wall; the open-channel surface does not.
   - Section 7 describes `src/turbmom/b1d_ssglrr.py`, which is not in this commit.
   - Yin states the same Coriolis term and absolute W for this model; section 3 should cite him, since TMR is silent.

**Verified**
- All constants and the pressure-strain, ω, F1, CD and diffusion terms match TMR and NTRS 20160006056.
- By hand: production, Coriolis and swirl convection for rr, θθ, rθ, rz, θz and the plane forms; the rotation sign and unstable wall; the Couette half-turn condition.
- Diffusion curvature terms and the s equation: script reproduces (`verify_logs`: OK).
- No solver or result for this model is in the commit. The choices predate any result there.

WHAT IT MAY CLAIM: a faithful incompressible 1-D form of SSG/LRR-RSM-w2012 for smooth walls, in the fine-grid wall limit.

WHAT IT MAY NOT CLAIM: the published model on sink, jet or mixing-layer rows as now written; any rough-wall score; blindness on rotation (Yin publishes this model at benchmark inputs).

NOT CHECKED: Cécora 2015, the AIAA J. 2016 paper and erratum (paywalled; not read); an exhaustive roughness search; my channel solve with published CD (did not converge); rotating, pipe, curved, sink and supersonic solves; sizes in 2 and 5 are estimates.

No repository file was changed; worktree removed.
