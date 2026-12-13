# Independent replay of LOOPB3 and LOOPB4 (subagent report, stored verbatim, 2026-12-13)

Replay report, line B LOOPB3 and LOOPB4. HEAD was b7bbd5e and the line B directory was clean (only untracked fpB6_* files, which I ignored). Outputs are in /tmp/claude-0/s/097850997867/scratchpad/replay2/ and my check script is /tmp/claude-0/s/097850997867/scratchpad/replay2/chk/indep.py.

1. Rerun: REPRODUCED.
- fpB3_active_ratio.py exits 0 and its stdout is byte-identical to fpB3_active_ratio.log (diff is empty).
- fpB4_localised_foot.py exits 1 (by design) and its stdout is byte-identical to fpB4_localised_foot.log. The run took about 1.8 minutes on 4 cores with OMP/OPENBLAS threads set to 1.

2. Commit order: CONSISTENT, with one caveat.
- 98d5768 (10:23:50) adds only LOOPB3_FREEZE.md and LOOPB4_FREEZE.md.
- 653dc7b (10:25:31) adds fpB3 .py and .log. e2e16f1 (10:28:28) adds fpB4 .py and .log plus NOTES_B and REPORT.
- Neither freeze file has a commit other than 98d5768 (all refs), and `git diff 98d5768 HEAD` on them is empty.
- Caveat: the gaps are 101 s (fpB3) and 278 s (fpB4, whose run alone takes about 1.8 min here). Git cannot show whether the code was drafted, uncommitted, before the freeze. The claims "before any code" and "no row read" cannot be checked.

3. Scripts against freezes: CONSISTENT on every scored item. Small deviations:
- B3, Re_tau source: the freeze says "from the file header, else the largest y+". The script never reads a header. Pipe uses max y+ (1117, 1955, 3008, 5990, 12031; headers say 1132.2, 1972.0, 3027.3, 6007.9, 12054.6). The other flows use y+/(y/delta) of the last row (coue986 989 vs header 986; Cou1000 1033 = header; Cou2000 1975 vs header 2000; HJ2000 2004 vs 2003; BL 1271.5 = header).
- Effect of that deviation: on the files I checked by hand (pipe 1140 and 12000, coue986, Cou2000, both channels, BL 4060), using the header changes Pipe1140 from 0.7254 to 0.7242 (12 to 11 points) and leaves the others unchanged. No set crosses Re_tau = 900 either way, and no verdict changes.
- B3, other small items:
  - The extra window condition |y/delta| < 0.15 is equivalent to y+ < 0.15 Re_tau as coded, so it has no effect.
  - The script uses `<=` where the freeze says "within 10%" and "smaller than 0.07". No effect.
  - Sets are found by glob and scored by the computed Re_tau >= 900. The resulting 16 scored sets match the freeze list exactly (BL: 3030, 3270, 3630, 3970, 4060).
  - Constants 0.182 and 0.127, prediction 0.698, abs(uv), median, and the slope times ln 10 are all as frozen. uu/q2 and ww/q2 are printed in addition to what the freeze asked for.
- B4, all as frozen: s 0.32; lambda 0.228; d 0.274|dU/dy|; c* 1.648; y_h 0.5; w = y_h/2; N 200/300; directions 10x12 / 14x16 (Gauss-Legendre in ky/k0); Re = Re_tau = 5186 (computed from the last row of the LM file); window 0.042-0.15 averaged in ln y; limits 30% and 40%; target 0.465 = 0.422/0.907; S2 at Re 2e5, k0 12, centre, w 3/12; S3 tests the ratio only; variants as frozen; PASS gated on S1-S3.
- B4, unfrozen choices: S1 uses N = 128 (the freeze names no N). S2 integrates with |gradient(y)| weights. U'' is the derivative of the spline of the file's dU/dy. The LM file ends at y/delta = 0.9990, so the spline extrapolates slightly to the centreline.

4. fpB3 file parsing: CONSISTENT. My own medians agree with the log to 3 decimals:

