EXAMINER REPORT  mode=EXAMINE  commit=4335dd3. Annika, 2026-12-26. Item: `roswitha/card.md`; lines: `marks_card.md`. Screen-grade. All programs and logs lie beside this file.
**Known before I computed:** the numbers printed in the card, the marks and the archive pages. No line was moved.

## Words, in one table
| Line | Word | Number, line, margin |
|---|---|---|
| a1 | **holds** (paper) | no first-order scalar exists; see below |
| a2 to a5 | as marked: "in the limit S to 0"; 1c with one factor only; a hint; question 1 is **"open"**, not "can't be told" | card brings no two worked examples |
| b(3) | **pass** | largest error of 200, pair centred: 0.207, 0.057, 0.019, 0.0058 at q/k 0.1, 0.03, 0.01, 0.003. In proportion within 9% (line 20%); 1.9% at 0.01 (line 3%) |
| b(5) | **pass**, in the solvable case only | error 0.111, 0.033, 0.011, 0.0038 with q/k at a.age 0.1; excess over the small-a error grows as a^2 (0.0133 at 0.2, 0.0311 at 0.4). Must fail, a.age 1: 0.20 at q/k 0.1 and still 0.18 at 0.03. Must hold, 0.01: only the q/k error |
| c1 | **pass**, (7) stands | 0.80000 and 0.50000 at q/k to 0 for three curves (line 1%, kill 5%); two rates 1 and 3 give 0.1739, as they must |
| (6) | **holds** for both closures in a round steady state | derived below |
| c3 | **controls pass** | below |
| c2 with c4 | **NO DECISION**, all three closures: the own answer doesn't settle | below |
| e | **the route statement may stand**, no "no" is proved | below |
| d1 | **no decision** (no kill) | root positive, 0.328 by algebra in two codes; stepping in time doesn't arrive there |
| d2 | not run | |
| d3 | no kill, not a pass | Ko 1.314 (kill below 1.28, pass from 1.45); C1 Ko/(kappa^2/9) = 1.0000 |
| d4 | **FORM DEAD** | C2 0.356 against -0.121: apart by 0.476, line 0.16 |

Per idea: "a thin trio forgets as sheared turbulence returns to round" is **ALIVE**, not shown for real turbulence (b3, b4). "Products of memories contradict themselves" is **PARKED**. Form S is dead.

