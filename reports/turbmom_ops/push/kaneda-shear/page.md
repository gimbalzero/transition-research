# Kaneda's theory with shear (Ermengild, 29 December 2026)
**Status, version 2.2 (30 December, 10:19 UTC). So far Kaneda's theory with shear has earned nothing over the ordinary pair closure.** *Stirred flow, shear 1, good net (3f):* pairs nearer to exact draws; form 14% and 25% too high in energy and stress, pairs 6% and 13% too low; both miss. *Decaying flow, weak shear, no edge (`endless_box.md`, 8c):* no miss seen for either in the momentum answer (limits 8%), can't be told apart; beside it, without shear the form's energy left is up to 11% too low, pairs within .6%; diagnosis (8d, not judged; confirmed by a second coder, in part against print): Kaneda's step alone does it. *Audited:* both results upheld with limits (`judge/push_kaneda_r5_flow_c_audit.md`). *Judged:* sections 2 and 3c and the endless box sound with limits, section 3 upheld with limits. *Not judged:* 3b, 3d, 3e, the memory tests. *Exam with strong carriers* (`push/v3-motion/exam_22_result.md` on `claude/v3-motion`, scored by Ealhswith, PROVISIONAL): both closures miss, on opposite sides; change of band energy at t = 1.2: draws +4.2%, form +2.4%, pairs +15.9%. So the claim made for 2.2 isn't borne out. Why the form gains too little: `why_low.md`, a diagnosis, unjudged. *Rivals' round on both ends* (Ada): my page is final, no form (`push/both-ends/kaneda-side/page.md`), judged: "no form" stands, the page was unsound as first worded and is corrected; my hand work on look-back 1 to 2 waits. *Done, audited, upheld with limits:* the exact flow's own return of the streak (3h): looking back 2 units, on the stirred flow at shear 1, net 17.5, the form gives back more than the flow, pairs aren't seen to be off; the number depends on the age.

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

The nudge's own path shift adds <(xi.grad)u> = sum q_l q_j D_ij xi_l = 0. A uniform ride (q -> 0) gives b = 0: harmless at every order. Assumed: the partners are as just said.

**Corrected by the judge:** (c) is **not exact as printed**. The sum leaves a piece *along* m that the projected h_m drops: exactly, h_m has [m+q - 2m (m+q).q/m²] q^T where (5) has (P_m q)(P_m q)^T. On my 26 symmetric partners it is tiny, so my program didn't show it. (a) and (b) stand, for partners that are imposed, the same everywhere, Gaussian, and don't react to the nudge.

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

**Program** (`programs/fast.py`, lines R1). Known answers met: (c) holds up to the piece along m (see the correction); the second-order kernel's miss falls as d² (halving d divides it by 4); a uniform partner does nothing. At strengths where the answer falls to .7 and .3 of the linear one, **every way misses**, by .5 to 5% of the linear answer, Kaneda's own by 4 to 12%, with and without shear. Net error there .001 to .009 (the line asked .001: **missed** by both cells whose net was checked, .0012 and .0093; shear 2 and age 2 were dropped after they blew up). As the lines say, nearness chooses nothing. The slips are kept in `fast_first_wrong.log` and `fast_second_wrong.log`: step too long, f_m missing, two projections forgotten in my code.

### 2.2 Choices, and what forces them
| Choice | Forced by | |
|---|---|---|
| Main flow in full in the zeroth order | the demand at S t³, and rapid distortion | forced |
| Read on paths | a uniform ride | some moving frame is forced; *nudged* paths by C = G R only |
| C = G R at the earlier time | Kaneda's theory; exact at second order except for shear and viscosity times trio | **gap** |
| Full G_m, G_k inside S and Z | nothing (2.1) | **gap** |
| No loss in B | only the wish to have Kaneda's theory back; the exact case says otherwise | **gap** |
| Three legs' memories multiplied | nothing | **gap** (Kaneda's own) |
| The rate at second order used at all ages, h acting on the present answer; trios at the start dropped; partners' full or linear answers in S and Z; label at the earlier time (added by the judge) | nothing | **gaps** |
| Partners that lead out of the net | nothing: true paths (A) and the cut equations' own carrying (B) are equally exact at second order, 3c | **gap** on a net; in a fluid the two are one |
| Numbers | none | - |

