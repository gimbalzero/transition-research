DISCRIMINATOR REPORT  mode=DESIGN  commit=8378521
CLAIM: per-region a-priori torque errors E and E_N for SA, k-ω 2006 and WJ-EARSM on the Xiao hills and the Coleman bubbles, measured against an identity-based E_noise. The claim says which part carries the error and that the closures rank the same way in both geometries.

RIVALS (each could give the same headline):
A. The claimed mechanism: the closures' constitutive errors.
B. The evaluation mode sets the number.
   - F transports the closure's scalars on a mean field that is not the closure's own.
   - In O, k-ω is exactly 0.09k²/ε with a limiter, i.e. one C_μ Boussinesq model, nothing specific to k-ω.
C. DNS sampling noise, amplified by the differentiation.
D. Region artefacts.
   - In 8 of the 29 cases (α=0.5) the columns span the crest bubble, which is 0.52-0.68H long with columns 0.02-0.045H apart. The other cases span the main bubble with columns about 0.2H apart, so cells differ about 7× in width.
   - In tall domains the shear region reaches y≈2.2-2.45H.
   - Recirculation has 7-9 cells per case for α=1.5, and the small rms I_T,d inflates E.
E. The identity floor is biased (detail under RESIDUAL AMBIGUITY).
F. The cases are correlated. Changing L_y barely alters the recirculation cells (α=1.5: 7/7/7). There are at most about 11 independent α×L_f geometries, and the α=0.5 cluster moves the medians.
G. Low Re and the near-wall data.
   - Re_t = k²/(νε) in the recirculation cells is 57-430 for α=0.5 and 400-1650 for the others. SA's f_v1 and WJ's viscous τ bound can switch on.
   - F inherits the immersed-boundary (IB) first fluid points, which the data README calls unreliable.
H. The EARSM's N follows k (F mode) or τ=k/ε, not its anisotropy function.
I. Level and alignment are confounded. For a Boussinesq model both N and R12 scale with ν_t, so E and E_N cannot tell a ν_t-level error from misalignment. The tool has no R12 grade.
J. Cell scale. Coleman cells are δ/5 by 0.1Y and hill cells 0.2H, so E differs between geometries through filtering, not physics.
K. Doing well a priori does not imply doing well a posteriori, and the reverse.
L. Coleman specifics.
   - The statistics are "locally averaged in x" (source README), which is a nonlinear commutator in U·∇Ω.
   - Only ν⟨ω'ω'⟩ is committed; it is not ε.
   - B and C share one geometry, so A-C are two geometries.
   - F needs an inflow ν̃/k/ω and a new transpiration boundary condition.

DISCRIMINATING RUNS (in order; each changes one thing; same tool commit; paired per case):
R1, manufactured fields with the real column layout.
- Inputs:
  - E1: the exact field.
  - E2: U,V from ψ+δψ, with δψ = 0.01·sin(2π(x−x_sep)/L)·sin(π(y−y_w)/(y_top−y_w)) and the stresses left exact.
  - E3: the stresses ×(1+0.05ξ), ξ~N(0,1) per point, with U exact.
  - E4: the a=8 layer at s=1 and s=2.
- Rival E (cancellation): E_noise on E2 ≥ 0.05. Each edge flux ΩU exceeds the net torque by about L/Δx ≈ 10-20 (main bubble), so δU of 1% becomes about 10%; ±2×.
- A valid floor: E2 ≤ 0.02, E3 responds, and the E4 ratio s2/s1 is about 1.
- If E2 dominates, E_noise measures the precision of the mean velocity, not the stress noise.

R2, E_noise on real data at s=1, s=2 and ystep 2, also reporting C = rms(edge flux)/rms(net) per region.
- Truncation predicts s2/s1 ≈ 3-4. Data inconsistency predicts about 1 (±0.3).
- Coleman: Ω from the committed Omega_z versus V_x−U_y. A difference beyond truncation means rival L.

R3, code-to-code check: Xiao alph10-9-3036 (the standard hill, Re 5600) against Krank 5600 at x/H 1, 2, 3, 4.
- Formula: J = [R12,y]_{y1}^{y2} and [N]_{y1}^{y2} on 0.2H cells from wall+0.05 to y_Umax. Xiao is interpolated linearly in x between columns. E_cc = rms(J_X−J_K)/rms(J_K).
- My prior is E_cc 0.1-0.3 (factor 2). Profile differences are 1-6%, and the jumps amplify them 3-5×.
- A valid floor predicts E_cc ≤ 1.5·E_noise. Rival C (consistent finite-sample or code noise) predicts ≥ 2·E_noise.

