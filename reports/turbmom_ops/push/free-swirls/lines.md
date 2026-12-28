# F4, follow only the free swirls: lines fixed before any growth rate (Irmlind, examiner, 28 December 2026)

**Status:** lines and equations; no growth rate computed yet. Expected end: about three hours after this commit.
**Question.** F4 (`push/other-foundations/page.md`) names its killer: "the 4 to 9 wave model: lambda < 0 only with nearly every wave followed". Does that happen, and does the needed share change with size and viscosity?

## What I know already
- *In print, from memory:* in plane Couette flow the rest follows once waves longer than about 130 wall units along the stream are given; in box turbulence once waves up to about 0.2 of the inverse Kolmogorov length are given. So a system with many small swirls should need a small share. I expect the net below "alive" and the nine waves near the line, with 5 to 7 needed. I expect the followed share of *energy* to be high in both.
- *From my pilot runs, no growth rate among them:* which settings stay turbulent, and that the net's smallest waves hold little of the dissipation. Nine waves: median life about 3000 and 1500 at Re 300 (two boxes), mostly above 20000 at 600 and 1200. Net: died early in three of five starts at Re 200 to 300, alive to the end (250 to 1500 units) in single starts at 400, 500 and 800.
- The four-wave model isn't used: its living states are steady or periodic as far as I know, so nothing there spreads.

## Systems
Both: flow between two free-slip walls, half gap 1, driven by the force that keeps U = sqrt2 sin(pi y/2), viscosity 1/Re. Known equations, nothing of ours in them.

1. **Nine waves** (Moehlis, Faisst, Eckhardt 2004). da_i/dt = nu V_1 d_i1 - nu V_i a_i + Q_ijk a_j a_k. Q and V by quadrature from the published shapes; energy is kept to 1e-13, two coefficients agree with the printed form. Boxes 4 pi x 2 pi and 1.75 pi x 1.2 pi. Re 300, 600, 1200.
2. **Net.** The same flow with every wave |k| < K: Fourier along the walls, cosine and sine across, Navier-Stokes cut to these waves with products free of aliasing. Box 1.75 pi x 1.2 pi. (Re, K) = (400, 16), (600, 20), (900, 26): roughly 6000 to 24000 real numbers. The uniform slip is left out (it is conserved).

## lambda
With C = 0 the pair (q, p) is the true flow, and C grows by dC/dt = J C + C J^H, J the Jacobian restricted to the rest. So sqrt(C) grows at the largest exponent of d' = J_rr(t) d along the true path. **lambda is that rate** (C grows at twice it; same sign).
- One vector per set, RK4 with the flow itself, rescaled every time unit. The first 100 units (nine waves: 200) don't count. In nine waves the last 300 before a death don't count either.
- Error: 20 blocks in time (nine waves) or 10 (net), standard error se of their mean. A sign counts at |lambda| > 2 se.
- Run lengths: nine waves T = 100000 at dt .05, and its first half; again at dt .025. Net T = 1000 at dt .1, its first half, and dt .05 again at the deciding cuts. Values agree if within 2% or within 2 se of their difference; otherwise that cell gives no answer.

## Sets q
- *Nine waves:* all 511 sets. n = the smallest number followed with lambda < 0.
- *Net:* four families, each a growing row of whole waves (both signs of kx together): **A** all waves with |kx| up to a limit; **B** smallest |k| first; **C** most energy first; **D** largest share in the freely growing disturbance first (F4's "growing directions"). The order in C and D comes from a separate run with another start. Cuts at about 15, 30, 60, ... real numbers, doubling; then one cut in the middle (factor 1.4) of the deciding step. N_q = the smallest cut with lambda < 0. A better choice may exist, so N_q is an upper limit.
- *Share.* Heavily damped waves can be added without end and would make any share small. So s = N_q / N_99, where N_99 is the smallest number of real numbers holding 99% of the swirls' dissipation. The plain share and the share of the swirls' energy are given beside it.
- *Exact beforehand:* if only waves uniform along x are followed, the rest can be shifted along x, so lambda >= 0. Followed sets need a wave along x and one across the span.

## Controls
| Control | Must give |
|---|---|
| Nothing followed, turbulent | lambda > 0; in the net also the growth of two nearby true solutions on the same path, within 2% |
| Nine waves, eight followed | exactly -nu V_i (no wave stretches itself there), within 0.1% |
| Net, only waves above 0.9 K left free | lambda < 0 |
| Net, only kx = 0 followed | lambda >= 0 within 2 se |
| Net, full equations: a copy with a wrong rest is given q's history | closes in at the deciding cut, doesn't at the last cut with lambda > 0 |
| Net at Re 400, K 22 for 16 | N_q moves by no more than one step (factor 1.4) |

If a control fails, that system gives no answer until the fault is found.

## Lines
| Word | Nine waves | Net |
|---|---|---|
| **dead** | n >= 7 in every cell with an answer, at least two viscosities | s >= 0.75 at every viscosity with an answer (at least two), and not falling by more than a fifth from the largest to the smallest viscosity |
| **alive** | n <= 4 in every such cell | s <= 0.5 at the smallest viscosity, and there at most 1.2 times s at the largest |
| **undecided** | else | else |
| **no answer** | flow dies within 200 counted units again and again, lambda(nothing) <= 0 (not turbulent), or control failed | the same; a net run that dies is started again from another start, at most four times |

**Whole:** *form dead* if both say dead. *Alive* if the net says alive and nine waves don't say dead. If nine waves say dead and the net alive: *split*, that is, killed by the letter of its page, while the kill doesn't carry over to a system with small swirls. Everything else: *no answer*.
The share of energy has no line; if it is above 0.95 the report says so in its first lines.

**Not touched:** no stress, friction, mean profile or energy level is printed, nothing is compared with a benchmark row or our closure, no number or form of ours is set here.
