INVENTOR REPORT  blocker=label-free edge  commit=7ab5059

I read the data and the D85 text at ab54a330, from a temporary worktree that I have since removed. I edited, committed and pushed nothing in the repository. My scripts and logs are in /tmp/claude-0/s/755704392552/scratchpad/inv/scr/ (screens.py, screens.log, screens2.py, screens2.log). Every number marked SG below is screen-grade. It may not appear in a result, the README or the scoreboard.

The blocker has three parts, and they turn out to be different problems:
- **A-1 (the three-way anchor split).** C1 removes it with one definition.
- **D85 Part B (one width constant for free shear and the boundary layer).** I bypass it rather than solve it: C1 keeps today's single c and its 1% velocity level.
- **Separated internal flows.** C3 does give them a label-free edge, which settles the reading-A/B fork. But the screens show the shear-layer length early in the bubble is overstated under every support-type edge I tried: velocity level, stress level, quiescence, lobe-stretched. That part is not an edge-definition problem.

Closed-form note, not machine-checked; the derivation must prove it. Suppose l = 0 beyond the edge and the solved profile has a front where l → 0. Then any edge placed on a level set of a quantity that vanishes with the closure's stress lies strictly inside the turbulent support, so the edge contracts on iteration. This covers:
- velocity, stress or quiescence levels with c = 1;
- the "local anchor" b+ = c(e − y).

So c > 1 is structurally forced, and an anchor cannot be avoided. And if the edge is taken as the closure's own front instead, Y/y½ is left undetermined. The edge-to-width ratio is therefore an irreducible input of an algebraic closure. Label-free means a single defined anchor, not removing the anchor.

SUMMARY:
- **C1, lobe-end anchor (LEA).** Screens S1a-c: the boundary layer and APG anchor stays the wall; the jets and wakes are identical; the wall jet moves by < 1.1%; the mixing-layer edge moves outward about 10%. Predicted to survive. Result: survived (SG). On all 10 ZPG and all 650 APG stations the stress has no sign change, so the anchor is the wall. The wall-jet edge moves −0.3 to −1.1%. The mixing-layer edge moves ×1.09-1.12, inside D55's needed factor 1.02-1.38.
- **C2, stress-curvature length L_c = √(|τ_F|/|τ_F''|), edge-free.** Screen S2: is τ'' = 0 inside any flow's core? Predicted kill. Result: killed. τ'' = 0 at τ/τmax 0.61 (erf mixing layer), 0.68 (plane jet) and 0.35-0.43 τ_w (ZPG outer layer), so L_c = ∞ inside the core.
- **C3, momentum-quiescence stream detector.** Q = |τ_F|/max|τ_F| + |∂τ_F/∂n|/max|∂τ_F/∂n|; a stream is where Q < 1%. Screen S5: Q ≥ 1 on every parallel row (exact), Q < 1% beyond the ZPG layer, and a stream exists on the step. Predicted to survive as a definition. Result: survived as a definition (SG). Q < 1% at 1.21-1.31 δ99 in the ZPG layer. On the step the measured/model length is 0.15-0.71 at x/H 1-4, the same as reading A, so the step's length problem stands. At x/H 5.5 and 7 the 1% level is not reached in the data.
- **C4, lobe-stretched two-sided free-layer reading of the separated shear layer, without the wall fallback.** Screen S4: measured/model length at x/H 1-4 on Driver & Seegmiller. Kill if below 0.6. Predicted kill. Result: killed. 0.15-0.54 at x/H 1-4, whichever of three lower-anchor variants is used.

CANDIDATE 1: lobe-end anchor (LEA)
- **Mechanism.** The edge is the 1% point stretched by c about an anchor, and the anchor is only load-bearing because c ≠ 1 (E85.8). The physically meaningful anchor is where the eddies of the lobe that faces the stream begin: the far end of the shear-stress lobe that reaches that stream. A stress lobe is a connected region of one sign of the momentum-carrying stress. In the thin-layer mean momentum equation, ∂τ/∂n = f with f closure-free, so the lobe is fixed by the mean flow alone. Where it ends is set by the following:
  - In a wall layer it starts at the wall, because no-slip makes τ = τ_w.
  - In a jet or wake it starts at the axis, where symmetry gives τ = 0.
  - In a two-stream layer it spans the whole layer, because the stress has one sign throughout. Its far end is the other stream's 1% point.

  So today's three anchors are three cases of one object. The mixing layer's current anchor, the 50% point, is not a lobe end. That is why it is the odd one out, and why the mixing layer sits 3% under its band.