R4, mode O decomposition (no solver), for each closure:
- (a) as published;
- (b) ν_t→c·ν_t, with one c per region and geometry by least squares on R12;
- (c) E_R = rms(I_R,c−I_R,d)/rms(I_R,d), with I_R = I_yy−I_xx;
- (d) EARSM with β4=0;
- (e) k-ω without the limiter.
- Rival I: (b) lowers E_N by more than 2·E_noise. Alignment: (b) stays within 2·E_noise of the oracle's E_N.
- Rival H (τ): (d) within 2·E_noise of (a) means the anisotropy term carries nothing.

R5, splits, reported separately: the α=0.5 cluster against the main bubbles, and cells with Re_t<400 against >400. Statistics are a cluster bootstrap over the α×L_f groups.
- F/G: the cluster orderings differ, or the 29-case median follows α=0.5.
- A: the same ordering in every cluster.

R6, cell height 0.1/0.2/0.3H on the hills and δ/7.5 / δ/5 / δ/3.3 on Coleman. Rival J: the ordering flips or E moves by more than 2·E_noise.

R7, mode F against O for k-ω on the same cells, plus the near-wall substitution U(y) = U(y_w+0.05)·(y−y_w)/0.05 below 0.05H.
- B: |E_F−E_O| > 2·E_noise.
- G: the substitution moves recirculation E_F by more than 2·E_noise.

CONTROLS AND BASELINE:
- The exact closure must give E=0.
- Zero-stress row: E≡1, E_N≡1. Note that the oracle's recirculation E of 1.4-2.6 is already worse than zero torque.
- Thin-layer row: N=0 with the DNS R12.
- The oracle row, with the mask-sensitivity table.
- The Coleman upstream ZPG region (x<−2.5) must show E_noise no larger than in the bubble.
- Every E is stated as a paired per-case difference against these rows, at the same tool commit. SA and k-ω are themselves the scorecard standards.

UNNECESSARY OR UNSUPPORTABLE IN THE PLAN:
- Stage-1 F on 3 cases: graded() returns NOT EVALUATED below 5 cases, and the three alph10-*-3036 cases are one hill.
- "Same ordering across closures" mixes modes: SA is F only and the EARSM O only. Each mode has two closures, so the ordering is one sign per region.
- Statement 2 (N versus ν_t level) needs R4(b,c). Without them it cannot be stated.
- Coleman F (new boundary condition, inflow ambiguity) is costly and artefact-prone; defer it.
- Coleman O uses ν⟨ω'ω'⟩ for ε. Case C eps_k exists only in an uncommitted TMR file.

RESIDUAL AMBIGUITY:
- The identity is closure-free but it is not a noise floor; it is a consistency check.
  - It cannot see sampling error that is consistent within one finite average: a finite-time, span-averaged field satisfies its own mean equations up to the drift term.
  - It is inflated by the convective-flux cancellation and by the precision of U.
  - It includes Coleman's x-averaging commutator, the discrete continuity error Ω∇·U, and any numerical dissipation Incompact3d adds (not checked).
  - It is therefore neither an upper nor a lower bound. R1-E2, R2 and R3 would show it is not a floor.
- K (a priori against a posteriori) is not separated by anything here. A posteriori k-ω/SA runs on alph10-9-3036 (rans2d_curv supports periodic x) against Krank and Xiao would address it.
- Xiao reattaches at 4.39 and Krank at 5.03 (the Xiao value is from u at 0.02H). A second Xiao-family code would be needed to separate IB resolution from physics.

SEEN:
- Cell census via TS.cells with the exact closure: recirculation 7-32 and shear 21-112 cells per case.
- Bubble lengths and column spacings from read_phx: α=0.5 crest cases L 0.52-0.68, dx 0.021-0.045.
- Re_t ranges, read_phx (uu+vv+ww, diss).
- Krank versus Xiao rms profile differences (y<2): U 0.017-0.029, uv 0.0003-0.0020 against a maximum of 0.03-0.04, N 0.0008-0.0021 against 0.036-0.046.
- No closure was evaluated.

NOT CHECKED:
- Xiao numerical dissipation and SVV.
- Coleman averaging width.
- Whether rans2d takes a transpiration boundary condition.
- WJ table values.
- The magnitude of the viscous flux near walls.

Files:
- /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/PLAN_torque_reference.md
- /home/user/transition-research/reports/turbmom_ops/lines/cleanslate/torque_score/torque_score.py
- /home/user/transition-research/data/periodic_hills_parameterized_xiao2020/README.md
- /home/user/transition-research/data/periodic_hill_krank2018/read_krank.py
- /home/user/transition-research/data/separation_bubble_coleman2018/README_source_cases_A_C.txt