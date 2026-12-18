# Inventor report: separated shear layer

INVENTOR REPORT  blocker=separated shear layer (new layer's own scale and growth)  commit=fc398c1

**Where the report and scripts are.** You asked me to write this report and a `_screens` directory under `reports/turbmom_ops/ideas/inventor/`. My agent rules forbid creating any file in the repository, so I did not. Nothing was edited, committed or pushed.
- Everything I ran is in `/tmp/claude-0/s/755704392552/scratchpad/inv2/`:
  - `PREDICTIONS.txt` (the frozen predictions, with a timestamped addendum)
  - `tmlown.py`, `screens_ssl.py` / `.log`, `k1a_detail.py`, `extra.py` / `.log`, `s5.py` / `.log`, `slopes.py` / `.log`
- `tmlown.py` reuses the referee's `/tmp/claude-0/s/755704392552/scratchpad/referee_d86/tml.py`.
- Every number below is **screen-grade (SG)**. None may appear in a result, the README or the scoreboard.
- Commands: `OMP_NUM_THREADS=1 /home/user/transition-research/.venv/bin/python -I <script> /home/user/transition-research [<log>]`, run from the `inv2` directory.

**Data used.** Driver & Seegmiller (α 0 and α 6), Greenblatt hump PIV, Bentaleb curved step (the wildcard line's held-back flow, already SEEN; not a vault), Le-Moin-Kim x/h 4 (declared use: resolution check), Krank hill Re 10595, Mehta r 0.5/0.6, SHL31 plane jet, WCM86 wake formula, ERCOFTAC wall jet, Schlatter & Örlü ZPG, Bobke APG.

**Data not used.** The vault, HCG/SHL30, the Moser-Rogers-Ewing wake, Rogers-Moser, the Johansson wake, the duct, the annulus, and Coleman.

**Deviations, disclosed.**
1. S1's frozen K1a mask (U ≤ 0.99 U_e) did not cut the APG profiles at the layer edge. I re-ran it on y ≤ 1.118 δ99. The verdict is the same either way.
2. The first run read Mehta's and the wall jet's u′v′ with the wrong sign (both are positive in those files). I fixed this after seeing a wrong C1 = 1.51. The K1b verdict is "kill" both before and after the fix.
3. D&S α 6 has no x/H 2.5 station, so S5 used x/H 5 (inside the first two thirds of its bubble, x_r 8.3).
4. The ERCOFTAC wall-jet crest widths are noisy, and two of the four tables give nonsense. The constant C1 is set by the wake, not by them.

**The closure's own mixing layer.** All candidates refer to it. It is the temporal similarity solution of today's Principle with c = 1.118, from the referee's quadrature. It gives:

| Quantity | Value |
|---|---|
| Centre length / strain half-width, l_c/δ_h | 0.1101 |
| Vorticity-thickness growth, dδ_ω/dt | 0.0593 ΔU |
| Centre-length growth, G = dl_c/dt per ΔU | 0.00777 (0.01473 with D86's c′ = 2c − 1) |
| √τ_max/ΔU | 0.131 |

These come from the closure's own canonical solution, with nothing tuned to data.

SUMMARY:
- **C1, crest-width bound**, l ≤ C1·δ_h at an interior |∂U/∂n| crest. Screens S1 K1a/K1b. Predicted: survive. **Killed (SG).**
  - K1a: 224/650 APG stations have an outer strain crest at η 0.20–0.54 (b2n 25, m16n 93, m18n 106), so the APG rows would move.
  - K1b: the wake sets C1 = 0.38, so the bound is inactive on the step at x/H 1–4 (1/6 stations in the window).
- **C2, detachment-origin growth bound.** l ≤ the closure's own mixing-layer length at distance ξ from the detachment point, G·(ΔU/U_c)·ξ. Screen S2. Predicted: survive on D&S, cross-geometry 50/50. **Survived, marginally (SG).**
  - D&S α 0, measured/bound at x/H 1–4: 2.30, 1.74, 1.44, 1.30, 1.27, 1.10, so 4/6 in the window.
  - Medians: hump 1.74, curved step 2.17, D&S 1.37. The worst ratio to D&S is 1.58, against the 1.6 limit.
  - Post hoc but telling: sharp-lip layers grow at **1.02× (α 0) and 1.08× (α 6)** the closure's own rate. Smooth separations grow 1.87× (hump), 2.50× (curved step) and 2.63× (hill) faster.
- **C3, strain-valley lobe ends** (D86's lobe also ends at a minimum of |∂U/∂n|). Screen S3. Predicted: kill. **Killed:** no valley between the new-layer crest and the 1% point at any of x/H 1–2.5. The only one is at x/H 8.
- **C4, velocity-span stress cap**, |τ| ≤ C4²ΔU_lobe². Screen S4. Predicted: kill. **Killed:** C4 = 0.207 (set by the wake), and capped/measured is 2.57, 2.73, 2.83, 2.58, 1.84, 1.40 at x/H 1–4 (1/6 in the window).
- **C5, C1's width gated by C2's detachment support** (formulated after seeing S1, then screened blind on unread flows). Screen S5. Predicted: survive. **Killed, narrowly:** 6/10 in the window against 7 needed.
  - D&S α 6: 0.97, 1.23, 1.29, 1.13, 1.12; x/H 1 is undefined because its half-width is not resolved.
  - Krank hill: 0.56, 0.58, 0.68, 0.78.

---

CANDIDATE 1: crest-width bound (C1)
- **Mechanism.** In a free shear layer the thin-layer momentum balance with similarity has one length, the layer width. The vorticity content of a crest of |∂U/∂n| is ∫ω dn = ΔU, so its width ΔU/|S|_max, or the half-width δ_h, comes from the mean velocity alone. A layer born at the lip has a thin crest regardless of the wall distance or the step height. The closure's own mixing layer fixes l/δ_h = 0.110. Proposal: l = min(l_PT, C1·δ_h) inside the strain lobe of any interior crest, meaning a crest that does not sit at a wall or a lobe end.
- **Field form.** On D85's chord n_x: find the interior local maxima of |S| = √(2S:S) with at least 10% contrast over the trough on the wall or axis side; δ_h is the width at half the crest value. The bound holds inside the D86 sign lobe that contains the crest. The search is non-local along the chord. A wall layer with monotone strain has no crest (all 10 ZPG profiles: none), so the bound is inactive there, and in channel, pipe and Couette flow.
- **Constants.** C1 is derived if taken as the closure's own 0.110 (the ruling on our code's canonical solutions, pending the judge). If it is set to keep every free row identical, it is chosen or fitted. The ½ level and the 10% contrast are chosen.
- **Constraints.** R1–R3 and R5–R7 hold: the bound only lowers l, and it needs no wall input. It puts R4/R10 at risk through any C1 that must serve different flows.
  - It is Part B's family (D85, a width reference with one constant) used as a bound.
  - Prior art: Launder & Spalding's per-flow l/δ table (mixing layer, jet and wake all differ) is the same obstruction.
- **Screen (frozen).** K1a: kill if any ZPG or APG profile has a crest below the edge. K1b: kill unless C1·δ_h/l_pk is in [0.6, 1.6] at ≥ 4 of 6 D&S stations at x/H 1–4.
- **Screen result (SG). Killed.**
  - K1a: no crest in ZPG (10/10), but crests at 224/650 APG stations, with contrast 1.10–1.45. Those crests are shallow: none has a finite two-sided half-width, so δ_h is undefined there too.
  - K1b: measured l_pk/δ_h is 0.108–0.109 for the Mehta mixing layer, 0.184 for the plane jet and 0.210 for the wake. The Principle's own maximum length over the lobe, divided by δ_h, is 0.38 on the wake, so C1 = 0.38 and the bound never acts on the step.
- **What survives as a fact (SG).** l_pk/δ_h on sharp-step layers (D&S α 0 at x/H 1–4: 0.092–0.112; Le-Moin-Kim: 0.106) equals the closure's own 0.110 and Mehta's 0.108. That is #46's width scaling sharpened. Smooth separations read 0.12–0.16 (hump, curved step) and 0.14–0.20 (hill). APG layers grow an outer strain crest before separating, which may be the precursor of the smooth-separation layer.

CANDIDATE 2: detachment-origin growth bound (C2), the only survivor
- **Mechanism.** At a detachment point the wall shear vanishes, and the near-wall vorticity sheet (∂U/∂n concentrated in the inner layer) leaves the wall. Downstream, no wall carries stress into the sheet (τ_F carried from the wall is about 0, A85.2). Along the dividing streamline the thin-layer x-momentum balance is the two-stream mixing-layer equation, with streams U(y_1%) and U(a), where a is D86's lobe end (the U-minimum of the bubble). The closure's own similarity solution of that problem, mapped from temporal to spatial by x = U_c t (exact for the thin-layer equations), gives a centre length that grows linearly: l_ML(ξ) = G·(ΔU/U_c)·ξ, with G = κc h′/2 fixed by `principle-c1`. The bound l ≤ l_ML(ξ) says that eddies of a layer of age ξ/U_c cannot exceed the closure's own mixing-layer eddies of that age. Where the layer is older, the bound exceeds l_PT and drops out. On D&S that happens near reattachment (x/H ≳ 7), where T85.2 finds PT roughly right.
- **Field form.**
  1. Detachment set: wall points where the wall-shear vector field has a convergent zero (∇_s·τ_w < 0 at τ_w = 0; Lighthill / Tobak & Peake separation lines in 3-D). A sharp convex edge counts when the contour-tangent wall shear flips sign across it; at the D&S lip it flips from + on the upstream wall to − on the face.
  2. ξ = (x − x_s)·t_s, with t_s the departure direction (the tangent of the dividing stream surface). Use ξ > 0 only, so the incoming boundary layer is untouched.
  3. ΔU and U_c are taken on D85's chord from D86's lobe: U at the 1% point and U at the lobe end a.
  4. To avoid clipping the carried-over upstream turbulence, the bound is restricted to the closure's virtual mixing-layer support around the dividing surface, |n| ≤ c·h′·(ΔU/U_c)·ξ. This uses no new constant.
  5. Non-local quantities: the detachment set, and the dividing stream surface (2-D: ψ = ψ_s; 3-D: a marker φ with U·∇φ = 0 seeded on the separation line).
  6. 1-D rows have no detachment, so they are identical by construction. 2-D and 3-D runs of 1-D-average flows are identical if τ_w never has a convergent zero.
- **Constants.**
  - G is derived as a consistency condition (the closure's own mixing layer; 0.00777 with today's c, 0.01473 under D86). The label needs the judge's ruling.
  - Detachment detection is chosen. Any zero threshold for τ_w is numerical, for example on Couette-Poiseuille walls where τ_w is about 0. **This is an R11 risk:** a spurious convergent zero in a 2-D run of a 1-D-average flow would break identity.
  - No fitted number, if the virtual-origin offset (below) is left out.
- **Constraints.**
  - R1 (velocity differences only) and R2 (distances, wall-shear topology) hold. R3: ξ comes from geometry and flow.
  - R5–R7 hold: the bound only lowers l, and near the floor PT's κd·τ̂^p is smaller.
  - R8: jets and wakes are untouched. R10: defined on all five separated rows; the cylinder and the NACA 4412 trailing edge get detachment points.
  - It resembles #40/#44 (lip-distance and lip-owned forms; D43's lip-owned ω-cut-off forms are broken). It escapes them because it is not ownership, and its slope is the closure's own with a ΔU/U_c factor. Note, though, that its x/H 1–4 spread (2.1×) is worse than #40's plain lip distance (1.66×) unless a virtual origin is added.
  - It is algebraic in ξ, not a transported or relaxed length, so it avoids the streamline-lag and relaxation negatives (Results 14, 15, 41, 48, 50; #89) and D44's front law (#55).
  - **Weakest points:**
    - The early-x offset: measured l ≈ 0.018–0.021 H + slope·ξ (D&S α 0 and α 6), so the bound is 1.1–2.9× too short at x/H 1–2.
    - Smooth separations (hump, curved step, hill) grow 1.9–2.6× faster than the closure's mixing layer, so C2 would make their bubbles too long.
    - The carried-over upstream turbulence above the new layer (l_meas 0.06–0.13 H at y/H 1.15–1.5, x/H 1–2, 11–23% of peak stress) is clipped 2–7× unless the support restriction of item 4 is implemented.
- **Screen (frozen).** Kill unless measured/bound is in [0.6, 1.6] at ≥ 4 of 6 D&S stations at x/H 1–4, and the hump and curved-step medians are within 1.6× of the D&S median.
- **Screen result (SG). Survived, marginally**, as given in the summary.
  - Le-Moin-Kim x/h 4: 1.21. Confirmatory runs on unread flows (reported only): D&S α 6 gives 2.86–1.19; the hill gives 4.79–2.71.
  - With D86's G instead: D&S α 0 1.21–0.58, α 6 1.51–0.63, hump about 0.92, curved step about 1.14, hill 2.53–1.43.
  - Post hoc fits of l = a + bξ (slopes.log): b over the closure's slope is 1.02 (D&S α 0) and 1.08 (α 6), with a = 0.018 and 0.021 H; it is 1.87 (hump), 2.50 (curved step) and 2.63 (hill), with a ≈ 0.
- **Cheapest next screen (data only, not run).** Does the smooth-separation excess track the strength of the pre-existing APG outer crest? Measure the crest contrast just upstream of separation on the hill (Krank x/H 0.05) and on Bentaleb x/H < 0.8, against the growth ratios 2.6 and 2.5. Write the prediction before running.

CANDIDATE 3: strain-valley lobe ends (C3)
- **Mechanism.** Where two shear layers meet (the new layer under the old boundary layer), |∂U/∂n| should have a trough. Ending D86's lobes at troughs as well as sign changes would give the new layer its own lobe, so PT's H(b−, b+) would use its own ends.
- **Field form.** Interior minima of |S| on the chord join D86's terminators. **Constants:** a depth threshold (chosen).
- **Constraints.** Identical where strain is monotone (ZPG). Same R-profile as D86.
- **Screen (frozen).** Survive only if a valley with min/crest < 0.7 lies between the crest and y_1% at ≥ 2 of x/H 1, 1.5, 2, 2.5.
- **Screen result (SG). Killed:** 0/4. The old layer's strain falls monotonically from the new crest, so the new layer is not a separate lobe in the mean strain.

CANDIDATE 4: velocity-span stress cap (C4)
- **Mechanism.** Prandtl's free-shear argument (1942): the eddy velocity cannot exceed a fixed fraction of the velocity difference available to its lobe. The cap |τ| ≤ C4²ΔU_lobe² is equivalent to l ≤ C4·ΔU_lobe/|S|.
- **Field form.** ΔU across D86's lobe. **Constants:** C4 (chosen or fitted).
- **Constraints.** Wall rows are inactive (u_τ/U_e 0.039–0.049).
- **Screen (frozen).** C4 = the maximum of √τ/ΔU over the mixing layer, wake, wall jet and ZPG. Kill unless capped/measured is in [0.6, 1.6] at ≥ 4 of 6 stations.
- **Screen result (SG). Killed:** the wake sets C4 = 0.207, and capped/measured is 2.57–2.83 at x/H 1–2.5, giving 1/6 in the window. The mixing layer reads 0.107, the jet 0.153 and the wake 0.207: the same per-flow obstruction as C1.

CANDIDATE 5: detachment-gated crest width (C5)
- **Mechanism.** C1's length (closure's own l_c/δ_h = 0.110 times the new layer's measured half-width) applied only inside C2's detachment support. That keeps every non-separated row identical and avoids C1's APG and wake problem.
- **Field form.** As C2 items 1–4, plus δ_h from C1.
- **Constants.** 0.1101 (derived, closure's own); ½ level chosen.
- **Constraints.** Identity as C2.
- **Blindness.** Formulated after S1 had shown D&S/hump/curved-step ratios of 0.98–1.20, so it was screened only on unread flows.
- **Screen (frozen addendum).** Kill unless C_own·δ_h/l_pk is in [0.7, 1.4] at ≥ 7 of 10 stations (D&S α 6 and Krank hill).
- **Screen result (SG). Killed (6/10).** Sharp steps pass every defined station (0.97–1.29). The hill fails (0.56–0.78) because its layer is "wider-eddied" (l/δ_h 0.14–0.20).

RANKING (chance of surviving the next screen × rows it could move)
1. **C2.** It is the only formal survivor, and on sharp lips its slope is the closure's own mixing-layer slope within 2–8%, with no fitted number. It could move the step row. Its sign is uncertain without the virtual origin: the early length becomes too short where it is now too long (A85.8 would then predict x_r long). It probably pushes the hump and hill the wrong way. Before any derivation, two things must be settled:
   - the origin offset, derived from the incoming layer at the lip, not fitted;
   - the smooth-separation 2× excess.
2. **C5.** Killed narrowly. It is the same physics as C2 on sharp steps. Keep it as the record that sharp-step layers carry the closure's own l/δ_h.
3. **C1, C4, C3.** Killed. Their common lesson: no width- or ΔU-scaled bound with one constant separates the step from the jets and wake (mixing layer 0.11, jet 0.18, wake 0.21). The step needs a non-local origin (C2's detachment set), not a local shape test.

Unresolved fork for the coordinator: **sharp-lip layers match today's c, while smooth separations come closer to D86's c′ (C2's growth ratio about 0.92–1.14 on hump and curved step, but still 1.4–2.5 on the hill).** Adopting D86 changes C2's bound by 1.9×. Any C2 derivation must fix which closure it is consistent with.

PAPERS (cited from memory or from the repository's records; I did no web search and read none of them for this report)
- Prandtl, L. 1942, "Bemerkungen zur Theorie der freien Turbulenz", ZAMM 22, 241–243 (no open copy known).
- Launder, B. E. & Spalding, D. B. 1972, *Lectures in Mathematical Models of Turbulence*, Academic Press: the per-flow l/δ table (no open copy).
- Lighthill, M. J. 1963, "Boundary layer theory", in Rosenhead (ed.), *Laminar Boundary Layers*, OUP: separation lines from wall-shear topology.
- Tobak, M. & Peake, D. J. 1982, Annu. Rev. Fluid Mech. 14, 61–85; NASA TM-81169 (1979) on NTRS (search "Tobak Peake topology").
- Brown, G. L. & Roshko, A. 1974, JFM 64, 775–816: mixing-layer growth ∝ λ.
- Morel, Torda & Bradshaw 1973 and Rudy & Bushnell 1973, NASA SP-321, https://ntrs.nasa.gov/citations/19730019426 (already in the register via D86).

Data (all already registered):
- Driver & Seegmiller 1985
- Greenblatt et al. 2006
- Bentaleb et al. 2012
- Le, Moin & Kim 1997
- Krank, Kronbichler & Wall 2018
- Mehta 1991
- Gutmark & Wygnanski 1976
- Wygnanski, Champagne & Marasli 1986
- Eriksson et al. 1998
- Schlatter & Örlü 2010
- Bobke et al. 2017
