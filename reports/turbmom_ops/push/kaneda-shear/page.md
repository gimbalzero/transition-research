# Kaneda's theory with shear (Ermengild, 29 December 2026)
**Status (29 December):** steps 1 to 3 written; R1 done; R2 (settled state in shear, small net) running: S = 1 settled at base numbers with no average below zero, not yet a word, since half step, longer memory and larger net are still running (expected end: about two hours); one control replaced (lines.md).

## 1. The record: does it close the task?
**No, but it holds most of step 2, and one bad sign.** Paths from `reports/turbmom_ops/`.

**Already done, not to be done again**
| Asked in step 2 | Record | State |
|---|---|---|
| The memory with shear, from the equations | `push/next-form/page.md`, (3) to (8): Kaneda's step (second order in the partners, read on paths) with the main flow in full in the zeroth order. Exact at that order for any gradient and age, with viscosity; two hands | JUDGED |
| Straining *and* turning | both come out of it, the turning part from the scattered pieces | JUDGED |
| A uniform ride changes nothing | holds for (3) to (8) | JUDGED |
| Without shear, Kaneda | yes, **plus a viscous term** that the published equations don't have; it falls with viscosity | JUDGED |
| Energy trio by trio | one trio average for three legs; holds whatever the answers are | JUDGED |
| Possible averages | **refuted without a cap, in time:** a round start put suddenly in shear goes below zero within a lifetime at S tau0 = 1.5, 3 and 6 (`push/round-start/report.md`, `judge/push_round_start_audit.md`). The cap that stops it is barred here, and its choice moves the exchange by up to 26% on small nets between walls (`push/ruler-check/report.md`, hint) | JUDGED |

**Open, so new here**
1. **The choice.** Several ways of putting full answers into (6), (7), (8) are equally exact at second order; they move the turning part by 5 to 42% on a made-up spectrum. No page asks whether an exact case forces one. This is the title question: with bare answers the shear's place in the memory is known, with full answers it isn't.
2. **A settled state in shear.** The bad sign above is for a sudden start. The brief's stop asks for a settled state; that was never solved for (3) to (8), at any shear.
3. **Weak exchange with unequal losses,** by hand, for this form.
4. **Momentum in weak shear** for (3) to (8). The low figures on record are for Kaneda's theory and 1c, not for this form.

**Order I propose:** 1 and 3 on paper; then 2 on a small stirred net at weak and moderate shear, because it can stop the form for the least cost; 4 only if 2 is passed.

## 2. Paper
Signs as in `push/next-form/page.md`: A the main gradient, L_k linear motion of wave k (straining, turning, pressure, viscosity), u_q a partner, m = k + q the bent swirl, h_k the loss by partners' pressure, B_m what a piece feels at m and not at k. **The equation is that page's (3) to (8);** I add nothing to it. In (7) the first term is taken as - c_q(r,t) q^T (corrected later by a judge).

### 2.1 An exact case at any strength and any shear: partners that forget at once
**Why this case.** At second order all ways agree, so only an exact case beyond it can force one. If partners are drawn anew at every moment, <u_q(t) u_q(t')^H> = 2 D_q delta(t-t'), averages close exactly, however strong partners and shear are.

**Derivation.** Sit on a fluid particle X(t) and call y the distance from it. The nudge v there obeys

    dv/dt = Λv - P[ (u(y) - u(0)).grad v + v.grad u ],      Λ = main flow, pressure, viscosity

Drawn-anew partners look the same from any particle, since <u_j(0) d_j u_i(y)> = 0 without divergence. So w = <v>, one vector for each wave m, obeys

    (a) dw_m/dt = L_m w_m + sum_q sum_ij D_q,ij ( b_q^i b_-q^j w )_m,       w_m(s) = nudge if m = k, else 0
        b_q^i takes w_m to m+q:  -i P_(m+q)[ m_i w_m + (w_m.q) e_i ],   and leaves  +i m_i w_m  at m
    (b) G_k(t,s) nudge = P_k sum_m w_m(t)

The nudge's own path shift adds <(xi.grad)u> = sum q_l q_j D_ij xi_l = 0. A uniform ride (q -> 0) gives b = 0: harmless at every order. Nothing is assumed.