- **Field form.** On the chord of item 5 (direction n_x, with t the paired left singular vector held fixed along the chord), the lobe is the connected set containing the stream-side support boundary on which s = t·A·n keeps its sign. With ν_t ≥ 0 this is the sign of the modelled shear stress, and it is local and closure-free. A τ_F-sign variant gives the same anchors except in the wall jet (below). The lobe is truncated at walls and at the other side's 1% point.
  - Edge on each stream-facing side: Y = a + c(y_1% − a), with a the lobe's far end.
  - Today's drivers: wall → a = wall; symmetric → a = axis (y[0]); 'stream' → a = the other side's 1% point (Y_hi = y1lo + c(y1hi − y1lo)); wall jet → a = y_m (strain sign) or the stress zero y0 (τ_F sign).
  - 2-D/3-D: the same sentence on every chord. The bubble's sign change is the anchor (S5b: a = 0.0-0.2 H). Internal flows still need a stream definition (C3).
- **Constants.** None new. c = 1.118 and the 1% level are unchanged (fitted, `principle-c1`). The sign-lobe rule is chosen, and so is the choice of t (A85.6 class).
- **Constraints.**
  - Removes A-1 (#119): one definition, no topology split, which is R10/R11's concern.
  - R4: no label.
  - Identity: parallel rows have no stream, so nothing changes. Marched boundary layers, APG layers, jets and wakes are identical wherever the stress keeps its sign from the wall or axis to the edge (S1b).
  - Not D64 (interface γ) and not Part B (widths): it keeps the velocity level.
  - D45 class C is untouched, so the jets, the wake/jet ratio and round/plane are not fixed. LEA does not move G5.
  - Prior art: Rudy & Bushnell 1973 already measure 2-D shear layers across their whole width and jets/wakes from the axis, but as a per-class choice. LEA's novelty is deriving that choice from the stress lobe.
  - Weakest point: the mixing-layer gain is a first-order estimate under A80 and D55 E1 (S ∝ Λ²). #70 records that such frozen-shape estimates are not bounds.
- **Cheapest decisive screen (written before running).**
  - (a) Mixing layer, edge from the centre in δω: LEA versus today, against D64's needed 1.06-1.43 (A80), on the erf profile and on Mehta's measured r 0.5-0.9. Predicted LEA ≈ 1.15 (erf) and an increase of about 10%. Kill if LEA/today is outside D55's needed factor 1.02-1.38.
  - (b) Boundary layer: does the total stress change sign on [0, 1.118 δ99] where |τ| > 1% max, for ZPG (Schlatter & Örlü, 10 Re_θ) and the APG LES (Bobke, 5 cases, x 500-2400)? Predicted never. Kill on any sign change.
  - (c) Wall jet: edge shift −(c−1)y0/(c·y1%). Predicted under 2%. Kill if over 3%.
- **Screen result (SG).**
  - (a) erf: today 1.038, LEA 1.147 (inside 1.06-1.43). Measured Mehta, upper/lower side:

    | r | today | LEA |
    |---|---|---|
    | 0.5 | 0.930/0.820 | 1.017/0.918 |
    | 0.6 | 0.923/0.818 | 1.009/0.915 |
    | 0.7 | 0.913/0.809 | 0.999/0.905 |
    | 0.8 | 0.881/0.746 | 0.960/0.839 |
    | 0.9 | 1.123/0.707 | 1.198/0.825 |

    The factor LEA/today is 1.07-1.17, inside 1.02-1.38. Under A80 the marched S moves from 0.0582 to about 0.066-0.079 at r 0.6 and 0.9, inside the band 0.06-0.11. SG, first order: this is a pass-direction estimate, not a computed row.
  - (b) ZPG: 0/10 with a sign change, min τ/τ_w +0.015. APG: 0/650 stations, min τ/τ_w +0.020. So the anchor is the wall and those rows are identical.
  - (c) Wall jet: y0/y_m 0.45-0.62 (two stations); shift −0.32 to −0.48%, bound with y0 ≤ y_m −0.46 to −1.06%. The wall-jet rows already fail low, so this pushes them slightly further.
  - Command: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/user/transition-research/.venv/bin/python -I /tmp/claude-0/s/755704392552/scratchpad/inv/scr/screens.py <tree at ab54a330> <log>`
- **What decides it.** Not for me to run: a marched mixing-layer solve, r 0.6 and 0.9, on two grids with LEA after a judged derivation, plus a bit-replay of the boundary-layer, APG, jet and wake rows.

CANDIDATE 2: stress-curvature length (edge-free)
- **Mechanism.** Every parallel row has a linear τ_F (exact balance). So any bound built from ∂²τ_F/∂n² = ∂f_∥/∂n is infinite there, which would make those rows bit-identical by construction. Free and outer layers have curved stress lobes. Proposal: replace H(b−, b+) by L_c = √(|τ_F|/|τ_F''|). It needs no edge, no anchor and no stream, so it is defined in recirculation. It is not a wall-distance form, so L8 is respected.
- **Field form.** τ_F and f_∥ along n_x (A85.2), local apart from the ray integral.
- **Constants.** One multiplier on L_c (would be fitted).
- **Constraints.** Exact on parallel rows. The stress shape is flow-dependent through momentum, which escapes D45 class C. Weakest point: inflection points of τ give L_c = ∞.
- **Screen (written before running).** Where does τ'' = 0 fall relative to the core (|τ| > 0.5 max)? Kill if inside any core. Predicted kill.
- **Screen result.** Killed.
  - erf mixing layer: τ'' = 0 at 0.399 δω, where τ = 0.607 τmax (closed form).
  - Plane jet (SHL31, similarity stress): ξ 1.26 y½, τ = 0.68 τmax.
  - ZPG layer: η 0.64-0.74, τ = 0.35-0.43 τ_w. That is in the outer region, where the edge argument acts.
  - The log-curvature variant |(ln τ)''|^(−1/2) avoids the inflection but gives (1 − η)h in the channel, so it changes the channel. Killed on paper.

CANDIDATE 3: momentum-quiescence stream detector (settles the internal-flow fork)
- **Mechanism.** Outside the turbulent region the mean flow satisfies Euler: f = (U·∇)U + ∇P/ρ = 0, and T ≈ 0. So both the stress and its divergence vanish there. At a channel centre or a jet axis the stress vanishes but its gradient does not (f = dp/dx, or the axial momentum flux). Q = |τ_F|/max|τ_F| + |∂_nτ_F|/max|∂_nτ_F| on the chord tells the two apart without a label. A side "faces a stream" iff Q < ε somewhere on it. U_s is the velocity at the far end of that quiescent set, and today's 1% rule then applies, with LEA anchors.
- **Field form.** τ_F from item 3, or in 2-D the lagged model stress, which equals τ_F at convergence because ∇·T = f. f_∥ is local. In internal flows the core between the shear layer and the top-wall layer is quiescent, so it becomes a stream (reading A). A closed cavity has none.
- **Constants.** ε = 1%, chosen as the existing convention rather than fitted. 0/0 := 0 for Couette.
- **Constraints.**
  - Exact on every parallel row: τ_F is linear, so |τ'| = max everywhere and Q ≥ 1. No edge, bit-identical.
  - The 1-D external rows are identical as long as the quiescent set reaches the domain's stream end.
  - Relies on A85.2 for τ_F in recirculation. The lagged-model-stress variant avoids that but is self-referential.
  - Weakest points: noisy data tails (no 1% point at two step stations), which would make the edge jump spatially; and the inheritance of T85.2.
- **Screen (written before running).**
  - (a) ZPG DNS: does Q < 1% lie beyond 1.118 δ99? Predicted yes.
  - (b) Step: does a quiescent stream exist above the shear layer at every station x/H 1-8, and what is the length ratio? Predicted: a stream exists, and the ratios equal reading A's.
  - Kill as a definition if the boundary layer gives Q < 1% inside 1.118 δ99, or the step has no stream at most stations.
- **Screen result (SG).**
  - (a) Q < 1% at 1.21-1.31 δ99. τ/τ_w at 1.118 δ99 is 0.014-0.017, and U/U_e at the quiescent point is 0.9975-0.9991. If U_s were the velocity at the first quiescent point, the boundary-layer edge would move a few percent. Hence U_s is taken at the far end of the quiescent set.
  - (b) A stream is found at 11 of 13 stations at ε 1%, and 13 of 13 at 5%. The measured/model length is 0.15, 0.19, 0.24, 0.39, 0.54 and 0.71 at x/H 1-4, and 0.86-1.41 at x/H 5-8.
  - Survives as a definition, but it reproduces T85.2's overstatement (up to 6.7×). At x/H 1-2 the −uv profile shows a thin new shear layer (peak at 0.9 H) under the separated upstream layer's turbulence, which stays at about 15% of the peak up to 1.7 H. Every support-boundary edge encloses both.
  - Command: `.../python -I /tmp/claude-0/s/755704392552/scratchpad/inv/scr/screens2.py <tree> <log>`

CANDIDATE 4: lobe-stretched free-layer reading of the separated shear layer (no wall fallback)
- **Mechanism.** L8 says the shear layer is not wall-owned. Treat it as a free lobe with no owner:
  - upper end e: the 1% point to the core;
  - lower end a: the strain-sign change, i.e. the U minimum in the bubble, or a level of −uv;
  - edges Y_hi = a + c(e − a) and Y_lo = e − c(e − a), so l = κH as in the mixing layer.

  Dropping the ownership fallback barely changes the wall jet's outer layer, because there τ̂^p d already exceeds H.
- **Constants.** None new.
- **Screen (written before running).** Measured/model length at the −uv peak on Driver & Seegmiller, x/H 1-4. Kill if below 0.6. Predicted kill, because the lobe runs from near the floor to the core.
- **Screen result.** Killed. U-min lobe 0.16, 0.20, 0.22, 0.33, 0.43, 0.54; 1%-uv lobe 0.15-0.54; 10%-uv lobe 0.19-0.54 (x/H 1-4). Later stations give 0.50-0.77.
- **What it shows.** The early bubble needs a length set by the new layer's own local thickness. #46 already records l_pk/b_uv 0.11-0.16 at the half-stress width. A width-type local scale brings back the Part B wall-against-free lobe split. A history (growth from the lip) is a front law, close to D44 (#55, broken) and to the ruled-out streamline relaxations. Neither is an edge definition.

RANKING:
1. **C1 (LEA).** Survived every screen. It is exactly identical on the parallel, boundary-layer, APG (650 stations), jet and wake rows, removes A-1, and is the only candidate that may move rows: the mixing layers r 0.6 and 0.9 shift in the pass direction, by a first-order SG estimate. Cost: a wall-jet shift of 1% or less. Next step: a derivation entry, then a judge review, then a marched mixing-layer run.
2. **C3 (quiescence stream).** A label-free answer to "faces a stream", exact on parallel rows, giving internal flows an edge. It moves no row by itself and inherits T85.2's sign. Pair it with C1 for R10/R11 completeness. It does not fix the step's length.
3. **C4 and C2:** killed.

Recommendation: treat the separated-length problem (T85.2, #46) as a separate blocker about the new shear layer's own scale and development, not about the edge.

PAPERS (all already in the register; nothing new to add):
- Rudy, D. H. & Bushnell, D. M. 1973, NASA SP-321, pp. 67-87. https://ntrs.nasa.gov/citations/19730019426
- Baldwin, B. & Lomax, H. 1978, AIAA 78-257 (record only).
- Menter, F. R. 1992, NASA TM-103975. https://ntrs.nasa.gov/citations/19930013620

Data used:
- Driver & Seegmiller 1985, AIAA J. 23 (data/backstep_driver1985_profiles)
- Schlatter & Örlü 2010, JFM 659 (data/bl_dns)
- Bobke et al. 2017, JFM 820 (data/apg_bl_dns)
- Mehta 1991, Exp. Fluids 10 (data/mixing_layer_mehta1991)
- Gutmark & Wygnanski 1976, JFM 73 (SHL31)
- Eriksson, Karlsson & Persson 1998, Exp. Fluids 25 (data/wall_jet_ercoftac)

No held-out data was used: no HCG round jet, no Moser-Rogers-Ewing wake, no Rogers-Moser mixing layer, no Johansson wake, no duct or annulus.
