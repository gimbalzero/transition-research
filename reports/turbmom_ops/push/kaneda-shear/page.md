# Kaneda's theory with shear (Ermengild, 29 December 2026)
**Status, version 2.2 (29 December, 16:25 UTC).** *Question now:* does Kaneda's theory with shear keep possible averages in a settled state? *Answer so far (screen, one hand, not judged):* yes, at shear 1/3 and 1 on small stirred nets, with half the step, longer memory and a larger net. *Failed:* no way of putting full answers in is forced (2.1), so the form still has gaps; its stress is 6 to 16% off, too low in weak shear and too high in stronger shear. *Judged:* nothing on this page. *New (3b):* the change of sign comes from the longest streak's cross-shear motion, which the exchange drains too slowly once shear is strong. *Next:* the judge has sections 2 and 3 and the plan for a shear flow without walls and without stirring (lines.md, R3; pilot with exact draws done, no run of the form).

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
Kraichnan's pair equations written for the flow *as seen from one marked particle* contain (a) exactly, need no number, don't notice a uniform ride at any order, and have a real system behind them, so averages stay possible without a cap. That is known work (Belinicher and L'vov 1987, from memory, not looked up). **Price:** averages then depend on the distance from the marked particle, although the fluid's don't; which distance to believe is a choice again; each average carries two waves in place of one. I don't propose it here; it isn't Kaneda's theory. I name it because every gap in the table's middle rows closes there together. **Since then** (judged, `push/from-one-particle/page.md` on Ada's branch): in a small flat flow without a ride, pair equations seen from one particle leave the small swirls about 30% too little energy, because they count the particle's own speed as forgetting. So it isn't a cheap way out.


## 3. A settled state in shear, small net (R2; screen, one hand)
Lines and numbers: `lines.md`. Every figure: `programs/logs/read_all.log`. Shear 1/3 and 1 are .4 and 1.1 of a swirl's lifetime.

**Known answers**
| | Result |
|---|---|
| Judged round-start program, sudden shear 1, 2, 4 | same lowest averages: -.00189, -.0054, -.0191 |
| No exchange | energy .36% below my own linear integration, .09% at half the step |
| No shear stays round | yes, stress 0 |
| Weak exchange in shear, against draws | energy .990, stress 1.013: inside the line |
| Exchange sum | 1e-11 of the energy or less |

**Impossible averages: none in any settled state**
| Shear | Base | Memory 1.5 times longer | Half step | Larger net | Settled |
|---|---|---|---|---|---|
| 0 | none | not run | not run | not run | yes |
| 1/3 | none | none | none | none | yes, all (half step: .06%) |
| 1 | none | none | none | none | yes, all (half step: 1.0%) |

So the line that stops the form isn't met at either shear. (The half step at 1/3 first ended at t = 9, where it wasn't settled: 5.3% a period. By the line that was "can't tell", so it was run on to 15.) This shows it for these cells only; it is no proof. The lowest averages belong to waves that have just come in, and are as small in the draws.
**Shear 2 (added, no line, base numbers only):** below zero for a while *on the way* (t = 4.75 to 7), at worst -.0010 of the energy, in the longest streak; gone in the settled state. That agrees with the record: a sudden start is where it fails.

