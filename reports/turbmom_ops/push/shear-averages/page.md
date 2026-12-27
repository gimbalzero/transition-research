# Reading A: every equation as programmed (Kreszentia, 27 December 2026)
Frozen text: `frozen.md` with its amendment, the judge's C1 to C11, and the judge's addendum (`judge/push_shear_averages_gate_addendum.md`), which holds where they differ. Programs: `run/`; hashes at the end. Nothing here is a result.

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
M² = <Y_X - Y_a, Y_X - Y_b>/<Y_a, Y_b>, <,> over the waves of the group and nine entries, a and b even and odd pairs; a negative M² is shown as 0. Y_X at 72 ages, the wider net. 2000 redraws of pairs within halves, seed 7, one set for all forms; 2.5 and 97.5% ends. Each end is moved outwards by the *sum* of the age change of Y_X and the half-step change of the draws. The label change moves no end (addendum 4). For a difference of two forms: both forms' changes plus twice the draws'.
*Settled (C5, new):* |Y(72 ages) - Y(48)|/|Y(72)| <= .03. *Label change,* printed only: |Y(W) - Y(low net)|/|Y| at 48 ages, waves missing in the low net counted as empty.
**Lower net (addendum 4), S tau0 = 2 and 4:** the same draws program with labels <= 3 (d = 1) and <= 6 (d = 2), same numbers of pairs, seeds 111, 112, 211, 212, also with 100 pairs at half step. M of the candidate there uses its closure on that net at 48 ages; its age change is taken from the wider net. Both upper ends, M(lower) - M(wider) and M(wider) - M(lower), are widened by both nets' changes.
**C8 sets (addendum 1):** 16000 pairs, seeds 901, 902, 911, 912, d = 1, to .125 tau0; never pooled, never read for a cell.

**Words, as programmed**
1. *Misses* needs the candidate settled. *Follows* needs memory off (both) and trivial settled too; else "averages near, memory not tested". A rival that is broken counts as such, not as unsettled.
2. "Half width above .06" is taken on the ends after they are moved.
3. Half step above .01: undecided. If only 1 tau0 is settled the run stops there; an unsettled cell gets no draws.
4. A miss counts only if the upper ends of M(d = 1) - M(d = 2) and, at d = 2, of M(lower) - M(wider) are both <= .10; else it is "the net's" or "the cut's" and blocks "go on". Without a settled d = 1 partner it is "the net's".
5. A "follows" counts only if the upper end of M(wider) - M(lower) is <= .10 at d = 2. "Trivial follows": its upper end <= .25.
6. Where memory off without cap is broken, "follows" needs memory off **with** cap to be worse by at least .05.
7. C8 for start II, S = 0 and S tau0 = 4, is made after start I is complete.

## 5. Checks
| Check | Log | Outcome |
|---|---|---|
| Design's made-up case replayed with these programs, design's settings | `logs/check_replay.log` | every printed figure of `seen.log` compared is met |
| Second code for (1) to (8), typed from the page in 3x3 matrices by me, trios dropped, all seven forms, net of 26 waves, S = 1.7, made-up start | `logs/check_second.log` | see log: the gap falls with the square of the step. *I had read `joined.c` before, so it isn't blind* |
| Partners off against an adaptive integrator (line: 1e-6), and the closures' linear steps; energy made by partners; partners' part against a direct sum over trios; order of the steps | `logs/check_draws.log` | see log |
| Exchange sum (line: 1e-12) | `logs/closures.log`, each solve | met: at most 7e-13 in all 216 solves, all finite |
| C8, start II (16000 pairs, closures on all waves), S = 0 and S tau0 = 4 | `logs/early_read_II_0_c8.log`, `logs/early_read_II_4_c8.log` | met: M .019, half width .014; M .021, half width .016 (candidate and 1c alike) |
| **Exchange sum, short-age closures of start II (for C8)** | `logs/early_closures_II.log`, `logs/check_sum.log` | **MISSED at S tau0 = 4: 2.1e-12 (candidate, 24 ages), line 1e-12.** At S = 0: 9.9e-13. By C8 this stops everything; no draw of start II was made |
| Half step, start I: other numbers than at full step? | `logs/check_half_I.log` | yes in all 20; change of the mean at most 4e-5 (line .01) |
| **C8 at S = 0, start I** | `logs/early_read_I_0.log` | **M .019 (<= .05), but half width .023: over the line of .02. C8, first set: missed by noise (.023 against .02), M .019.** Stands as a miss. Second set: section 4 |
| C8, second set (16000 pairs), S = 0, start I | `logs/early_read_I_0_c8.log` | met: M .027 for candidate and 1c, half width .010 |
| C8 at S tau0 = 4, start I (16000 pairs) | `logs/early_read_I_4_c8.log` | met: M .021 for candidate and 1c, half width .013 |