| File | Columns used | Median -uv/vv (mine) | Log |
|---|---|---|---|
| Pipe_profiles_Retau1140 | y+, u_r^2 (radial, already squared, not squared again), u_z u_r (positive, abs taken) | 0.7254 | 0.725 |
| Pipe_profiles_Retau12000 | same | 0.6952 | 0.695 |
| coue986.dat | y+, v'+ (r.m.s., squared), u'v'+ (covariance, -0.999 at centre) | 0.7668 | 0.767 |
| Cou2000.16pi.avg.txt | y/h, y+, v'+ (r.m.s., per header), uv'+ (covariance, -1.006); 8th column dU/dy+ unused | 0.7502 | 0.750 |
| hoyas_jimenez_Re2000.prof | col 1 y+, col 4 v'+ (r.m.s.), col 10 uv'+ (covariance, despite the prime) | 0.7395 | 0.739 |
| lozano_jimenez_Re4200.prof | same | 0.7507 | 0.751 |
| vel_4060_dns.prof | y/delta99, y+, vrms+ (squared), uv+ (covariance) | 0.7046 | 0.705 |

- In every file the wall-normal component is used (not the spanwise one), and the sign of uv is handled by abs.
- For the boundary layer, y+/(y/delta99) equals the header Re_tau, so the window is 0.15 delta99 as frozen. Point counts match the log.

5. fpB4 operator: CONSISTENT, no discrepancy found.
- v equation: I derived the force term from f = -d u and grad.f = -d'v. It comes out as -[d D^2 v + d' Dv - K^2 d v] = -[D(d Dv) - K^2 d v]. The code is `damp_v = d D2 + d' D1 - k2 d`, subtracted inside M^-1, with K^2 = kx^2 + kz^2.
- eta equation: `-diag(d)`, as in Y1. The coupling term is -i kz U' v, with eta = i kz u - i kx w.
- Profile: in the lower half the code sets dU/dy = sign * U'(xi) with xi = 1 - |y|. It also has U'' = U''(xi) and d' = 0.274 * sign * U''(xi) * sign(U'). All three are correct for the symmetric profile.
- Forcing projection: the v-equation forcing is M^-1[-k^2 f_v - D(i kx f_u + i kz f_w)], which equals laplacian(f_v) - D(div f). The eta forcing is i kz f_u - i kx f_w. The envelope is differentiated on the full grid, walls included. Both polarisations are perpendicular to k and averaged with 1/sqrt(2).
- Velocity recovery: u = (i kx Dv - i kz eta)/k^2 and w = (i kz Dv + i kx eta)/k^2. I checked that this satisfies continuity and reproduces eta. -uv = -Re(Cu X Cv^H).
- The Lyapunov solve L X + X L^H = -B B^H puts the damping inside L, which matches the freeze's (L - d) form. Clamped D4 is applied (Trefethen's construction).

6. Numbers in NOTES_B.md and REPORT.md: CONSISTENT. I found no numerical mismatch. Interpretive points and stale text:
- All table values match the logs: the B3 per-flow means and errors, Re_tau ranges, 9.9%, -0.021, +0.053, 15 of 16 above the prediction, Couette 507 at +15% and channel 550 at +12%, Couette vv/q2 0.117, and BL ratios near 0.53/0.185/0.28/0.13.
- LOOP4 values 0.511/0.182/0.306/0.127 match fpB1_wall_modes.log.
- B4: 1.07, -0.286, -0.306, +130%, -68%, -27%; variants 1.00-1.04 with slopes -0.14 to -0.65; rho_uu 0.62/0.12/0.03; S2 1.8%; S3 4e-4.
- "S1 to 8 digits": the printout agrees to 8 decimals, but the test's tolerance is 1e-6.
- Re_tau ranges quoted for pipe (1117-12031) and Couette (989-1975) are the computed values, not the header values the freeze names.
- "Ratio 1.0 to 1.07 in LOOPB2, LOOPB4 and every variant": LOOPB2's c* = 3 variant is 0.986, so the claim holds only after rounding.
- Mechanism claims not tested by fpB4: "isotropic births is the better-supported culprit" and "the foot is the pressure-driven image field, no lift-up". No non-isotropic birth and no pressure or lift-up split was run.
- REPORT "Broke: ... neither choice works" rests on LOOPB2, which used a different (plane-wave) eddy model. The home rate was never tried inside the LOOPB4 operator; the REPORT's own next step 2 says so.
- REPORT line 108, "LOOPB3 and LOOPB4 were not replayed", is now out of date.
