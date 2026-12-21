# B1D 1-D solver: state

## HANDOVER (PAUSED by the coordinator, 2026-12-21 about 20:20 UTC; owner paused all work)

**Status.** Orientation only. No code, test, log or validation exists yet. No model was solved. Resume on the
coordinator's message. Branch `claude/b1d-solver-1d`, from main 9bf9902. The b1d-su2-f1f2f6 branch was not read.

**Items for the coordinator (benchmark definition).**
1. **Compressible channel C_f (4 rows).** `rows.json` takes the file header (CH15A 0.006080). The same file's profile
   gives 2 tau_w/(rho_b u_b^2) = 0.00779, also in `validation/turbmom_compressible.log`. The header is 0.78 (CH15A-C)
   and 1.40 (CH3) of that. The pipe headers agree with it. The paper (Modesti & Pirozzoli 2016) was not read, so the
   header's definition is unknown.
2. **Rotating flows, vorticity frame.** S-A and SST use vorticity: absolute (inertial, as SU2's absolute-velocity
   formulation) or relative to the rotating frame changes their answers. Plan: an option, default absolute.
3. **Rough channel Delta U+.** No rule says where a model's Delta U+ is read (which y+).
4. **k-omega rough wall.** Wilcox 2008 Eq. 15 is stated for k_s+ up to about 400; Nikuradse rows go to about 3000.

**Model forms read (use these).**
- SU2 source `/opt/su2/src-patched-haswell` (if the container keeps it); patch `tools/su2_patches/0002`.
- S-A: f_t2 (c_t3 1.2, c_t4 0.5), c_v1 7.1, S~ = Omega + Sbar with the c2 0.7 / c3 0.9 fix when Sbar < -c2 Omega,
  floor 1e-10, r <= 10. No density in the nu~ equation.
- SA-rough: d = d + 0.03 k_s everywhere; chi = nu~/nu + 0.5 k_s/d in f_v1 and f_t2;
  f_v2 = 1 - nu~/(nu + nu~ f_v1); wall d(nu~)/dn = nu~/(0.03 k_s).
- k-omega 2006: omega^ = max(omega, 7/8 S/sqrt(0.09)); mu_t = rho k/omega^; P_k = min(mu_t S^2, 20 b* rho omega k);
  P_w = 13/25 rho S^2 omega/omega^; diffusion with rho k/omega (s* 0.6, s 0.5); cross term 1/8 when positive;
  beta 0.0708 f_beta (f_beta = 1 in all these 1-D flows).
- Rough k-omega: omega_w = u_tau^2 S_R/nu; S_R = (200/k_s+)^2 for k_s+ <= 5, else
  100/k_s+ + [(200/k_s+)^2 - 100/k_s+] exp(5 - k_s+) (Wilcox 2008, Eqs. 14-15).
- SST: SU2 V1994m + VORTICITY. P_k = min(mu_t Omega^2, 20 b* rho omega k); P_w = alpha rho Omega^2;
  mu_t = rho a1 k/max(a1 omega, Omega F2); CD floor 1e-20; alpha = beta/b* - s_w kappa^2/sqrt(b*).
- SST rough: SU2 `CTurbSSTSolver.cpp` about line 500 (WILCOX1998); not yet read in detail.
- Free stream: section 6 of the design.
- F6: DNS files give Pr 0.71 (README) and Sutherland with T_w about 268 K (fit to the mu column). Channel column 11
  is sqrt(rho/rho_w); pipe column 11 is rho/rho_w.

**Planned build.** `src/turbmom/b1d.py`: one finite-volume Newton solver on [a, b] with metric r^m and a mapped
wall-clustered grid; k-omega and SST solve phi = omega^(-1/2) (linear at a smooth wall, phi(wall) = 0), so the wall
condition needs no first-node value. Order: channel, pipe, open channel, Couette, Couette-Poiseuille, then the rest.
