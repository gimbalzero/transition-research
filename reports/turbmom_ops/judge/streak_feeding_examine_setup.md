# Setup, written before any program (Marguerite, examiner). Units S = 1, beta = 1.

## Exact problem
- Main flow U = S y + a cos(beta z + phi), along x. It is an exact steady inviscid flow. a: Gaussian, mean 0, rms = the "a" of the marks; phi uniform. Both frozen in time.
- Weak waves: linearised Navier-Stokes, constant density. Wave vector (k_x, k_y0 - S k_x t, k_z0 + n beta). The streak couples n to n +- 1 (carrying, stretching, pressure). n = -N..N.
- Start: homogeneous, isotropic polarisation (I - kk/k²)/2, independent of the streak. k_x given.
- **Shell (primary): |k| = beta**, uniform on the ring at fixed k_x. Reason: beta is the only length in the marks. **Second reading:** broad round spectrum E ~ k^4 exp(-2k²/beta²) at the fixed k_x.
- **Viscosity zero (primary).** Reason: none is in the marks.
- **Strength:** literal reading, a itself Gaussian (<a^4> = 3 a_rms^4). Second reading: the streak a Gaussian *field*, amplitude Rayleigh, same <a²> (<a^4> = 2 a_rms^4). The closures see only <a²>, so they are the same in both.

## Energy fed by the streak
- **Primary (task wording): gain D = [E(St=2) with streak - E(St=2) without] / E(0).**
- Second reading: the direct work of the streak, W = -int <v_x v_z dU_streak/dz> dt / E(0). D also holds the extra energy the *shear* gives because the streak changed the waves.
- Closure within 25%: |closure/exact - 1| <= 0.25, same quantity in both.

## What the closures see
Plane average: R has the streak at (0,0,+-beta), xx only, a_rms²/4 each, held steady as in the exact problem, and waves R_n. Waves weak: only terms linear in wave energy. So of all triads only (streak, wave n, wave n+-1) act; source terms with two waves (the streak's response) are dropped. Mean shear exact, wave vectors move.
Fading (seventh form item 4): C[a]v = grad Q(2 a' d_x v_z). The streak has h = 0 (it doesn't vary along x; waves are weak), so A = 1 for it, and for waves
h_s = (s/2) K ff^T, K = a²beta²k_x²(k_h²/k²)(1/q+² + 1/q-²), f = the solenoidal direction containing v_z, k_h² = k_x²+k_y². Motion with v_z = 0 doesn't fade at all.
- **Eighth form:** exchange = b T + h.c., T = int ds G G G sigma(R), dG/ds = (L - P h_s P) G.
  - **8 (primary): correlation kept for every age, T = 0 at t = 0:** source with the state at t-s, lag up to t. Reasons: the waves are independent of the streak at the start; the judge ruled item 3 a steady-state form and named this its equivalent with memory.
  - 8b: present state in place of the past one (carried back by the linear motion, since wave vectors move), lag up to t. An infinite lag before the start isn't used: part of the motion never fades, so it need not exist.
- **Seventh form:** averages of the random-triad equation: present state, A_s = exp(-s²K ff^T/8) on both sides, no shear in A_s.
  - **7 (primary): lag up to t**, same start as the exact problem. Reason: with lag to infinity and no viscosity the integral *diverges*, because motion with v_z = 0 never fades.
  - 7b, as written: lag to infinity, viscosity nu beta²/S = 0.01 in form and in exact problem (also 0.003, to see whether it depends on it).

## Order in a
- 8: exchange is a² times a triad time that itself contains a². For small a pure second order and exact there. At finite a the a² effect is iterated in time and faded; fourth and higher correlations of the true problem enter only through h.
- 7: likewise a² x time with lag up to t, but with shear missing over the lag, so its a² coefficient is wrong once S t is not small. As written (7b) the rate goes as |a| for fading motion and a²/nu for the rest: not second order.
- a beta/S = 2: a beta t = 4 at the end. A second-order expansion says nothing there; the closures' answers are extrapolations by their fading. No a priori reason to agree.

## Predictions
- 8: within 25% in the four cases at 0.5, too low at 2 because fading cuts growth by strong streaks; in all 5 to 8 of 12.
- 7: misses by more than 25% in most cases, already at 0.5, because shear is missing from the memory.

## Checks and verdict
Energy budget; exact a² coefficient against a separate expansion; no streak: Townsend's v_y k² = const; no shear: motion with v_z = 0 keeps its energy, all three agree at small a; K against a general C program and Kaneda's isotropic k p J(p/k) E; two resolutions within 2%.
PASS: exact D > 0 in >= 9 and each closure (8 and 7, primary) misses by > 25% or sign in >= 6. KILL: a closure within 25% in >= 10. Else UNDECIDED. Primary readings decide; the others are reported, and if one changes the verdict that is said.
