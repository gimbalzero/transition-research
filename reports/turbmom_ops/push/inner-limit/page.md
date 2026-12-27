# Which leg must the limit hold? Possible averages without spoiling the answer (Adelinde, 27 December 2026)
**JUDGED (Wiltrud, `judge/push_inner_limit_derivation.md`, 27 December 2026): SOUND WITH LIMITS for form A1 and its proof. B2 unsound as a general statement, D unsound as printed.** These words replace the text below, which stays as written:
- Table, rows "40 closed trios" and "24 nets": "**Withdrawn: the program dropped most trios of random nets (27 of 40 nets had no exchange).** A judge's counts with all trios replace them." The same at `second.py`.
- Line 4 and below the table: "The two nets are a fault of the program: births with slightly negative averages, multiplied by a runaway answer, and lost digits. With both mended the dips go to zero with the step."
- "Price": add "An inner leg whose outer answer grows stays at the edge for ever; lost memory returns when a swirl is refilled; where the limit acts the exchange jumps when strangers are added."
- B2: add "where kap > h: larger partners; not for partners of like size or smaller."
- D1: "- (k.Y)(k.Y')^H, Y' = <shift W'>."
- Not in the table: "sudden addition" is broken in value where the limit acts.

**HINT: one hand, unjudged. Candidates, no evidence.** Read at b62136dc. Made-up averages, no flow solved, no energy or stress of a sheared case looked at. S main flow's gradient, a age, R_k(t) pair average by place, G(t,s) answer read on paths.

**In six lines**
1. **On paper, yes.** Put 1c's limit on the *inner legs* only (every G and C = G R that stands inside the exchange and inside the forgetting) and leave the outer answer in (3) free. Then R can't become impossible (proof in 1), trio energy is exact, and answer and exchange both stay exact at second order in the partners, S t³ included.
2. **The same proof covers 1c's cap as it was used until now.** It lacked one. What makes it work: *every* term of the exchange ends on a leg of the swirl as it is now, and the limit makes that leg vanish where the swirl is empty.
3. **Both kinds of leg need it.** Limiting the averages C alone, which looks like the exact Schwarz limit at places, isn't enough: averages go negative, and finer steps don't cure it.
4. **Price: nothing holds the outer answer.** In 2 of 24 strongly sheared small nets it runs away. On paper the averages don't feel that; in the program both still go below zero after it, at 480 steps too. Not settled.
5. **A random system behind it is excluded for one wide family** (section 3): right exchange with a large partner and harmless carrying can't come from one coupling.
6. *Weakest points:* least change is still a choice; the end of memory isn't touched; the cost to carrying among unequal waves stays in the exchange.