**What it says.** Carrying cancels in the sum over m, so pressure and linear motion are all that is left:

    (c) d/dt sum_m w_m = sum_m [ L_m - h_m - f_m ] w_m      h_m = partners' pressure loss of wave m
        f_m = 2 sum_q (m'.q)/m'² D_q m q^T,  m' = m + q     the nudged path meets the partner's own forgetting

*A swirl on its path is a sum of pieces, and each piece is strained, turned, damped **and forgotten** at the wave where it is now.* That is where shear enters the memory. f_m is (7) with a partner whose linear loss is large: B_q Z_q stays finite however fast it forgets. (My first (c) lacked f_m; the program showed it, and the term follows from (7).)

**Held against the ways of putting full answers in**
| Way | Fast partners |
|---|---|
| Kaneda's own, no shear | -h_k sum w_m where (c) has -sum (h_m + f_m) w_m. **Not exact:** h_m from fourth order on; f_k at second order already, if partners forget by their own loss |
| (3) to (8) as taken (G_m, G_k inside, B_m without loss) | L_m - L_k is there, h_m - h_k isn't. Also the piece is fed by the whole G_k, where (a) feeds it from what is still at k. Not exact |
| forgetting put into B beside viscosity | (c) holds for once-bent pieces; the feeding is still wrong. Not exact, **and no longer Kaneda's theory without shear** |
| bent swirl by linear motion only | drops h_m altogether. Not exact |

**So no way on the list is forced.** The only one exact here keeps every piece w_m of every nudge. And two demands exclude each other: *exact for fast partners* and *Kaneda's theory without shear*. Kaneda's step treats L at the piece's wave and the loss at the first wave; without shear and viscosity that shows only at fourth order.

**Program** (`programs/fast.py`, lines R1). Known answers met: (c) holds; the second-order kernel's miss falls as d² (halving d divides it by 4); a uniform partner does nothing. At strengths where the answer falls to .7 and .3 of the linear one, **every way misses**, by .5 to 5% of the linear answer, Kaneda's own by 4 to 12%, with and without shear. Net error there .001 to .009 (the line asked .001: met only for the weaker cells). As the lines say, nearness chooses nothing. The slips are kept in `fast_first_wrong.log` and `fast_second_wrong.log`: step too long, f_m missing, two projections forgotten in my code.

### 2.2 Choices, and what forces them
| Choice | Forced by | |
|---|---|---|
| Main flow in full in the zeroth order | the demand at S t³, and rapid distortion | forced |
| Read on paths | a uniform ride | some moving frame is forced; *nudged* paths by C = G R only |
| C = G R at the earlier time | Kaneda's theory; exact at second order except for shear and viscosity times trio | **gap** |
| Full G_m, G_k inside S and Z | nothing (2.1) | **gap** |
| No loss in B | only the wish to have Kaneda's theory back; the exact case says otherwise | **gap** |
| Three legs' memories multiplied | nothing | **gap** (Kaneda's own) |
| Numbers | none | - |

### 2.3 By hand
- **Uniform ride:** nothing changes, at any order, for (3) to (8) and for (a).
- **No shear:** Kaneda's theory plus the viscous term.
- **Weak exchange, unequal losses, settled, any shear:** T = int (G x G x G) sigma with linear answers is exactly the settled trio average, since it solves (L_k + L_p + L_q) T + sigma = 0 along the moving waves. **Right at leading order.** An unstirred swirl then gains the variance of its true second-order answer, so averages stay possible. At the next order a swirl disturbed alone has a foursome that dies at the sum of its own four losses, as it must; disturbances shared by two legs are missing. **Wrong at the first correction,** like Kaneda's theory and all pairs.
- **Energy:** one T for three legs; exact.
- **Possible averages:** shown at weak exchange (above); refuted in a sudden start (record); *in a settled state at strong exchange not shown:* step 4.

### 2.4 Is there a form without the gap?
Kraichnan's pair equations written for the flow *as seen from one marked particle* contain (a) exactly, need no number, don't notice a uniform ride at any order, and have a real system behind them, so averages stay possible without a cap. That is known work (Belinicher and L'vov 1987, from memory, not looked up). **Price:** averages then depend on the distance from the marked particle, although the fluid's don't; which distance to believe is a choice again; each average carries two waves in place of one. I don't propose it here; it isn't Kaneda's theory. I name it because every gap in the table's middle rows closes there together.
