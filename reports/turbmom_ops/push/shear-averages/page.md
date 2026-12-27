# Reading A: every equation as programmed (Kreszentia, 27 December 2026)
Frozen text: `frozen.md` and the judge's C1 to C11. Programs: `run/`; hashes at the end. Nothing here is a result.

## 1. Flow and start
A = S e1 e2^T; k(t) = exp(-A^T t) n/d: k = (n1, n2 - S t n1, n3)/d, n whole and fixed, |n_i| <= W (W = 4 at d = 1, 8 at d = 2). nu = .08. S = 0, 1.2461, 2.4922. T = 2.4075; read at 1.605 and 2.4075.
R_k(0) = c f P D P, f = k² exp(-k²) for 0 < k² <= 4, D = 1 (I) or diag(.5, 1.5, 1) (II), c per start and d so that the sum of tr R over all waves is 3.
*Label units:* the programs use k = n, speeds over d, nu over d². S, times and M don't change.
**A trio (k, p, q = k - p) or (k, q, m = k + q) counts only if all three labels are in the net,** in the exact equations, X, h, S and Z.

## 2. Closures (`joined.c`, `joined.py`, `closures.py`)
L_k = -A + 2 k k^T A/k² - nu k². P = 1 - k k^T/k². V^k_abc = ½(P_ab k_c + P_ac k_b). Averages are real. C_q(t,r) = G_q(t,r) R_q(r) for t >= r, C_q(r,t) = C_q(t,r)^T.

    R' = L R + R L^T + X
    X_ag = Y_ag + Y_ga,  Y_ag = sum_{p+q=k} int_0^t dr V^k_abc(t) [ 2 C^p_bd(t,r) C^q_ce(t,r) V^k_fde(r) G^k_gf(t,r) - 4 G^p_bf(t,r) V^p_fde(r) C^k_gd(t,r) C^q_ce(t,r) ]
    G'(t,s) = (L - h) G + P sum_q [ B_m S_q + B_q Z_q ],  G(s,s) = P          h, S, Z, c, j, B: (4) to (8) of next-form/page.md as printed

| Form | Memory | Cap |
|---|---|---|
| candidate; the same without cap | all of (3) to (8) | yes; no |
| 1c | S = Z = 0; in h, C_q(t,r) is replaced by G_q(t,r) R_q(t) | yes |
| linear + h | S = Z = 0, h from (5) | yes |
| round | as linear + h; in G, L is k k^T A/k² - nu k²; full L in R | yes |
| memory off | h = S = Z = 0, G is linear motion | yes; no |
| trivial | Y' = L Y + Y L^T + P(t) X_k(t) P(t), X_k of candidate + cap at S = 0; Y(0) = 0 | - |

*Cap:* at every evaluation and every pair (t, s): G becomes M G, 0 < M <= 1 the least change with M G R(s) G^T M <= R(t) (`cap2`, unchanged).
*Steps:* t and s share one grid; linear step by its own fine propagator, the rest by predictor and two corrector rounds, trapezoid in every memory integral. 48 and 72 ages.
*Without cap* is shown until "broken": not finite, or some R_k with an eigenvalue below -1% of the start's total energy. 48 ages, no settling, no word.
**Changes to the design's `joined.c`:** `dead = 2` drops trios with an outside leg from h, S and Z; `opt 5` switches the memory off. Nothing else.

## 3. Exact draws (`draws.py`)
    du/dt = L_k u - i P_k k_j (u_j u)_k,   all labels in the net
Classical fourth-order steps on the partners' part, L (shear, pressure, viscosity) by its own propagator; 96 steps over T. Products on 15³ (d = 1) or 25³ (d = 2) points, no aliasing. Start: Gaussian, <u u^H> = R(0). Pairs (u, -u): 4000 and 2000; seeds 101, 102, 201, 202, one stream per block of 25 pairs, the same for all shears.
Y of a pair = Re(u u^H) - Re(u_lin u_lin^H), u_lin the linear motion of the same draw, averaged over u, -u and the x3 mirror images.

## 4. Reading (`read.py`)
M² = <Y_X - Y_a, Y_X - Y_b>/<Y_a, Y_b>, <,> over the waves of the group and nine entries, a and b even and odd pairs; a negative M² is shown as 0. Y_X at 72 ages, the wider net. 2000 redraws of pairs within halves, seed 7, one set for all forms; 2.5 and 97.5% ends. Each end is moved outwards by the *sum* of: label change + age change of Y_X, and the half-step change of the draws. For a difference of two forms: both forms' changes plus twice the draws'.
*Settling:* |Y(W) - Y(low net)|/|Y| at 48 ages, waves missing in the low net counted as empty (3 and 6 labels); |Y(72) - Y(48)|/|Y(72)|.

**My readings where the frozen text leaves room (none changes a line; say so before the first draw in shear if one is wrong):**
1. A cell is settled if the forms its word needs are: candidate, memory off with and without cap, trivial. For 1c, linear + h and round the changes are printed and widen their ends.
2. "Half width above .06" is taken on the ends *after* they are moved. This is the stricter way.
3. Half step above .01: undecided. A run stops at 1 tau0 if only that age is settled.
4. If the d = 1 partner of a miss isn't settled, the miss counts as "the net's". A "net's" miss also blocks "go on".
5. "Trivial follows" means its upper end <= .25.
6. C8 is made for start I now and for start II at S tau0 = 4 only when start I is complete (C11).

## 5. Checks
| Check | Log | Outcome |
|---|---|---|
| Design's made-up case replayed with these programs, design's settings | `logs/check_replay.log` | every printed figure of `seen.log` compared is met |
| Second code for (1) to (8), typed from the page in 3x3 matrices by me, trios dropped, all seven forms, net of 26 waves, S = 1.7, made-up start | `logs/check_second.log` | see log: the gap falls with the square of the step. *I had read `joined.c` before, so it isn't blind* |
| Partners off against an adaptive integrator (line: 1e-6), and the closures' linear steps; energy made by partners; partners' part against a direct sum over trios; order of the steps | `logs/check_draws.log` | see log |
| Exchange sum (line: 1e-12) | `logs/closures.log`, each solve | see log |
| **C8 at S = 0, start I** | `logs/early_read_I_0.log` | **M .019 (<= .05), but half width .023: over the line of .02. MISS, by noise. Nothing exact goes on until the coordinator decides** (told 11:09 UTC, with the judge since; this first outcome stays here whatever is ruled) |
| C8 at S tau0 = 4 | - | not run |

**Reading program tried on made-up draws** (a closure's Y plus noise, never exact ones), d = 1, start I: the words and the whole-answer logic come out as frozen. In that trial I saw M of the closures against the candidate in one cell in shear (S tau0 = 2, 1 tau0); not saved, not in any log.

**Settling, d = 1, start I** (`logs/settle_I_1.log`): steps are fine everywhere (.002 or less). Labels 3 against 4 are fine at S = 0; in shear they are over .03 at 1.5 tau0 for all forms but the trivial one, and at S tau0 = 4, 1 tau0 for memory off only.

## 6. Hashes
See `run/HASHES`, written at each push of the programs.