## a1
A rate that is a scalar, smooth in the gradient's history and built on a round state is at first order m * trace(gradient) = 0; turning gives none either, since a round state offers no vector. A rate going as size of S changes C1, C2 by a share of order S, which vanishes in the limit.
One addition: at a *fixed wave* a scalar rate does give a first-order change of the memory, because the flow has moved the wave and earlier sizes differed (the archive's term (c); 0.258/0.120 becomes 0.245/0.133). That is not strength, so a1 stands.

## The closure's equations, and whether (6) holds
**Form 1c without cap** (R pairs, T trios, G memory of one swirl, t' birth):
1. dR_k/dt = L_k R + R L_k^H + X_k. Pairs change by exact linear motion and by the trios: X_k = sum of b_k T_kpq + h.c.
2. T_kpq(t) = int dt' [G_k G_p G_q](t,t') sigma(R(t')). A trio is only what was born from pairs, each leg faded by its own G.
3. sigma: three products, R_p R_q, R_q R_k, R_k R_p, all at birth.
4. dG_k/dt = (L_k - h_k) G_k. 5. h_k = pressure fading, a sum over the other swirls' R and G.

**Kaneda, memory changed by shear:** same 1, same trio sum in X (T isn't written out; (6) is about the trio that gives the same X), G carries main strain as -PSP and dh from lopsided stirrers. The two strengths differ only in dh (factor 1, or 1/2 as the paper prints it). The card's T under shear isn't moved exactly.

**Round steady state:** R = r(k) P, L = viscosity, h a number, cap silent. So G = number x P and T_kpq = [int G_k G_p G_q] sigma. For q long, the two products holding R_q give r_q (L_a R + R L_a^H) by b(3). Nothing else enters: main-flow terms in L and G are zero, dh needs lopsided stirrers, neighbours' feeding sits in X and not in T.
Left out: order q/k, and R_k R_p, smaller by R_k/R_q = (q/k)^(11/3). **(6) holds.** It would not in a lopsided, decaying or starting state.

## c3, controls
- Program 2, Kaneda endless, as printed: A, B = -0.1205, 0.0112 (asked -0.120 +- 0.002, 0.009 +- 0.014). Full strength -0.105, -0.066; memory held -0.216, 0.585. Ko 1.723.
- Form 1c settled on the bench: **0.4054 / 0.0361** (asked 0.408 / 0.035 within 0.02). So the archive's pair of numbers survives a second program.
- Exchange off: ratio equals rho within 6e-6 (program 2); program 1 gives 0.80000.
- (ii) by a second route: the archive's time-stepped answer, weighted with G_q, bench, q = 0.003, x = 4 to 16: ratio 0.265 to 0.525, mine 0.261 to 0.522. At q = 0.0016 they differ by 6 to 8% (long swirl not faded out by the end of either).

## c2, both routes, C1 and C2 each
**(i) Settled, bench (means over k eta = 4 to 16).** rho there 0.815.
| | own C1 | own C2 | ratio | gap | ratio under c4: range low end x2, high end x2, stirring size /1.5, x1.5, width x1.5, viscosity /2, grid; most changes at once |
|---|---|---|---|---|---|
| 1c | 0.405 | 0.036 | 0.089 | -0.73 | 0.086, 0.089, 0.117, 0.063, 0.092, 0.126, 0.089; 0.164 |
| Kaneda, full | 0.387 | 0.063 | 0.162 | -0.65 | 0.159, 0.162, 0.174, 0.156, 0.179, 0.178, 0.162; 0.207 |
| Kaneda, printed | 0.384 | 0.074 | 0.194 | -0.62 | 0.190, 0.194, 0.214, 0.178, 0.209, 0.221, 0.194; 0.258 |

c4's limits (0.10 each, 0.20 together) are met, and a window exists (over a factor 4 in k the ratio moves 0.06, 0.02, 0.04). S halved moves nothing: the program is first order in S. Read alone, (i) on the bench would be a gap over 0.40.

**(ii) Weighted with the long swirl's memory, k^(-5/3) range over 10 decades** (thin C1, C2 = 0.293/0.234 at q/k 0.1, 0.298/0.238 below; rho 0.800). Own C1 / own C2 / ratio / own work over thin work:
| q/k | 1c | Kaneda, full | Kaneda, printed |
|---|---|---|---|
| 0.1 | 0.096 / 0.231 / 2.40 / 0.33 | 0.198 / 0.192 / 0.97 / 0.68 | 0.203 / 0.197 / 0.97 / 0.69 |
| 0.03 | -0.023 / 0.284 / -12 / -0.08 | 0.119 / 0.220 / 1.85 / 0.40 | 0.123 / 0.224 / 1.82 / 0.42 |
| 0.01 | -0.131 / 0.345 / -2.6 / -0.44 | 0.056 / 0.255 / 4.5 / 0.19 | 0.062 / 0.257 / 4.1 / 0.21 |
| 0.003 | -0.263 / 0.423 / -1.6 / -0.88 | -0.018 / 0.300 / -17 / -0.06 | -0.007 / 0.297 / -45 / -0.02 |

Finer grid (1c) and a stirred range with R_lambda 30000 (all three) give the same within 0.010 in C1 and C2.
**On the bench (ii)** isn't a function of q/k alone: 1c 0.13 to 0.99, crossing 0.80 at q = 0.006, depending on which long swirl is taken.

**Why no decision.** The line asks that (ii) approach (i) as q/k falls. It doesn't: (ii) runs through 0.8, infinity and negative values, while the settled power-law answer has C1/C2 = 0.756/-0.163 (1c), 0.562/-0.033, 0.716/-0.110. The marks name this case: "chi doesn't settle or isn't local: no decision".
**Cause, found on the way (unmarked).** The closure's own settled equations also have an unforced answer that dies out with size more slowly than the forced one: k^(-2/3+0.118) for 1c and Kaneda full, +0.086 printed, +0.055 memory held, against k^(-2/3); the same on three grids and two ranges. So lopsidedness made at large sizes never gets out of the way.
In a stirred range the "settled" ratio climbs with distance from the stirring: 1c 0.06, 0.13, 0.33, 0.78, 1.3 at k/k_f = 3, 11, 57, 309, 718 (R_lambda 6456). It passes 0.80 near 320 (1c), 800 (printed), 3000 (full). The archive's own program, on a longer range, shows the same for Kaneda within 0.005 in C1 and C2.
**So 0.408/0.035 is right as a number and wrong as "the closure's own settled answer":** it is its answer at 3 to 12 times the stirring wave number.
Diagnostic: if swirls more than 10 times larger than k don't answer, the ratio is 1.07, 0.43, 0.46; more than 100 times, -7, 0.95, 1.08. b4 (local in size) fails for these closures, so the uniform-gradient answer isn't a fair partner for a real long swirl near q.
**Said beside it.** Work: table, last entry; outside 0.8 to 1.25 at every q/k up to 0.1. Share of the hand-down from smallest/largest wave under 0.1: 14% (under 0.03: 4%).

## d, Form S (length only by construction; can't go to the judge for question 2)
- d1: kappa 2.293; M = (0.315, 0.657; 0.139, 0.203), determinant -0.0275; g = (-0.0031, -0.0053); r1 2.61, g1 -0.103; lambda 0.328. Grids within 0.3%, archive's geometry within 0.3%. Stepping (10), (11) with that lambda over 8 decades ends at C1 0.053, C2 0.097 in the middle, not 0.444/-0.121: same slow unforced answer (+0.067). The two routes the line asks for don't agree, hence no decision.
- d4: thin C2 0.356; (14) gives -0.121, stepping between 0.006 and 0.19 inside the range. Apart by more than 0.16 either way (least 0.17). **Broke on** assumption 1 with choice 2, one rate for work and direction.

## e
- Identity under (17): (x+y)^2+(y+z)^2+(z+x)^2-x^2-y^2-z^2 = (x+y+z)^2 = 0. Right.
- K_kp for k+p to 0: by b(5) the thin trio follows dR1/dt = [dX/dR] R1, so the return is -dX/dR. With K_pq = eta_p + eta_q, K_qk = eta_q + eta_k, (17) leaves K_kp + eta_q, as needed. Right, with two riders: X remembers, so this is an operator in time, and by c2 it isn't local in size. "Known without a number" needs b1 to b6.
- Random-coupling model: the step that doesn't apply is (5) with uniform carrying. There the couplings carry random signs, a long swirl doesn't act on a pair as a main flow does, a uniform velocity isn't without effect, and one pair's return with the third swirl present drops out. So the argument doesn't forbid that model (from memory; not computed).
- May be said: "On this route it closes at the four-swirl average; no way round was found."

## What a death or pass does and doesn't say; worth another look if ...
- c1, (6): bind every closure of this kind in the thin limit. They don't say the closure is wrong at like sizes, nor anything about weak shear, the box or the 0.33 of the simulation.
- c2: neither "contradicts itself" nor "agrees". Worth another look if a partner is defined in which sizes near q aren't given the uniform gradient; that is a new line and not mine to write.
- Form S dead: not section 2's claim, not one-rate laws with another condition. Worth another look if a form carries work and direction separately without a chosen function, or if (14) is shown to be the wrong own answer.

## Not checked, failed runs
- The unforced answer of 1c on a long range rests on program 2 alone (Kaneda's: two codes). How its size depends on the kind of stirring wasn't tested beyond the bench.
- Kaneda's unsteady equations between brief gradients and settling are my writing-out (history kept for stirrers); the paper gives the settled case only. This touches (ii) at finite q/k, not (i).
- b(5): one long wave, no viscosity, no swirl-on-swirl; b3 and b4 for real turbulence: not shown. d2 not run. The 1c cap wasn't tested. No paper opened.
- Failed: first run of `eighth_hist.py` (missing path), rerun; first `partb.py` stopped as too slow, replaced by `partb2.py` with the same settings and more; one `formS.py` cut off by a time limit, rerun. One full finite-range solve in `ctl0.log` differed from the published value; that is the drift above, not an error.
- About 40 closure solves, no exact-equation run, no wall solve, no scored flow, no closed file. `archive_copy/` is a copy; the bench folder is unchanged.

**Files:** prog1.py (c1), prog2.py (closure), ctl.py, zero.py, zeroexp.py, bench2.py, longr.py, weigh.py, local.py, hist_weigh.py, arch_long.py (archive on a long range), partb2.py, formS.py, formS_step.py, formS_arch.py; logs of the same names, c4_*.log, long_*.log, w_*.log.
