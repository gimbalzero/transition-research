# The working candidate written out for a plane channel (Dietlind, 27 December 2026)
**JUDGED (Irmtraud, `judge/push_candidate_walls_derivation.md`, 27 December 2026): SOUND WITH LIMITS as a hint; not ready to freeze or to program.** (4) to (8) are right at second order between walls with linear answers inside (two hands). These words replace the text below where they differ:
- Line 1: "It can be written on one page except for: L on fields that slip, the cap at empty motions and for small steps, the last age, and which solution counts."
- Line 3, add: "With steady partners the answer also keeps a part that doesn't fade, because the nudged path ends at another height."
- Walls: "With linear answers eta = eta' = 0 on the walls. With full answers only their wall-normal parts vanish."
- D: "At every moment it feeds some motions as it damps others; in our list only reading at fixed places is known to remove it."
- Cheaper road, add: "for 22 rounds 19 to 25 and 50 to 63".
- The two sentences don't cover all that is assumed: six more statements and eight gaps are listed in the ruling (points 4 and 5).

**HINT: one hand, unjudged, no evidence for or against.** Read at f4acecec, the bench's handover at `origin/claude/push-bench`. Nothing was solved for a flow.
[NF] = `push/next-form/page.md`, judged with limits. [1c] = form 1c, `pieces/exact_motion/equation.md` and `walls.md` at 6cd3a875; its cap `judge/exact_motion_form_1c_derivation.md`, `push/bench/no_border.md`. **NEW** = first written here.

**In five lines**
1. It can be written on one page: (1) to (9). No fitted number. The sums over partners are named by what they are, not wave by wave.
2. Walls add **two terms the box can't show**: the spread and drift of paths (D) and the swirls' own mean force on a shifted path (F). The box sketch had D, not F. A small program confirms the whole wall kernel at second order (miss 1e-5 to 2e-9 of the second-order rate); without F it misses by 12 to 90%.
3. **Weakest points:** D has a coefficient that grows with age without limit (by hand, along the stream as age⁴ while partners last, then as age³); and the answer read on paths, once made free of divergence, *slips at the wall*.
4. Cost at Re_tau 180, 10 rounds, all ages in pairs: 11 to 15 core hours with 24 ages, 56 to 78 with 60. Line: 30. In time: out of reach.
5. Laminar flow always solves it too. Which state counts isn't in the equation.

## 1. The candidate
Units: half gap 1, friction velocity 1, nu = 1/Re_tau. y from -1 to 1; k = (k_x, k_z) is fixed, no wave drifts.

| Symbol | Meaning |
|---|---|
| U(y), R_k(y,y') | mean flow; <u u^H> of the swirls of wave k. **The two unknowns** |
| P | keeps the part of a field without divergence and without flow through the wall |
| Λf | -(f.grad)U + viscosity + the pressure these make (turning would go in here); L = Λ - U.grad, no slip. Both exact |
| s, t; g | time of a nudge f, present time; g(t) = G_k(t,s) f, the average answer, read on nudged paths, labelled where the mean flow alone would have taken them |
| <..>, C | average over partners u, a pair being C(t,r) = G(t,r) R(r) for t >= r, and C(r,t) = C(t,r)^H |
| J(t,r) a | a carried by the mean flow: a(x - U (t-r), y) + (t-r) U' a_y e_x |
| [a,b] | (a.grad) b + (b.grad) a |
| M; T; Y | the cap's map; memory of a trio; exchange |

**Averages**

    (1) nu U' - <uv> = -y                                     <uv> from R, summed over waves
    (2) dR/dt = L R + R L^H + Y + Y^H         ( = 0 when steady)
    (3) Y_k = sum over p+q=k of the exact product -(1/2) P[u_p,u_q] with u_k^H, taken from T_kpq
        T_kpq(t) = int dr [G_k x G_p x G_q](t,r) sigma(R(r))  sigma: exact if the three were Gaussian at r

**Path shifts,** to first order in the partners (to second for d)

    (4) eta = int_s^t J(t,r) u(r) dr           by the partners        eta' = int_s^t J(t,r) g(r) dr   by the nudge
        v1  = - int_s^t G(t,r) P[u,g](r) dr    the bent swirl
        eta'1 = int_s^t J(t,r) { v1 + (eta.grad) g + (eta'.grad) u + eta'_y eta_y U'' e_x }(r) dr
        d   = int_s^t J(t,r) { <(eta.grad) u> + (1/2) <eta_y eta_y> U'' e_x }(r) dr       mean drift