**Reading program tried on made-up draws** (a closure's Y plus noise, never exact ones), d = 1, start I: the words and the whole-answer logic come out as frozen. In that trial I saw M of the closures against the candidate in one cell in shear (S tau0 = 2, 1 tau0); not saved, not in any log.

**Settling, d = 1, start I** (`logs/settle_I_1.log`): steps are fine everywhere (.002 or less). Labels 3 against 4 are fine at S = 0; in shear they are over .03 at 1.5 tau0 for all forms but the trivial one, and at S tau0 = 4, 1 tau0 for memory off only. This was seen before the addendum was written.

**Settling, all cells** (`logs/settle_*.log`): every form, start, net, shear and age is settled by ages (largest change .0016, line .03). Label changes at d = 2 (print only): at S = 0 all <= .03. In shear the candidate is above .03 in 7 of 8 cells: start I .036, .055 (S tau0 = 2, at 1 and 1.5 tau0), .052, .108 (S tau0 = 4); start II .028, .040, .038, .081. In those seven "the cut flow isn't settled there, so this isn't a statement on an uncut flow."

**Count before the cost** (`logs/count.log`): all eight d = 2 cells are settled, so four misses across both starts and both shears are possible: exact draws in shear go on.

**The exchange sum of start II, what is known** (closures only): the measure is the largest |sum of tr X| over the ages, over the largest sum of |tr X|; that choice is mine, the gate doesn't name one. Start II, S tau0 = 4, candidate: 1.5e-12 (12 ages) and 2.1e-12 (24) to .125 tau0, 3.7e-14 over 1.5 tau0 with 48 ages. Over the sum of all |X| entries it is 1.2e-12, still a miss. The line isn't changed.

**Is it rounding? Shown after the stop, closures only** (`run/check_long.py`, `logs/check_long.log`): yes, and it comes from the cap.
- The same program with 80-bit long doubles in place of doubles, same inputs: start II, S tau0 = 4, at most 2.0e-18 in place of 2.2e-12, for 6, 12, 24 and 48 ages, candidate and 1c.
- Adding the double program's X up in long double changes nothing (2.1e-12 stays): the rounding is in X, not in the sum.
- Without the cap the double program gives at most 3e-16 everywhere.
- Against the number of steps (candidate): 8.7e-13, 1.5e-12, 2.1e-12, 2.1e-12 at 6, 12, 24, 48 ages: it levels off. My first note, that it grows with shorter steps, was too simple.
- The averages R of the two programs differ by at most 2.2e-13 of the largest entry.
- Likely route, not isolated: the cap finds its direction by a numerical search, so waves with n3 = 0 lose their mirror symmetry by about 1e-13 (1e-20 without the cap), and the exchange cancels only if they keep it.
- *Limits:* the long-double program is the same source translated, so it tests rounding, not the equations. Its inputs (frames, linear steps) stay double.

**Ruling (second addendum, binds):** the miss stays recorded, the line stays 1e-12, the mirror solves that missed aren't used. Before any draw of start II, `run/all_waves.py` for both starts: the eight short-age solves on all waves must meet 1e-12 overall and age by age, and the candidate's Y at d = 1, S tau0 = 4 on all waves and with the mirror must agree to 1e-6 at 1 and 1.5 tau0. C8 of start II then uses the all-wave closures. My long-double check was made before I read the ruling.

**Its outcome** (`logs/all_waves_I.log`, `logs/all_waves_II.log`): all lines met for both starts. Exchange sums on all waves: at most 1.0e-15 overall, 1.1e-15 age by age. Y on all waves against the mirror: 2.1e-13 (start I), 9.1e-14 (start II), line 1e-6.

**Start I is complete**, read before start II's short-age closures were solved. Its outcome is kept apart, in `start_I.md`, while the exchange sum is being ruled on: a judge of that question should not open it or `logs/cells_I.log`.

**A slip in the order (mine):** while trying the changed programs I started the S = 0 set with seed 901 once, before these hashes were pushed, in a scratch folder. No value of it was read or printed. The folder was deleted (nothing had been saved) and the set was made after the push; the seed fixes the draws.

## 6. Hashes
See `run/HASHES`, written at each push of the programs.
