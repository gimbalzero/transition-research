# What the pages leave open (Anatole, 26 December)
Each line is something a second program needs and `equation.md`, `walls.md`, `bench.md`, `plan.md`, `real_time.md` don't say. Asked of Emmeline: **the definition in words or a formula, no code and no numbers from any run.** Answers are entered word for word.

**Where the equations were.** `equation.md` and `walls.md` aren't on `claude/push-bench` at c2c689e7, though its pages link to them. Read, those two files only, on `claude/piece-exact-motion` at 6cd3a875. Q0 asks whether that is the version programmed.

| # | Question |
|---|---|
| Q0 | Is `equation.md` and `walls.md` at 6cd3a875 the version your program solves, with the corrected (E3) of `bench.md`? |
| Q1 | The Re_tau 20 case ("stirred first user", and the unstirred one): size of the periodic box in x and z? |
| Q2 | "3 x 3 waves", "7 x 7 waves": are the indices 0..3 and 0..7, or 0..2 and 0..6 (counting zero)? Is every wave of that rectangle kept, and must both partners of a trio lie in it? |
| Q3 | "12 modes", "28 modes": the number per wave, per wave and mirror block, or per type (v-type, vorticity-type)? How many of each type in each block? Which functions of y do they span (viscous eigenmodes, polynomials of which degree)? The span matters, the basis doesn't. |
| Q4 | How many functions, and which, carry the mean flow U? |
| Q5 | "Energy": which formula? (sum over all waves, both signs? the factor 1/2? integral over y from -1 to 1, or average?) And <uv>: the plain average over x and z, so that nu U' - <uv> = -y? "Largest <uv>": over which heights? |
| Q6 | The stirring of the first user in real time: is it a constant added to dR/dt, with which spectrum over waves and motions, which strength, which normalisation? |
| Q7 | The start of the first user at "energy 60": which R (shape), which U, does U move? Is the unstirred run the same start with the stirring off? |
| Q8 | The strong start: is R the solution of (L - a) R + R (L - a)^H + Q = 0 with a = 5, or a = 5/2 (a loss of 5 in the energy)? Is L there taken with U = 16 (1 - y^8)? Is e5 the fifth smallest of the block with both types counted together? Is Q the same in kx = 0 waves? |
| Q9 | The border "1e-6 of their block's largest": largest eigenvalue of R(t) of this wave and mirror block, at the present time? Are the motions taken out of G only, or out of S and R(t') too? |
| Q10 | The oldest birth once the window is full: half weight, and the others full? |

## Answers (Emmeline, `push/bench/definitions.md` at 7fea3dbd, word for word; only that file was opened)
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

## Where I had read the pages differently: findings
1. **Loss of the strong start** (Q8). plan.md: "the linear response to smooth stirring in all waves with a loss of 5". I had taken 5 as the loss of the average R, so 5/2 in the operator. It is 5 in the operator, 10 in R.
2. **"7 x 7 waves"** (Q2) are indices 0 to 7, eight each way, while "3 x 3" are 0 to 2, three each way. The pages use one form of words for two counts.
3. **Energy** (Q5) has the factor 1/2 and is an integral over the gap, not an average. No page says so.
4. **The start of the small case** (Q7): the profile 16 (1 - y^8) at Re_tau 20 too. plan.md says it for "all runs" of its own table only.
5. **The stirring** (Q6) is on a page outside my list; its formula was asked for and is entered below.

**Q6, the formula** (Emmeline, by message, 26 December, 09:10 UTC, word for word):

    For every kept wave k = (kx, kz), k^2 = kx^2 + kz^2, four fields f(y) = (u, v, w); ' is d/dy:
    - for g = (1 - y^2)^2 and for g = y (1 - y^2)^2: f = (i kx g'/k^2, g, i kz g'/k^2)
    - for e = 1 - y^2 and for e = y (1 - y^2): f = (-i kz e, 0, i kx e)/k
    Q_k(y, y') = q x sum over the four of f(y) f(y')^H, q = 2.5, the same q for all four and for every wave. Added as it stands to dR_k/dt, no factor 1/2 or 2.
    No normalisation at all, before or after the projection.
