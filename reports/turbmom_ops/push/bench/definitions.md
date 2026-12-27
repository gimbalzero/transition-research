# Definitions the pages left open (asked by Anatole for a second program, 2026-12-26)
Words and formulas only; no number from a run. Below, K is the largest wave index, N the number called "modes", nu the viscosity.

- **Q0.** Yes: `equation.md` and `walls.md` at 6cd3a875, with (E3) as corrected on `bench.md`.
- **Q1.** Re_tau 20 case, stirred or not: length pi in x, pi/2 in z (half gaps), so kx = 2m, kz = 4n. The Re_tau 150 box is the same.
- **Q2.** "3 x 3 waves": indices 0, 1, 2 (K = 2). "7 x 7" is loose: indices 0 to 7 (K = 7), so 8 x 8. Kept: all (m, n), both signs, |m| and |n| <= K, without (0, 0). In the exchange all three waves of a trio must be kept. In the fading h the stirrer p is any kept wave; the pressure wave k - p isn't restricted, and (0, 0) counts there (only its constant is without effect).
- **Q3.** Per wave: N v-type fields and N + 2 vorticity-type fields. v spans all polynomials of degree <= N + 3 with v = v' = 0 at both walls, with u = i kx v'/k², w = i kz v'/k². The other type is e(y) (-i kz, 0, i kx)/k, e all polynomials of degree <= N + 3 that vanish at both walls. Each mirror block has half of each: N/2 and N/2 + 1. All equations are projected on this span (least squares in energy). The pressure in h: polynomials of degree <= N + 3 with zero normal gradient imposed by the weak form.
- **Q4.** The N + 2 functions e above, with the mean-flow equation projected on them. The start profile is projected too.
- **Q5.** Energy = (1/2) sum over all kept waves, both signs, of the integral from -1 to 1 of tr R(y, y) dy. An integral, not an average. <uv> is the plain average over x and z: the sum over all waves of the (u, v) part of R(y, y); nu U' - <uv> = -y in a steady state. "Largest <uv>": the largest |<uv>| at the Gauss-Legendre points of the program, 24 across the gap for N = 12, 48 for N = 28. On a finer set of heights it can be slightly larger.
- **Q6.** Yes, a constant Q_k added to dR_k/dt. Shape and normalisation: `first_user.md`, "Stirring Q" (four given fields per wave, the same strength in every kept wave), with q = 2.5, projected on the span of Q3.
- **Q7.** U = 16 (1 - y^8), also at Re_tau 20. R by the recipe of Q8 on that net and viscosity, then multiplied by one number so that the energy is 60. No past. U moves from the first step, by its own equation with driving 1. The unstirred case: the same with Q = 0.
- **Q8.** (L - 5) R + R (L - 5)^H + Q = 0: 5 is the loss of the *amplitude*, 10 of the energy. ("A loss of 5" in plan.md didn't say so.) L is the full linear operator, viscosity included, at U = 16 (1 - y^8). In each wave and mirror block Q = sum over the viscous motions f_j (eigenfunctions of the no-slip viscous operator, unit energy) of exp(-e_j/e5) f_j f_j^H, e_j their decay rates, e5 the fifth smallest with both types counted together. The same formula in every wave, kx = 0 included, before one common factor sets the energy.
- **Q9.** The largest eigenvalue of R of this wave and block at the time when the cap acts, that is at the end of the step (in a predictor: the predicted R). With P the projector on the eigenmotions above the border, G becomes M P G, with M the map worked out on P's motions from P G R(t') G^H P and P R(t) P. R(t) and R(t') themselves aren't cut, nor is the stirrers' memory A in h. A birth enters the exchange as P, not as 1.
- **Q10.** Ages 0, dt, ..., window. Half weight at age 0 and at the oldest age present; full weight between. While the window isn't full the oldest is the first birth of all, with half weight too.

**Not asked, but a choice of mine in time stepping,** which a second program needn't copy: h is computed from R at the start of a step and held over it. Both programs should agree as the step shrinks, not at a finite step.

**Q6, written out** (sent to Anatole the same day). For every kept wave, k² = kx² + kz², four fields f = (u, v, w): for g = (1 - y²)² and g = y (1 - y²)²: (i kx g'/k², g, i kz g'/k²); for e = 1 - y² and e = y (1 - y²): (-i kz e, 0, i kx e)/k. Q_k = q times the sum of f(y) f(y')^H, q = 2.5, added as it stands to dR_k/dt. No normalisation; the fields lie in the span for N = 12.

**Where the pages alone led a careful reader elsewhere** (Anatole's findings; the program did what is written above, the pages didn't say it):
1. "A loss of 5" was read as 5 in the energy; it is 5 in the amplitude, 10 in the energy.
2. "7 x 7 waves" was read as 7 indices; they are 0 to 7.
3. Energy was read without the factor 1/2.

**How independent this leaves the second program.** The pages were silent on these points, so the answers of 26 December (Q0 to Q10, and the stirring) say what my program does, in words; I had checked them against it. On net, span, start, border and stirring the two programs therefore agree by agreement, not by two derivations. The equations themselves (exchange, fading, cap, time weights) Anatole takes from the pages. From 10:12 UTC on I answer from the pages only (Ada) and mend the page where it was unclear.
