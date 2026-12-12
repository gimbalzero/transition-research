# HUNT follow-up: is the hump separated-layer stress set locally by the strain? (2026-12-12, main 1cf794b, full 2-D PIV)

Verbatim discriminator report. Scratch scripts copied to reports/turbmom_ops/discriminator/scripts/hunt_hump2_*.py (screen-grade, not validation scripts).

DISCRIMINATOR REPORT  mode=HUNT  commit=1cf794b

ASSUMPTION: in the hump separated layer, −uv is set locally by the full mean strain, so uv advection and transport are small next to production.

Method: all screen-grade, data only. d is measured to the TMR wall row, the same as before. R = sqrt(−uv)/|S|/(κd) with S = ∂U/∂y + ∂V/∂x. Derivatives use the curvilinear chain rule on each region's own (j,i) grid. That handles region 1's tilted grid: there the 2-D continuity residual is 1-2% of ∂U/∂y. Derivatives never cross a seam. I smoothed with 0-2 passes of a 1-2-1 kernel and averaged over 5 adjacent columns. P12 = −(uu ∂V/∂x + vv ∂U/∂y), negative where uv < 0. A = U∂uv/∂x + V∂uv/∂y. A/P < 0 means |uv| decays along the path (more stress than local production supports). A/P > 0 means |uv| grows (lag). Ratios are integrated over the half-peak band. Seams: in the 2/3 overlap (x/c 0.955-0.961), band-integrated A/P differs by 0.01-0.08 between the two cameras. Pointwise A differs by 1-1.9 times its own rms, so pointwise A/P is noise and only band values are used.

ESTABLISHED
1. The full strain does not remove the excess. Peak R_S against the ∂U/∂y-only value (ns=1):
   - x/c 0.70: 0.18 vs 0.18; 0.72: 0.16 vs 0.15; 0.80: 0.17 vs 0.17; 0.90: 0.29 vs 0.26
   - 1.0: 0.53 vs 0.52; 1.05: 0.67 vs 0.67; 1.1: 0.67 vs 0.71; 1.15: 0.83 vs 0.89
   - 1.2: 1.35 vs 1.27; 1.3: 1.06 vs 1.16

   Lower-flank maximum R_S against ∂U/∂y-only:
   - 1.0: 1.59 [1.39-1.76] vs 1.41
   - 1.05: 1.83 vs 1.59
   - 1.1: 1.89 vs 1.86
   - 1.15: 2.19 vs 2.23
   - 1.2: 2.46 vs 2.43

   Smoothing changes these by 5-10%. Since ∂V/∂x is opposite in sign to ∂U/∂y at 1.0-1.05, the full strain raises R there by 13-15%.
2. The streamline frame is not usable in the flank at 1.0-1.05. The flow angle there is −25° to −80° near the dividing streamline, and −u_s u_n changes sign while S_sn does not (x/c 1.05, d 0.028: −5.6e-3 against +3.9). In that frame R falls to 0.46 (1.05) and 1.07 (1.1). It stays above 1 from 1.15 on: 1.67, 1.93 (1.2), 2.00 (1.3).
3. uv advection, band-integrated, mean [column range]:
   - Separation region 0.68-0.72: flank +0.02 to +0.21, peak +0.15 to +0.20, upper flank +0.33 to +0.60. Stress grows along the path, i.e. it lags. Assumption holds near the peak, R ≤ 0.36.
   - Layer 0.8-0.9: |A/P| ≤ 0.29.
   - Lower flank: 1.0 −0.11 [−0.16, −0.06]; 1.05 0.00 [−0.06, +0.02]; 1.1 −0.10 [−0.13, −0.06]; 1.15 −0.24 [−0.31, −0.12].
   - After reattachment: 1.2 flank −0.51 [−0.78, −0.16], peak −0.30. At 1.25-1.3, −0.28 and +0.03 (noisy).