### 2.3 By hand
- **Uniform ride:** nothing changes, at any order, for (3) to (8) and for (a). *On a net* only for an exactly uniform one (q = 0): a nearly uniform partner costs A a loss at every edge, and B one where waves leave (judged).
- **No shear:** Kaneda's theory plus the viscous term.
- **Weak exchange, unequal losses, settled, any shear:** T = int (G x G x G) sigma with linear answers is exactly the settled trio average, since it solves (L_k + L_p + L_q) T + sigma = 0 along the moving waves. **Right at leading order.** An unstirred swirl then gains the variance of its true second-order answer, so averages stay possible. At the next order a swirl disturbed alone has a foursome that dies at the sum of its own four losses, as it must; disturbances shared by two legs are missing. **Wrong at the first correction,** like Kaneda's theory and all pairs.
- **Energy:** one T for three legs; exact.
- **Possible averages:** shown at weak exchange (above); refuted in a sudden start (record); *in a settled state at strong exchange not shown:* step 4.

### 2.4 Is there a form without the gap?
Kraichnan's pair equations written for the flow *as seen from one marked particle* contain (a) exactly, need no number, don't notice a uniform ride at any order, and have a real system behind them, so averages stay possible without a cap. That is known work (Belinicher and L'vov 1987, from memory, not looked up). **Price:** averages then depend on the distance from the marked particle, although the fluid's don't; which distance to believe is a choice again; each average carries two waves in place of one. I don't propose it here; it isn't Kaneda's theory. I name it because (a) is exact there. *Judged not sound:* that every gap closes there; three memories multiplied stays. **Since then** (judged, `push/from-one-particle/page.md` on Ada's branch): in a small flat flow without a ride, pair equations seen from one particle leave the small swirls about 30% too little energy, because they count the particle's own speed as forgetting. So it isn't a cheap way out.


## 3. A settled state in shear, small net (R2; screen, one hand)
**Read first (17:20 UTC).** *The memory used here isn't the one the cut equations force (3c);* being repeated. *Judged limits:* only same-time averages of single waves are shown possible. My draws added each kick after the step, so their energy is 1.0% too high (2% in the weak cell): energy ratios rise to about .98, .97, 1.07. The weak control has no teeth, since no exchange at all passes it too. "Kaneda's own step being off" is not upheld. -.0019, -.0054 and -.0191 are over 2E, "-.0010" at shear 2 over E.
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

## 3c. Which memory belongs to the cut equations? (Ada's question; paper and exact check, one hand, not judged)
**Answer: neither of the two I ran. Two readings are exact at second order, A and B below; nothing shown forces either. Both are run.**
**Corrected at 17:26 UTC, before any deciding run.** I first wrote that my own reading, B, is forced. That was too strong. Ealhswith (version 3), an independent second hand, derived reading A (`push/v3-motion/second_hand_22.md` on `claude/v3-motion`). Points 1 to 4 and the first table are B, as first written; what is used now follows after them.

**Derivation.** On a net, waves k, q, m = k + q meet only while all three are in it:

    du_k/dt = L_k u_k - i P_k sum_(q, m in net) (k.u_q) u_m

1. *Reading.* The carrying part, K_km = -i k.u_(k-m) with all three waves in the net, is antihermitian (k.u_(k-m) = m.u_(k-m)). So d psi/dt = K psi only turns amplitudes into each other, and psi^-1 u is free of carrying **exactly, at every order**. This is what reading on paths does in a fluid. True particle paths don't do it here: for partners that lead out, the shift has no counterpart in the cut equations and stays as a false loss k.c.k.
2. *Second order.* K, pressure and the bending of partners all consist of the same trios, so the steps to (3) to (8) go through word for word with one change: **every coupling at time r counts only if k, q and m are all in the net at r.** A partner that leads out gives nothing: no scattered part *and no loss h*. The wave m it would bend doesn't exist, so nothing comes back.
3. *A wave that leaves* loses all it has at once. That is a linear loss of that wave alone, which is what B holds. So the answer of k jumps by -P_k S_q when the bent swirl leaves and by -P_k Z_q when the partner does. The partner's path keeps its shift after the bent swirl is gone.
4. *What is forced by what.* 2 and 3 by second order alone, given the reading. The reading by one demand: carrying drops out exactly (**not enough, see A or B**). Closeness to the draws played no part.

**Checked against the cut equations themselves** (`programs/cut.py`, `cut.log`: a nudge, one partner pair, second order; nothing shared with the closure program). Miss over the size of the second-order answer, finest step:
| | derived | loss kept for partners that lead out (sections 3, 3b) | such partners dropped |
|---|---|---|---|
| all in, no shear / shear | 4e-5 / 8e-5 | same | same |
| one bent wave out | 2e-5, 3e-5 | **.33, .13** | exact |
| partner leaves | 3e-4 | **.67** | **.28** |
| bent wave leaves | 8e-5 | **.51** | **.38** |
| bent wave comes in | 1e-4 | **.40** | **.40** |

The first column falls about fourfold with each halving of the step (but for one case that is at 3e-5 from the start); the others stay.

**A or B?**
| | A: true paths (Ealhswith) | B: the cut equations' own carrying (mine) |
|---|---|---|
| A partner whose product is dropped | the path still slides past the swirl: P_k [ - (k.c_q) - c_q q^T ] G_k, the full carrying loss, for h | nothing |
| Its part in Z | the shift -c_q(r,t) q^T stays, the j terms go | gone |
| Shift inside S and h | the partner's whole past | only while all three are in |
| One swirl's answer at second order | exact | exact |
| The trio's own memory, G x G x G, for a slow large partner | exact with losses on one side only; **too large otherwise**, and that is 37 to 89% of the couples on these nets (judge's count: exact 4.8 and 6.8, A 8.1 and 10.3 with stirred partners; 4.7 and 7.4 against 13.9 and 22.8 with all) | no loss at all |

*Last row* (`programs/cut_trio.py`, a count of the steps of the cut equations). With every product kept, carrying cancels among the three swirls, since k + p + q = 0. Drop one product and k.c.k is left over: the trio really forgets. The exchange is built on G x G x G, so there the reading isn't free. This is a reason for A in a limit the nets don't reach (their slowest partner has wave number 1), **not a proof** (judged). I had written that the trio picks A; that was too strong. For large swirls only, A is clearly closer to the exact count (.16 against .83); with all partners it is farther than B. *Gap that stays, and it isn't small:* swirls of a trio at opposite edges.
*New beside Ealhswith's page:* swirls that come in and leave. The jumps of point 3 hold for A too, with A's S and Z, whether or not the bent swirl was ever in. Checked against the cut equations read on true paths, same seven cases (`cut.log`): 1e-3 or less, falling fourfold a halving. The version of sections 3 and 3b misses there by .17 to .46, B's memory by .26 to .58.
*In the program:* `net = 3`. Very weak start, all partners at once: miss 2.7, 1.4, .7% at steps .1, .05, .025. So at step .05 the edge alone costs about 1.5%, first order in the step.

**What it means.** On a net, sections 3 and 3b tested a closure that is wrong at second order for the equations it was compared with. Their numbers stay as a record. **None of them says how far Kaneda's step is off,** and the streak's story (3b) may change. In a fluid nothing leaves, so (3) to (8) themselves are untouched.

**The program** has A as `net = 3` and B as `net = 2` in `settle.cpp`; the judge confirmed both against an own direct solve. B: Against `cut.py`'s kernel, very weak start, all partners at once: miss 3.1, 1.6, .8% at steps .1, .05, .025; the other two stay at 58 and 12%. First try had a slip: the partner's shift was forgotten once the bent swirl had left, which left a floor of 1.7%. Found by exciting one partner at a time.

## 3d. R2 repeated: how much the net's edge has to say (screen; the closure's two readings judged, these runs not)
Same cells as section 3, base numbers, t 9 to 15, corrected draws (their scatter .2 to .3% in energy, .6 to 1% in stress). Form / draws, net 10.5 (`programs/logs/r2b/`):
| Shear | | B, cut carrying | A, true paths | Spread, A over B |
|---|---|---|---|---|
| 1 | energy | 1.017 | 1.135 | 12% |
| 1 | stress | 1.025 | 1.167 | 14% |
| 1/3 | energy | .944 | 1.012 | 7% |
| 1/3 | stress | .875 | 1.007 | 15% |

- **The spread is 7 to 15%, the line was 2%. This net can't speak for a fluid,** and no half steps are spent on it. The misses of section 3 (6 to 16%) are no larger than this choice, which nothing forces.
- Which reading lies nearer the draws changes with the shear: B at 1, A at 1/3. Nothing is chosen from that.
- Same-time averages of single waves: none below zero over the whole run, both readings, both shears. The two-time bound is broken as the judge found, -.013 to -.014 of E at shear 1, -.001 at 1/3.
- Energy account: left over .002 to .01 of 19 (gain and stirring together) at shear 1.
**Larger net, 17.5:**
| Shear | | B | A | Spread |
|---|---|---|---|---|
| 1 | energy | 1.049 | 1.124 | 7% |
| 1 | stress | 1.089 | 1.172 | 8% |
| 1/3 | energy | .933 | .973 | 4% |
| 1/3 | stress | .856 | .913 | 7% |

The draws' scatter here: .4 to .7% in energy, 1.2 to 1.8% in stress. The spread shrinks with the net and is still over 2% everywhere. No wave below zero, in all eight runs. *What both readings share on this net:* stress too low at shear 1/3 (.86, .91), too high at shear 1 (1.09, 1.17), so the change of sign isn't the edge's alone. On net 10.5 that can't be said.

## 3e. A flow whose net is good enough? (R4; exact draws only; screen)
Demands in `lines.md`, R4. Tables: `programs/logs/r4/table.log`, `dropped.log`.

**The edge's share of the energy isn't a safe measure.** At shear 1/3 on net 10.5 it is 7%, and the readings differ by 7 to 15%. Better: x, the carrying by partners that lead out against the pressure loss (mean squares, from draws alone).
| Shear, net | x | Spread in energy, stress |
|---|---|---|
| 1, 10.5 | .36 | 12%, 14% |
| 1/3, 10.5 | .35 | 7%, 15% |
| 1, 17.5 | .19 | 7%, 8% |
| 1/3, 17.5 | .15 | 4%, 7% |

Spread is at most about .4 x in energy and .45 x in stress. Read off four cases, no blind check yet.

**Stirred, shear 1: found.** Viscosity .10, net 17.5. Edge 3.6%; shear gives 47% of the input; next larger net: energy +2.7%, stress +3.4% (within 3 errors + 2%); half step 1.5%, 3%; steady from t = 40 to 80. x = .043, so a spread of 1.7% in energy and 1.9% in stress is expected: **just** under 2%. On net 26.5 x is .012. Net 10.5 fails: at .10 stress moves by 10% on the next net, at .15 x is .06, at .20 the shear gives 32% of the input, under a third.

**On shear alone: exists, but not affordable.** Viscosity .03 and .035: energy keeps falling to t = 80, also on net 40, and two starts disagree: these flows die slowly. (Pilot of R3: .02 and .01 lived on small nets, with 44 and 66% over the edge.) Viscosity .02 on net 60: steady at 1.71 +- .06, edge 9.3%, x = .08, so a spread of 3 to 4% is expected. One start, 96 draws, no larger net.

**Cost of the form** (timed on its program, one core; larger nets scaled with waves times partners):
| Flow | One run, step .1 | step .05 | Full set |
|---|---|---|---|
| stirred, .10, net 17.5, to t = 20 | .09 h | .85 h | **3 h**, no symmetry needed |
| shear alone, .02, net 60, to t = 60 | about 12 h | about 100 h | **over 100 h**; mirror symmetry would halve it |


## 3f. R5: the form and the pair closure on a net good enough (net 17.5; plan gated, AUDITED: upheld with limits, `judge/push_kaneda_r5_flow_c_audit.md`)
Lines: `lines.md`, "R5 as it is run". Stirred, shear 1, viscosity .10. Draws, net 17.5: energy 2.411 +- .016, stress -.618 +- .007.

**First, as a description: the ordinary pair closure is nearer to the exact draws than Kaneda's theory with shear.** The word the lines give is "nothing earned over pairs".
| Net 17.5, step .05, settled | Energy | Stress | Waves off by (noise .017) | Longest streak u1², u2² |
|---|---|---|---|---|
| Form, A (t 20 to 30) | **1.145** | **1.249** | .35 | 1.38, 1.25 |
| Form, B (t 20 to 30) | **1.141** | **1.256** | .36 | 1.39, 1.26 |
| Pair closure (t 10 to 20) | **.944** | **.869** | .13 | .86, .89 |

- **Limits 4% and 5.5%: both miss, to opposite sides, the form by about twice as much.** Word by the lines: *nothing earned over pairs.* Next work: the endless box.
- **It isn't the edge.** A over B: .4% in energy, .6% in stress, so the net speaks. The guide x had foreseen 1.7 and 1.9%, off by more than a factor 2; it isn't used again as a number.
- **Where it sits:** the longest streak, as in 3b: too much motion across the shear, which lifts too much main flow.
- *No average below zero* (same-time, single waves) in any settled run. The two-time bound is broken by .03 of E, beside, without a line.
- *Settled:* halves differ by .03%. At t = 20 it was 2.0%, just over the line, so the form was run on to t = 30; the miss grew by 1.5% in energy and stress. Pairs: .1%.
- *Checks:* step .1 against .05: .2% or less for the form, .4 and .5% for pairs. Last age 1.5 times longer: nothing. Start .2 for .02: the same to .02%. Account: left over .13% of gain and stirring at step .05, .35% at .1.

**Net 26.5: no word.** Reading A ran off at t = 14 at step .1: its oldest answers grew about sixfold a unit of time. At step .0667 they stay flat to t = 16 (.054, against 2.1 at t = 12 before), so by the written criterion it was the step (one diagnosis run). The two numbers foreseen for the spread on this net can't be judged. *Beside, not a verdict* (B at step .1, with no finer step): B 1.14 and 1.27 of the draws, pairs .915 and .831. Same picture as on 17.5.

**Limits (audit):** the draws' step error, at most 1 to 2%, isn't in the 4 and 5.5%; pairs' miss in energy (5.6%) is near the line, in stress clear. The longest streak carries 65 to 69% of the form's excess energy and all its excess stress, and most of pairs' miss too (65, 81%).
**What may be said:** on one stirred flow at low speed, where stirring gives half of the input, this closure with its listed gaps misses by so much, and pairs by less. *Not:* which gap does it, that Kaneda's step itself is off, or anything on shear without stirring, walls, higher speed or strong carrying, where reading on paths is meant to pay.

## 3g. The longest streak's u2², in parts (description, no verdict; one hand, not judged)
Asked by Ada, after Ealhswith's page `push/v3-motion/streak_miss_22.md` (branch `claude/v3-motion`), which sorts the balance: 0 = f + gain - loss + return - 2 nu K² R22. *Loss:* what goes with the streak's own C22. *Return:* what goes with C21, the streak's motion along the flow bending smaller waves that feed u2 back. Exact sums of each closure's own exchange, settled state of R5 (net 17.5, step .1; mean over one shear period; the print-out changes no run beyond rounding). Logs: `programs/logs/bal/`.
| | R22 | Lean R12/R22 | Gain | Loss | **Return** | Exchange in all |
|---|---|---|---|---|---|---|
| Form, A | .138 | -2.04 | +.0166 | -.0529 | **+.0339** | -.0023 |
| Form, B | .139 | -2.05 | +.0164 | -.0533 | **+.0348** | -.0021 |
| Pair closure (step .05: the same to 2%) | .098 | -1.66 | +.0225 | -.0453 | **+.0124** | -.0104 |
| Exact draws | .110 +- .002 | -1.77 | can't be split | | | -.0079 |

As rates, over R22:
| | Loss | Return | Net drain |
|---|---|---|---|
| Form, A / B | .38 / .38 | **.25 / .25** | .14 / .13 |
| Pair closure | .46 | **.13** | .34 |

- **In the form the return takes back about two thirds of the loss, in pairs about a quarter.** Return over the whole bottom of Ealhswith's formula, (2 nu K² + loss - return): .73 and .75 in the form, .24 in pairs. The line on that page: above 1/4 means the return is large enough to matter, no more.
- The two closures differ in all three parts: in the form the gain is a quarter smaller, the loss rate a fifth weaker, the return rate twice as strong. *(Corrected: I had called all three what a longer memory would give. By Ealhswith's table the loss rises with memory, so the weaker loss doesn't fit that.)*
- *What it doesn't show:* which part is wrong. The draws give the total only, and that total follows from R22 (settled state), so it is no evidence of its own. Larger lean and larger return feed each other: this can't say which came first.

**The exact flow's own return: not in R5's records, a new run would be needed (asked by Ada; nothing run).** The draws stored R wave by wave, no trio and no memory. What would give it, with exact equations:
- Beside each draw, carry the ripples made by the streak's u1 as a field of their own, w1: the linearised equations about that draw, driven by u1 of (0,0,1) alone, switched on an age a before the reading. Another field, w2, for its u2. The return is then 2 K Im < u2(k)* [u3 w1_2 + w1_3 u2] > summed over partners, the loss the same with w2, the gain what is left of the known total.
- *Two choices that no equation makes:* the age a (the parts depend on it until the ripples have forgotten; it must be raised until they stop moving), and the linearised field grows without bound in a chaotic flow, so at large a the averages get noisy. If the parts haven't settled before that, "the exact return" has no sharp meaning, and that would be the answer.
- *The closures would have to be read the same way,* with the same age, or the comparison isn't fair.
- *Cost:* timed, 64 draws of the flow to t = 40 take 4.6 core seconds. Two more fields, each about twice the work of the flow: 5 times that. 2000 draws: about 12 core minutes; ten times as many, if the scatter asks for it, 2 core hours. Writing and checking the program is the larger part; a case with a known split (streak held fixed) comes first. A plan and a judge before any of it.

## 3h. The exact flow's own return of the streak (plan gated three times, `plan_return.md`; AUDITED: upheld with limits, `judge/push_kaneda_return_audit.md`)
**The word, by the rule fixed before the run: looking back 2 units, on the stirred flow at shear 1, net 17.5, viscosity .10, the form gives back more than the flow does; pairs aren't seen to be off.** Return over R22: flow .1385, e = .0126; form .2448, pairs .1326 (near means within e + .03 = .043). 16 000 draws at step .05, 2000 beside at .025 for the step error; none ran off; the parts add up to the known total. *The judge's own program, by another route (finite pushes on a copy), gives .152 +- .008 and the same word.*
Return over R22 with the memory cut at look-back age a. **Only a = 2 carries a word;** the other rows are numbers. Errors are one statistical error; the step's is not in them and isn't resolved from 3 on.
| a | Flow | Form | Pairs |
|---|---|---|---|
| .5 | .234 +- .001 | .210 | .163 |
| 1 | .240 +- .003 | .241 | .152 |
| 1.5 | .164 +- .003 | .250 | .136 |
| **2** | **.139 +- .004** | **.245** | **.133** |
| 2.5 | .090 +- .005 | - | - |
| 3 | .095 +- .006 | .245 | - |
| 3.5 | .066 +- .007 | - | - |
| 4 | .077 +- .008 | .245 | - |

(Whole memory: .245 and .127. At .5 and 1.5 the closures are read half a period later than at whole ages, as the flow is: the judge's rerun, as are the form's numbers at 3 and 4; not in a log of ours.)
- **Level or not?** From 2 to 3 the flow's number changes by -.044 +- .007 (statistical); by the rule, level or still moving can't be told. At 2 it is lower than at 1. So "pairs aren't seen to be off" belongs to age 2 alone.
- *Beside, without a word (loss and gain at age 2, over R22):* loss .595 in the flow, .381 in the form, .454 in pairs; gain .391, against .119 and .216. **A return near pairs' doesn't mean that pairs have the balance right.** Return over (- R12): flow .077, form .120, pairs .080.
- **For Ealhswith's candidate:** it fits the half about the form (too large a return); it does not show the half about pairs (too small a return). *Not shown:* that the return makes the form's miss; whether duration or lean makes the return too large (R12/R22 is -1.79 in the flow, -2.04 in the form, -1.66 in pairs, and more lean gives more return).
- **What it can't show:** the exact number keeps the tie, draw by draw, between the streak's past and the small waves' answer, a closure multiplies averages; the split is one definition (streak held, push raised). The step's effect on the state at a window's start is in no error. Other nets, shears, flows. Not converged in the sense of research rule 7; it enters no score.
Logs: `programs/logs/ret/result.log`, batches in `programs/logs/ret/run/`. *Corrected after the audit:* the closures' numbers at .5 and 1.5 were read half a period apart from the flow's (.204, .244), and I had given readings at other ages than 2 as if they were findings.

## 4. Lab book entry (for Ada to enter)
**Kaneda's theory with shear, first round (Ermengild, 29 December 2026).** *Label: paper by one hand; runs screen, one hand; not judged.*
- **Question.** Where does a uniform shear enter the memory of a trio when full answers are put in, and does the result keep possible averages in a settled state?
- **Reasoning.** Partners that forget at once close exactly at any strength and shear: dw_m/dt = L_m w_m + sum D b_q b_-q w, G = P_k sum_m w_m. Summed: d/dt sum w_m = sum (L_m - h_m - f_m) w_m. Each piece of a swirl is strained, turned, damped and forgotten at the wave where it is now.
- **Outcome.** (1) None of the ways on record of putting full answers in is exact there, so none is forced; "exact for fast partners" and "Kaneda's theory without shear" exclude each other. (2) Settled in shear 1/3 and 1 on small stirred nets: no average below zero, at half the step, longer memory and a larger net. (3) Stress against exact draws: 6 to 10% low at shear 1/3, 11 to 16% high at shear 1, not shrinking on the larger net; at shear 1 the longest streak carries it.
- **What broke.** The hope that an exact case picks the form. Not broken: possible averages, once settled; below zero only on the way there (shear 2).
- **What it taught.** At shear 1 the open choice in the shear's place moves the energy by .3%, the total miss is 7 to 9%. So the next gain is probably not in that choice. On a net, waves that leave carry energy out; without stirring that is 44 to 66% of what the shear gives, so gain = viscous loss is the wrong check.
- **Open.** A second hand; a flow that lives on shear alone; where the miss of Kaneda's own step comes from.

**Second entry (29 December, evening). Which memory belongs to a cut net?** *Label: paper and exact check, one hand, not judged.*
- **Question.** On a net, does the loss by partners that lead out belong in the memory or not?
- **Reasoning and outcome.** Two readings are exact at second order for one swirl: the cut equations' own carrying (mine) and true paths (Ealhswith, second hand), where a dropped partner costs the full carrying loss. A wave that leaves is a loss at once in both. For the trio's memory true paths are right in the limit of a slow large partner with losses on one side, and forget too fast otherwise. Judged: neither is forced. Miss 1e-3 or less; both versions run before miss by up to .67 and .40.
- **What broke.** My comparison of closure and draws: they weren't the same system at second order. And my word "forced" for my own reading: exact for one swirl isn't exact for the trio.
- **What it taught.** Before a closure is compared with draws on a net, check that it is exact at second order *for the cut equations*, waves coming in and leaving included. The difference is as large as the miss one wants to explain.

**Third entry (29 December, night). Two flows on which edge or reading no longer decide.** *Label: plans gated, results audited, upheld with limits (Adelgund).*
- **Question.** Does Kaneda's theory with shear come nearer to exact draws than the ordinary pair closure?
- **Outcome.** Stirred flow at shear 1, net 17.5: no. Form +14% in energy, +25% in stress; pairs -6% and -13%. Decaying flow in weak shear, endless box: both inside the limits of about 8%, can't be told apart. Without shear the form's energy *left* is up to 11% too low there, pairs within .6%.
- **What broke.** Not a claim about reading on paths: these runs can't say which part of the form is to blame, and only one of the two flows showed a cost at all. (*Corrected after the audit:* I had written that reading on paths costs wherever little is carried far. One stirred flow doesn't show that.) What did break: my expectation that this form would come nearer than pairs on a stirred flow at shear 1.
- **What it taught.** The form's faults are not all the shear's: one is there in round decay. A closure's round energy belongs among the first checks. And a net must be tested first: on the older nets the edge had as much to say as the miss.
- **Open.** Strong carrying, the one place where paths should pay. Which term makes the round energy fall too fast. The longest streak.

