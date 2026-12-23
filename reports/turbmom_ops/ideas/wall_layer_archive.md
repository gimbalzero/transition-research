# What our archive says on the inventors' picture (Ruth, 2026-12-23)

*Verbatim. Facts, no verdict.*

LIBRARIAN REPORT  commit=58175d5
Paths are under reports/turbmom_ops/ unless they start with R.

**1. Strength set further out.** I found no SAME FORM as "length or velocity × √τ at y+ 51-53".

| Form (where) | Formula | First-order fall (channel; pipe) | Status |
|---|---|---|---|
| Marta (a); Idris 1a | × τ(H)^½, H 53 or 51 (Marta: at max(y, H)) | H/2 = 26/Re_τ; same in pipe | untested (b1d/versions.md 54, 60) |
| Marta (b); Idris pipe factor | extra sweep or (1−H/R)^0.2 factor | pipe about 40; 36 | untested |
| S-DAMP-3/4 (ideas/v2_low_re_damping.md §8) | κd(r*/r_w)^q τ*^0.639 [1−exp(−d√τ*/A)]; starred at y_e, where d√τ=A≈25; local above y_e | about 29, less where damping ends; about 38 | judged negative |
| Candidate 3 (ideas/inventor_low_re_density_2026-12-23.md) | u²−L²∇²u²=\|τ\|, L=Aν/u_τ | u² about 25, so u about 12 | paper, author rejected |

The 26, 36, 40 and 12 are my arithmetic. Measured fall: 24-31 (channel), 30-40 (pipe) (§8). Judge: nearly height-uniform only up to Re_τ≈180 (judge/v2_low_re_audit.md).

Other relatives:
- Damping-only stress at y+11.8 (Cebeci) or an implicit edge (Nickels): prior_art_reports/low_re_damping_before.md.
- R81 F3, stress at y+=A in the damping only, a priori on adverse-gradient layers: not selected.
- R80 C1/C2, maximum or mean stress from wall to y: negative a priori.
- R13, mean over [y,(1+c)y]: boundary-layer deficit not removed.
- R35, Helmholtz-smoothed stress: see below.
- Mean stress over 0 to 2d: rejected at the channel centre, on paper (ideas/inventor_unequal_walls_2026-12-23.md).

**2. By flow**
- **Pipe 361/550/1000, friction** (off-row):
  - S-DAMP-3: −3.2/−2.9/−1.8% (version 1: −0.6/−1.3/−1.0).
  - S-DAMP-4, refit A=24.9: −2.5/−2.3% at 361/550; held its line at 1000.
- **Flat plate:** S-DAMP boundary-layer line held. Stress at y+25 is 2-3% down at Re_τ 252, while the measured length is unchanged (§8).
- **Thin inner cylinder:** S-DAMP-4 inner wall, radius ratio 0.1: −32.7/−18.5% (version 1: −5.5/−5.8). The judge notes the geometric-fall explanation is untested.
- **Zero-friction wall:** S-DAMP not solved (§14). R35 has such cases; numbers left out.
- **Couette:** S-DAMP equals version 1 by construction. No fall is measured there (judged, ideas/buffer_layer_uniform_fall.md).
- **R35 and R80** also cover pipe, Couette, plate, annuli or frictionless walls. Those entries may be scored rows; the coordinator must decide on quoting them.

**3. rτ in place of τ**
- R02 tried τr/R as version 1's pipe stress factor, not as a strength at a height. It overshot and made the profile worse; numbers left out.
- Candidate 3's flux variant (paper): fixes the cylinder, gives the pipe twice the channel's effect.
- Marta proposes averaging rτ and did not compute it.
- b1d/thin_inner_cylinder.md has (rτ/r_wτ_w)^p as algebra only.

**4. Smoothed shear in the mixing length.** I found no solve or test of this form.
- Nearest: lines/nonlocal/STATE.md S3/S4. ν_t = c(w/2)σ_U, the velocity spread over [y−s,y+s]. Screen-grade: the data-implied s≈0.96y near the wall; the flow-set span was dropped, and no single scale collapsed the span.
- R35 smooths stress, not shear, with reach proportional to eddy size; one constant. It helped the wall jet and part of the annulus. Plain smoothing damaged the channel; mirror subtraction was needed.
- Elliptic relaxation of stress redistribution (lines/wildcard, I17): failed 3 of 4 lines, screen-grade.
- Lags found are streamwise (R81 F5).
- ideas/v2_wall_layer_shape.md: no smoothing. Its N1 (unjudged; the judge found the same overshoot) says any D≤1 is wrong at y+60-100 for κ≤0.401.
- b1d/v2_inner_length.md: no smoothing; judged, stopped as a version 2 guide.
- prior_art_reports/log_layer_dip_before.md: I saw no smoothing closure in keyword hits.
- Idea 11 (ideas/v2_ten_ideas_b.md) averages the local law over slow stress fluctuations, not over distance. Length at y+60-100 rose 0.5%, against 5-8% measured.

**5. Smallest eddy, hierarchy**
- **Idris 2a's size condition H√τ(H)=N has the SAME FORM as S-DAMP's edge d√τ=A** (N=42.6 against about 25). The use of it differs. S-DAMP's onset is Re_τ 65.5, and the chosen edge value moved friction by 12-16 points (§§11, 15).
- ideas/v2_p3_integral.md: eddies of height h, shear averaged over their height. Not run; shape G is fixed by nothing.
- ideas/scout_2026-12-16_wall_offset.md: lowest self-sustaining coherent state (prior art N2). I found no run.
- Attached-eddy superposition: prior_art_reports/I23_eddy_superposition.md (N1); D37 H1-H3, stress algebra only.

**Searched:** "driving eddy/S-DAMP", "stress at y+/edge/launch", "tau_max/averaged stress/Helmholtz", "r*tau/momentum flux", "smoothed or averaged shear/elliptic/lag/window/Hamba", "smallest eddy/self-sustaining/attached/hierarchy/onset".

**Not searched:** scores files, run pages, barred data, hyptran, logs, most validation scripts, web. I did not check verification.md status beyond finding no hit for R13, R35, R80, R81.