4. History along streamlines (ns=1 interpolation): flank streamlines plunge toward the wall near x/c 1.05-1.11. On the one from (0.90, d 0.080), ν_t = −uv/S stays at 15-34e-4 while d falls from 0.080 to 0.019. R rises from 0.3 to 1.9 with |A/P| ≤ 0.2. The eddy viscosity follows the fluid, not d.
5. Where R grows in the flank: R_S² = [−uv/vv]·[vv/(Sκd)²]. From the peak into the flank, −uv/vv falls only from 0.7-0.85 to 0.55-0.65. sqrt(vv)/(|S|κd) rises from 0.6-0.7 to 2-3. The near-wall vv stays at shear-layer level while S·d falls.
6. Energy advection, with k = 0.75(uu+vv) (assumes ww = (uu+vv)/2, about ±10% on the ratio): Ak/Pk in the flank is −0.40 (1.0), −0.22 (1.05), −0.52 (1.1), −0.74 (1.15) and −1.38 [−1.63, −0.91] at 1.2. Upstream (0.70-0.90) it is +0.2 to +0.4.

ANOMALIES (ranked against a band-integrated noise of about 0.08)
1. x/c 1.2 (after reattachment): A/P = −0.51 and Ak/Pk = −1.4. The assumption fails literally, by about 6σ (2σ at the column extreme). This is history: the stress decays from upstream. Data file PIV_noflow_4all.dat.
2. Lower flank at 1.0-1.1: R_S 1.6-1.9 with A/P between −0.11 and 0. If mean advection supplied the excess in a linear-relaxation budget, A/P would need to be −(R²−1) = −1.4 to −2.6, or −0.6 to −1.0 with isotropisation-of-production C2 = 0.6. That is 5-30 times what is measured. So mean uv advection is not the cause. Neighbour (step, profiles_alpha0.csv, x/H 4-8 flank): triple-velocity uv transport T12/P12 = −0.11 to −0.55 opposes production, i.e. it removes stress from the flank. Tk/Pk = −0.3 to −0.9.
3. Streamline-frame counter-gradient at 1.0-1.05: linear eddy viscosity gives the wrong sign there, a generic normal-stress anisotropy effect amplified by the 30-80° streamline turn.
4. Upper flank at 0.70-0.72: A/P +0.3 to +0.6, i.e. the layer is still developing.
5. x/c 0.66: A/P ≈ 1.1 and div/|∂U/∂y| = −0.52. This is an artefact of the lowest point near the slot, not physics.

RIVALS
- PIV uv error up to 20% (README.md:59), i.e. 10% on l. Too small for a factor of 1.6-2.4.
- Seams: quantified above. Stations 1.0-1.3 lie ≥ 4 columns inside their region.
- Resolution: flank points are 8-15 grid spacings off the wall. Window averaging would lower stresses, so R is a lower bound.
- 3-D effects: the 2-D continuity residual is 4-10% of S in the band (14% at x/c 1.0, column 66). That could bias A/P by about 0.1, not by 2x.
- Triple and pressure transport on the hump are unmeasured (main remaining gap).

VERDICT INPUT
- uv advection small against production: supported at 0.68-1.1, peak and flank (|A/P| ≤ 0.16 in the flank, ≤ 0.29 at the peak). Refuted at 1.15-1.2 (−0.24, −0.51).
- The local uv balance therefore holds in the flank, yet l is 1.6-1.9 κd. The "stress imported by transport" reading is disfavoured: mean advection is measured at about 0, and the neighbour flow's triple transport has the opposite sign. This is a hypothesis.
- The favoured reading is that the turbulence scales (vv, k, carried ν_t) are non-local while the uv-to-strain relation stays local, i.e. a too-short κd bound. Energy advection is not small.
- Overall: undecided as one statement; split as above.

RESIDUAL AMBIGUITY: hump triple moments and pressure transport (no committed data); spanwise data for 3-D effects; ww for k.

SEEN: scripts in /tmp/claude-0/s/755704392552/scratchpad/hunt_hump2/:
- field.py: loader, derivatives, d, R
- stations.py → st0.txt
- summary.py → summary.txt
- seam.py → seam.txt
- stream.py → stream.txt
- split.py → split.txt
- kadv.py → kadv.txt
- step_T.py → step_T.txt

All numbers above come from these.

NOT CHECKED: the 3/4 seam (a single overlapping column); misalignment of stress and strain principal axes; the steady-suction files; no solver was run.