## 1. Mechanism A: the limit belongs to the trio, not to the answer
**Core.** *What three swirls still know of each other can't exceed what each still has; what a nudge does is another question.*

    survivors   Ĝ_k(t,s) = M G_k(t,s),   0 < M <= 1 the least change (1c's map) with  Ĝ R_k(s) Ĝ^H <= R_k(t);    Ĉ = Ĝ R(s)
    exchange    X_k from the one trio average  T = int ds [Ĝ_k x Ĝ_p x Ĝ_q](t,s) sigma(R(s))
    energy      dR/dt = L R + R L^H + X (+ stirring)
    answer      dG_k/dt = (L - h) G_k + P sum [B_m S + B_q Z]                     (3) to (8), G_k(t,s) itself never limited
**Form A1** (programmed): in h, S, Z partners enter with Ĉ_q and bent swirls with Ĝ_m; only G_k is free. Then (3) is linear in G_k with coefficients that stay finite while R > 0, so no blow-up at a finite time.
**Form A2:** h, S, Z with all free legs, limit in the exchange only. Exact at second order too, but (3) is then cubic in G and runs away at a finite time in two nets (`runaway.log`), and the energy with it. Prefer A1.
**Form A3** (two exact limits at places instead): Ĉ only, plus a limit on the gain Gam = int F G^H by the strangers' push now, Gam^H F(t,t)^-1 Gam <= R, applied where the gain takes. The proof is stronger (needs no R(s) > 0), but it is a switch, and the program drives averages to the edge.

**Proof that R stays possible** (finite number of motions, box or walls, complex, any L, any viscosity).
- Let R(t)v = 0 for the first time. Each term of X_k has one k-leg at (t,s): Ĉ_k R-type or Ĝ_k.
- w = Ĝ^H v obeys w^H R(s) w <= v^H R(t) v = 0. So R(s)^½ w = 0: every loss leg vanishes on v. If R(s) > 0 then w = 0: every gain leg vanishes too.
- So v^H X v = 0, and v^H(L R + R L^H)v = 0: on the edge the rate doesn't point outward. Evaluate X at the nearest possible R; the lowest eigenvalue l then obeys l' = 2 l v^H L v once l <= 0, and can't go below zero. (Door condition: textbook, Nagumo.)
- *Assumed:* the solution exists; R(s) > 0 except at single moments. *Not covered:* a swirl exactly empty for a finite time, where 1c's M isn't defined (`push_no_border`, finding 3).
- `legs.py`: |w|/sqrt(r) stays at or below its bound for r = 1e-2 to 1e-8; for an uncapped leg it grows as 1/sqrt(r).

**What each order does**
| Demand | A1 | cap on the answer too (now) |
|---|---|---|
| First slope G' = L G, fed swirl | exact | cut |
| Second order in partners, any S, viscosity; S t³ | exact while R > 0: limit acts at order coupling², inside terms of order coupling² | broken where it acts |
| `second.py` (7 waves, S 1, nu .05), all averages times e = .3, .1, .03, .01: departure of answer | **.012, .004, .0016, .0006** | .23, .20, .17, **.155** |
| Exchange, the same | .083 .072 .035 .014 | .079 .069 .034 .013 |
| Trio energy | exact (sum 1e-15) | exact |
| Uniform carrying | exact | exact |
| Large partner emptying k into weaker neighbours | booked as forgetting, in inner legs only | also in the answer |
| Kaneda's round steady state | limit idle, untouched | the same |
| Possible | proof above | same proof |
| End of memory | **open**, outer answer unbounded | bounded |

**Runs** (below zero = lower than -1e-6 of the total, -1e-5 for the random starts; two to four step sizes each)
| Start | no limit | averages C only | A1 |
|---|---|---|---|
| Sigrun's, empty direction | from t .06 | **from t .25, the same at 96, 192, 384 steps** | never |
| Sigrun's filled 1%; also S 1, nu .05 | from t .4 | never | never |
| Round, S 1 / 2 / 4 (nu .05, waves up to 2, to S t 3 / 6 / 12) | S t 1.0 / 1.6 / 2.6 | never / 5.3 / 7.3 (at S 4 later with each finer step: unclear) | never / never / never at 192 ages (dips of step size at 48, 96) |
| 40 closed trios, filled 1%, S 0 / 2 (120 steps) | 6 / 9 | 2 / 9 | 0 / 0 |
| 24 nets with two pairs, S 0 | 12 | 2 | 0 at 240 steps |
| the same, S 2 | 17 | 11 | **2 left at 480 steps** |
In those two the outer answer has passed 10 before anything goes negative. In one the dip shrinks with the step; in the other -1e-4 is passed at every step size, 960 included, with the answer then at 1e6 to 1e7. Either the program loses M there, or the proof has a hole; **a judge should start here.**

**Walls:** the same map on blocks, as in the bench. No further partner sum; twice the stored answers. **Choices nothing forces:** least change measured in energy; A1 or A2. *Not* a choice any more: limiting averages and answers alike. **Cheapest kill:** a net with R(s) > 0 and finite G that goes below zero with the step.

## 2. Where the negative averages come from (b)
At fourth power of time and of the coupling: the exchange acting on its own product. The true loss always ends on the swirl *as it is now*, <b u(t)^H>, and vanishes with it. In C = G(t,s) R(s) the leg ends on what the swirl *was*. So an emptied direction goes on paying. That holds Sigrun's two causes together: answer on paths for averages at places, and trios that already hang together at s. The four-swirl part isn't needed to stop it; it is needed for the right *size* there. The gain does the same, more weakly, through its answer leg (table, column 3).

## 3. Mechanism B, a no-go: strangers that hold the memory of their own trios
**Core.** *In a random-coupling system carrying and stirring are one coupling, so they can't be weighed apart.*
**B1.** du_k = L u_k + sum_j phi_j(t) b_j(u,u) over many copies, <phi_j(t)phi_j(s)> = lam_j(t,s), any time colour, any trio. The trio remembers Theta_j = int lam_j G C C. A large partner q takes memory from k at rate k² V_q² Theta_j, and moves energy between k and its neighbours at rate q² V_q² Theta_j. **The ratio (k/q)² is free of lam_j.** With the right exchange (Theta_j = eddy time) memory dies in the carrying time; with harmless carrying the exchange with large partners is too weak.
*Assumed:* couplings of different trios unrelated, linear answer of k from its own equation, trio memory built from the system's own G and C. *Ways out:* white couplings with the memory put in from outside (W0, C below); trios of one copy.
**B2.** One process with the path answer and averages by place: with no fed neighbours energy falls as kap t², the squared answer as h t², kap > h. So |G|² R(0) passes R(t): impossible at second order, no main flow needed. This is Kunegund's finding read as a no-go.
So (a) has a clear reply: the gain is a true square only if its two averages are the process's own, and energy per trio then fixes the loss to that same process, which is direct interaction with its carrying fault.

## 4. Mechanism C: couplings drawn afresh, with the shapes the trio had
**Core.** *Main flow changes how a trio couples while it lives; the chance is in the coupling, not in the swirls.*

    C1   X_k(t) = int ds g_k g_p g_q(t,s) sigma_[V(s) turned to now](R(t)),     turning = length-keeping part of linear motion, g >= 0 the answer along it
    C2   coupling strength = positive part of [V Vbar^H + Vbar V^H]/2 among energy-keeping couplings, Vbar = V carried by all of linear motion over the memory
A sum of squares of true couplings: possible by construction, energy per trio in every draw, carrying harmless, no limit needed. The answer comes from (3), outside. **At first order in S it holds the change of shape and misses the stretching** of the amplitudes (by hand), so not exact at second order: this is what it pays. Runs: every dip I followed went away with the step (stiff, 240 to 480 steps); the round start at S 4 isn't settled at 192. Relative of our parked W0 (shear left out altogether). g as one number per leg is a choice, C2 isn't programmed. Cost: exchange as in 1c. *Kill:* the exchange at first order in S against the exact second order.

## 5. Mechanism D, parked: places as a reading of labels (d)
**Core.** *Paths and marked velocities are a real Gaussian field; places are only a way to look at it.*
D1: R_k = sum over label distance of exp(ik.d - ½ k.D(d).k) [Q(d) - (k.Y)(k.Y)^H], D spread of pairs, Y = <shift W>, Q energy by label. D2: its rate, a shuffle between k and k+q plus a turning by pressure. Possible for any D, Y, Q from one field; relative shifts only, so carrying is exact. **Missing:** a Gaussian shift doesn't keep volume, so total energy and no divergence fail beyond second order.

## 6. When no guard is needed (e)
Settled, along a branch that starts possible: R can only leave through a state with Rv = 0, where v^H X v = v^H Gam v - 2 Re int v^H Sigma R G^H v. Enough: (i) G(a)R is hermitian (swirl and answer share axes), which kills the second part; (ii) the summed gain is not negative there. Round flow has both. In weak shear on a finite net R stays within order S of round values, so it is safe. In strong shear or at walls neither is given. By hand.

## 7. Archive, sources, not checked
**Searched** (push, judge, book, ideas, derivations): Schwarz, tangent cone, Nagumo, exchange only, legs, coherent, white in time, positive part, Gaussian label. Hits: `possible_averages` (door condition), `exact_motion_form_1c` ("what happens when R touches zero": open), W0 to W2. The limit on inner legs alone I didn't find.
**Print.** [Bowman, Krommes & Ottaviani 1993](https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf), section III C and D read only: C = R^½ r R^½ in the noise makes it a square if rates aren't negative; carrying isn't mended. The limit is the inequality version of that. [Eyink & Frisch](https://arxiv.org/abs/1011.2383) through our reports. No novelty claimed.
**Not checked.** A second hand on the proof; continuity of M for G beyond 1e6; walls; larger nets (waves up to 2 only); solved states; cost beyond counting; C against the exact order S.
**Programs:** `guard.c` (Torhild's `joined.c` with options xm 1, 2, 3, pg, wh; made by `patch.py`, `patch2.py`), `guardnet.py`; `small`, `small2`, `roundst`, `many`, `stub`, `runaway`, `second`, `final`, `pairs2`, `left`, `legs` (.py, logs `*.log`, `round_*.log`, `final_*.log`). `own.py`, `joined.*`, `start.py`, `a_nets.py` are committed copies. With all options off Sigrun's known value comes back (`base.log`). Build: gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC guard.c -o libg.so -lm. Several runs were stopped by my time limit; their logs end early. `guardnet.py` has one class (`Full`) added by hand after `patch.py`. Some scripts ran for two to four minutes, longer than asked. Nothing refused, no closed file opened.