**Fourth entry (30 December, night). What the longest streak gets back in the exact flow.** *Label: plan gated, result audited, upheld with limits (Leofric), number reproduced by a second program.*
- **Question.** The form keeps too much u2 in the longest streak, and its return (the streak's u1 bends smaller waves, they feed u2) is twice the pair closure's. Which is nearer to the exact flow?
- **Reasoning.** Beside each exact draw follow the change w_j of the smaller waves if the push from the streak's u_j is raised a little, on all waves but the streak: dw_j/dt = L w_j + N(u,w_j + s_j e_j) + N(w_j + s_j e_j,u), w_j = 0 at the window's start. Contracted with the streak this gives return and loss for a chosen look-back age; the closures are cut at the same age.
- **Outcome.** Looking back 2 units, on the stirred flow at shear 1, net 17.5: flow .139 (e = .013), form .245, pairs .133. The form gives back too much; pairs aren't seen to be off.
- **What broke.** My first plan (a rule for "settled" that noise would have decided), and my hope for one sharp number: it depends on the age.
- **What it taught.** At age 1 form and flow give nearly the same number, at .5 the form is lower, at 2 higher; only age 2 carries a word. At age 2, in this split, loss and gain differ more between flow and closures than the return does; which part makes the miss isn't shown.
- **Open.** What the flow does between ages 1 and 2 that the form leaves out; one guess, untested: the tie between streak and small waves, which no closure of this kind has.