**How far off** (form / draws; the draws' own error is .2 to .6% in energy, .6 to 1.9% in stress)
| Shear, net | Energy | Stress | All averages off by |
|---|---|---|---|
| 0 | .972 | - | .06 |
| 1/3 | .963 | .934 | .08 |
| 1/3, larger net | .936 | .902 | .10 |
| 1 | 1.069 | 1.110 | .19 |
| 1, larger net | 1.089 | 1.160 | .35 |
| 2 | 1.297 | 1.294 | .34 |

- **Too little stress in weak shear, too much in stronger shear.** The miss doesn't shrink on the larger net; it grows.
- **At shear 1 the longest streak carries it** (wave (0,0,1): u1² 23% too large, 42% on the larger net); waves that vary along the flow are within 5%.
- **The shear's place in the memory hardly matters here.** At shear 1, bent swirls moving linearly change the energy by .3%, and so does leaving all scattered pieces out. So this miss isn't cured by choosing among the ways in 2.1; I read it as Kaneda's own step being off, as it already is without shear. That reading is not tested.
- A definition does matter on so small a net: dropping partners that lead out of the net moves energy by 3 to 6% and stress by 8%. It lands nearer the draws at shear 1 and farther at 1/3. Nothing is chosen from that.

**Not checked:** a second hand; time step of the draws (energy alone is kept to 1e-5); shear 0 and 2 beyond base numbers; nets larger than 17.5; any flow without stirring.

## 3b. What turns the miss (after the judge's commit 2d5df3b; not part of what the judge has)
**Ada's question:** the miss changes sign between shear 1/3 and 1; is it the longest streak alone, and what feeds it too much? Nothing new was run. For a wave that doesn't vary along the flow, k stays put, so its settled averages alone give what the exchange X does to it: 0 = L R + R L^T + f P + X (`programs/streak.py`, `logs/streak.log`).

**Is it the streak alone? For the stress at shear 1, yes; for the energy, no; at shear 2, no.** Form / draws:
| | Stress, all | Stress without (0,0,1) | Energy, all | Energy without (0,0,1) |
|---|---|---|---|---|
| 1/3 | .934 | .909 | .963 | .962 |
| 1 | 1.110 | 1.011 | 1.069 | 1.047 |
| 1, larger net | 1.160 | **.923** | 1.089 | 1.030 |
| 2 | 1.294 | 1.240 | 1.297 | 1.287 |

**What feeds it: its own cross-shear motion u2, which the exchange drains too slowly.** Loss rates of the streak by exchange, form / draws:
| Shear | u2² | u1 u2 | u1² | so u2² | u1 u2 | u1² |
|---|---|---|---|---|---|---|
| 0 | .345 / .337 | - | .345 / .335 | .98 | - | .98 |
| 1/3 | .312 / .300 | .593 / .596 | .446 / .437 | .97 | .97 | .97 |
| 1 | **.183 / .218** | **.541 / .620** | .800 / .793 | 1.13 | 1.26 | 1.23 |
| 1, larger net | **.142 / .200** | **.451 / .547** | .758 / .761 | 1.24 | 1.46 | 1.42 |
| 2 | **.070 / .114** | **.756 / .854** | 1.341 / 1.314 | 1.26 | 1.40 | 1.37 |

- The streak's own loss (u1²) is right within 2%. The fault is one step earlier: too much u2 is left, it lifts more of the main flow, and u1u2 is damped too little as well.
- Shear weakens the net drain of u2 in the draws too (.34, .30, .22, .11). In the form it weakens **too fast**, and crosses from slightly too strong to too weak between 1/3 and 1. That is the change of sign.
- *Limits:* the averages are taken once a shear period, the same moment for form and draws, and X is a net figure (drain less what is given back), so I can't say which of the two is wrong. (0,1,0) and (0,1,1) are too large at shear 1 as well, with too little loss of u1², a second fault that this doesn't explain.

**A guess at why, not tested:** a strong slow streak is itself a main flow for the oblique waves riding on it, and bends them many times over in the same sense. The form takes the true main flow in full, but a streak only to second order. If that is it, the drain comes right when the longest streak is handled like the main flow, on the same net. What would refute it: the drain of u2 stays too weak. That test needs its own lines first.

## 4. Lab book entry (for Ada to enter)
**Kaneda's theory with shear, first round (Ermengild, 29 December 2026).** *Label: paper by one hand; runs screen, one hand; not judged.*
- **Question.** Where does a uniform shear enter the memory of a trio when full answers are put in, and does the result keep possible averages in a settled state?
- **Reasoning.** Partners that forget at once close exactly at any strength and shear: dw_m/dt = L_m w_m + sum D b_q b_-q w, G = P_k sum_m w_m. Summed: d/dt sum w_m = sum (L_m - h_m - f_m) w_m. Each piece of a swirl is strained, turned, damped and forgotten at the wave where it is now.
- **Outcome.** (1) None of the ways on record of putting full answers in is exact there, so none is forced; "exact for fast partners" and "Kaneda's theory without shear" exclude each other. (2) Settled in shear 1/3 and 1 on small stirred nets: no average below zero, at half the step, longer memory and a larger net. (3) Stress against exact draws: 6 to 10% low at shear 1/3, 11 to 16% high at shear 1, not shrinking on the larger net; at shear 1 the longest streak carries it.
- **What broke.** The hope that an exact case picks the form. Not broken: possible averages, once settled; below zero only on the way there (shear 2).
- **What it taught.** At shear 1 the open choice in the shear's place moves the energy by .3%, the total miss is 7 to 9%. So the next gain is probably not in that choice. On a net, waves that leave carry energy out; without stirring that is 44 to 66% of what the shear gives, so gain = viscous loss is the wrong check.
- **Open.** A second hand; a flow that lives on shear alone; where the miss of Kaneda's own step comes from.