**Memory**

    (5) dg/dt = L g - h g + B[S] + B[Z] + B[D] + P (eta'.grad) F,                g(s) = f
    (6) h g  = - P <(eta.grad)(1-P)[u,g]>      pressure met on the way;    F = <(u.grad) u>
    (7) S = <(eta.grad) v1>      Z = <(eta'1.grad) u> + <eta'_i eta_j d_i d_j u>
        D = (1/2) <eta_i eta_j> d_i d_j g + (d.grad) g
    (8) B[X] = P X^ - P U.grad X - L P X       X^: the same X with its last field (v1, u, g) replaced by Λ of it
    (9) cap: at every moment and for every s,  G -> M G,  M the least of tr(E M) + tr(R(t) M^-1), 0 < M <= 1,
        E = G R(s) G^H.   So M E M <= R(t), changed as little as possible in energy

(8) in words: how the displaced piece moves where it is, less how L would move it. Capped answers are used in (3), (4) and all later ages.
**Walls:** u = 0 on them for R, u and v1, hence eta = eta' = 0. Pressure: 1 - P is the gradient whose slope at the wall cancels the normal part of the force; viscous pressure comes with L in no-slip fields. No other condition, no distance to a wall.

| Line | Status |
|---|---|
| (1), (2), product in (3), L, P | exact |
| source of T, three separate memories in T | closure, [1c]. Energy sums to zero for any G, cap included |
| C = G R | right on paths at lowest order without main flow and viscosity; otherwise closure [NF] |
| (4) to (8) with **linear** answers inside | exact at second order in the partners. S, Z, h without walls: [NF]. **NEW:** U'', D, F, the last part of Z, B with P between walls |
| the same with full answers inside | **assumption 1:** *a swirl meets the same partners only twice, and in between all move as the average swirl does* |
| (9) | **assumption 2:** *a swirl can't remember more of its past than its present energy allows.* Exact at fixed places, not on paths |

The two sentences don't cover everything: trios that hang together at the start are dropped, and the second-order *rate* is used at all ages (judged for [NF]).

**Open choices:** (a) g inside v1 and eta': where it stands (taken), or carried back (blew up in the box). (b) Partners and bent swirl: full answers (taken), or linear ones in S and Z. (c) Labelled at the earlier time (taken), the later one, or fixed places. (d) Order at one moment: cap last (taken). As the step goes to zero the order shouldn't matter; the coupled limit isn't proven. (e) Energy as the cap's measure. (f) Cap on the memory after forgetting and scattering together (taken), or on part of it. (g) **NEW:** P taken of the reading (taken), or the whole field kept.

**Back to the box:** uniform gradient, no walls: D and F drop out, B becomes (8) of [NF], S and Z its (6) and (7), h its (5). By hand.
**Check of (4) to (8)** (`wall_check.py`, `.log`): made-up U with U'' not zero, one nudge wave, one partner pair, no slip, nu 1/50, linear answers. The rate of the path reading, by differences, against (5). The second-order formulas for the path reading itself I took by hand; following real paths wasn't done.

| Case | miss of (5) | without S | D | Z | h | F |
|---|---|---|---|---|---|---|
| speed 5; 20, 28, 36 modes | 9e-7, 5e-7, 3e-7 | .66 | .48 | .57 | .48 | .37 |
| speed 0 (28 modes) | 2e-9 | .47 | .34 | .44 | .60 | .90 |
| speed 12 (28 modes) | 1e-5 | 1.10 | .68 | .56 | .18 | .12 |

**Where a wall breaks the box derivation**
- *Waves in y aren't kept by L.* The box writes B as a number per wave; here it is an operator and doesn't commute with P.
- *Averages vary with height.* D no longer cancels. Near a wall <eta_x eta_x> goes as U'² <v v> age⁴/4 while partners last, and as age³ once they forget (U' taken constant). B[D] holds k_x² times its slope and curvature in y. It has no sign, so it can feed as well as damp, and **a rate that grows with age isn't a second-order rate any more** once k_x eta_x is about 1.
- *"Path" near a wall.* No path crosses, as eta_y = 0 there. But P X slips though X doesn't: next to the wall X is 3e-5 and P X is 8e-3 to 1e-2 (made-up case, largest .45). So G loses no slip at second order. R keeps it through (2), hence -<uv> still starts as y³ (R7). The exchange's *force* no longer starts as y² for sure, and convergence in modes will be slow there.
- *The older wall form* (`DERIV_LRA_T.md` 9.10 to 9.17, 9.22.9) had h and an eddy-diffusion term G7, but not S. Its operator answer diverged at every angle on a net with 32 heights. Two causes were found: G7 let energy in through the bottom of a window that ended above the wall, and h grew at that badly resolved edge. With both repaired and 48 or more heights the answer stayed bounded. One growing direction inside was left open. Later its legs G R failed the test for possible two-time averages. *Lesson:* viscosity and a real wall remove that edge; they don't give h, D or S a sign. The cap answers that by assumption 2, not by derivation.

## 2. The count
K waves kept (224), N heights (64, so 2 blocks of 64 per wave by mirror symmetry), J ages. **One sum** = partners at one age, all waves and pairs of heights: 4.4 core seconds timed for 1c (`push/fast-sum/report.md`). `count.py`, `.log`; new sums counted, not timed.

| | Formula | J = 24 | J = 60 |
|---|---|---|---|
| Unknowns R / with G (real numbers) | 2 K N² / 4 K N² J | 1.8 million / 88 million | same / 220 million |
| Stored, steady (all ages of G are needed now) | 32 K N² J bytes | .7 GB | 1.8 GB |
| 1c's part of a round (evaluation, renewal) | J sums + rest | .40 h | 1.0 h |
| S and Z: pairs of ages, 2 to 3 sums each | 2 to 3 x J²/2 sums | .75 to 1.1 h | 4.6 to 6.8 h |
| **10 rounds** / 22 rounds, core hours | | **11 to 15** / 25 to 33 | **56 to 78** / 122 to 171 |
| In time: stored; 1000 steps | J²/2 answers; J²/2 sums a step | 9 GB; about 900 h | 54 GB; about 5500 h |

Rounds are 1c's guess, from one small stirred flow; 1c's own search between walls hasn't settled. A round here may do worse. Nobody has shown that 224 waves, 64 heights or 24 ages are enough.
**Cheaper without a new assumption:** only one part really needs pairs of ages, S with the partner's older past: <eta u^H> = (a part of age t-r alone) + J(t,r) K(r-s), K(a) = int_0^a J C^H. The v1 part of Z needs J sums; its other parts have no G_m and need no product over all partners. K is smooth and stops changing when partners forget. With 8 points in that age: 9 to 11 h (J = 24), 23 to 29 (J = 60) for ten rounds. That is numerics, to be checked against all pairs.

## 3. Hidden numbers
| Number | The answer |
|---|---|
| waves, heights, age step, points for K, stop rule | must not depend |
| box lengths, if the net is even | must not depend (a channel has none) |
| **last age kept** | must not depend. Memory needn't fade under the cap (judged, 1c), and D works against it: *the first thing to test* |
| **border** below which a motion counts as empty | must not depend; can be off by order one (judged). For R > 0 the cap needs no border |
| rule at an empty motion | not settled by (9) when two or more are empty |
| birth | whole, G = 1. Not a choice: the projector on motions above a border gave negative averages |
| plane average of the swirls, wave (0,0) | left out in a net; must not matter as the net grows |
| mirror and left-right symmetry, steadiness | assumed; hide states that break them |
| **start** | the steady equation has at least two answers if turbulence is one. Among turbulent starts it must not depend; "not the laminar one" has to be said in words |
| 1/2, 2 and the like | from the equations, none chosen |

## 4. By hand
- **Laminar:** R = 0 with U = (1-y²)/(2 nu) is an exact answer, no eddy stress (R5). Small R: exchange falls as R², so swirls die wherever linear motion decays.
- **No shear, walls at rest:** the exchange sums to zero, so energy falls by viscosity alone. Nothing lasts without stirring, whatever the memory does, *as long as R >= 0*. A uniform speed drops out: J carries it. F stays, since averages vary with height.
- **Two dimensions.** *Nothing varies along the stream:* the energy of v and w is conserved by the exact products of each trio for **any** T, cap included. So v and w die and then u: the exact demand is met for R >= 0. *Nothing varies across:* energy and squared vorticity both stay out of the exchange for the same reason, away from viscosity.
- **High speed, near a wall:** in wall units nu drops out of (1) to (9). Re_tau leaves only if the sums over large partners converge there. A uniform slip drops out of (4) to (8). A large swirl isn't uniform near a wall: it has its own thin layer, and enters D and F by its strength times the slope of that layer. If every size gives a like share, that is a slow drift like ln Re_tau. *Guess, not derived; no answer on kappa.* The cap isn't free of slow carrying in any case (judged).
- **Can turbulence last?** Not decided. Allowed: shear feeds R through L, exchange takes nothing in total, no bound here forbids it. Needed: waves that vary along the stream, R >= 0, a start of finite strength. That 1c lasted 20 units on a coarse net doesn't carry over.

## 5. Cheapest tests that could kill it
No reading used so far, no benchmark row. Lines to be fixed by somebody else first; mine are proposals. Times counted (.17 s a sum on 8 x 8 waves, 28 modes; .004 s on 3 x 3, 12), programs not written.
1. **Does the memory end between walls?** U and possible R made up by formula, no solving; G with cap, last age 24, 48, 96 steps, then half the step once. About 3, 10 and 40 minutes, more than twice as much for the half step. *Kills* the candidate as a steady equation with this reading: at two nets the time integral Y still changes by over 5% when the last age doubles, and no less than at the doubling before. Without cap, say apart. *A pass doesn't show* that a solved state has such R, that one exists, or that G is right.
2. **Possible averages between walls.** Closed 3 x 3 net and single trios, free start filled by 1, 10, 30%, with and without U; births whole, cap on. 2 to 8 minutes a start. *Kills* the pair "form and cap": an energy below zero by more than three times its change under half the step, in any start. *A pass* is no proof (starts tried only), and says nothing of rightness.
3. **Against exact averages, walls but no mean flow.** Gaussian start, decay for one lifetime, the exact equations on the *same* 3 x 3 waves by many draws. Read: energy by wave and height, and its wall-normal share. F and D are large here, and no such reading exists. About 10 minutes for the form. *Kills:* a miss over the line at both steps and with both answers to choice (b). One choice missing kills that choice. *A pass doesn't show* anything on shear, high speed, settled flow or large nets.

Order: 1, 2, 3. Before all: a second hand on (4) to (8), with real paths followed.

## 6. Two other ways to keep averages possible
**A limit on the exchange, not on the memory.** Each wave gets one factor a_k(t) from 0 to 1; a trio's exchange is multiplied by a_k a_p a_q; the largest factors that leave every R >= 0. Energy stays per trio, fast sums stay, answers on paths stay untouched, so S t³ and slow carrying are kept, and factors that exist always (all zero is linear motion, which keeps averages possible). *Weakest point:* it acts only when an energy is already at zero, one number per wave slows good exchange with bad, and "largest" for many waves at once needs a measure: a new choice with no sentence of physics behind it.

**One memory for the trio instead of three.** Gain and loss of a trio come from one random push shared by its three members, so the gain is a square and energy closes per trio. This is the known way of making such equations possible (Kraichnan's later models; Bowman, Krommes & Ottaviani 1993, cited from our own record, not opened). The trio's memory would come from (4) to (8) written for three swirls that move together. *Weakest point:* a square needs that memory to be of positive kind, and with shear nothing says it is; making it so was where our wall form's successors got stuck. Between walls it acts on three heights at once: N³ numbers per trio, not affordable unless it splits into factors, which brings the swept memories back.

## 7. Not checked
A judge; paths followed exactly; full answers inside (5) between walls; the cap inside it; sums timed; whether D is bounded once swirls forget; F and D in the literature. Searched in our derivations, ledger, book, push pages: "displaced", "drift", "D_22", "inhomogeneous", "slip". Hits: `DERIV_LRA_T.md` 8.3 and 8.6 list U'' terms, the drift and the spread (S2, S3, F2, F3) as owed, not worked out; F is hinted at in its S5. Ledger negatives: none binds a tensor memory of this kind; its nearest is "C = G R isn't possible by itself", which is why (9) is there.

**Status (coordinator, 27 December 2026):** a hint, stored word for word; judge Irmtraud rules on it. Nothing is built on it before that.
