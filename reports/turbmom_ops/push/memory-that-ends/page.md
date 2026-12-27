# A memory that ends: which part of the demand is the fluid's, and three ways on (Irmela, 27 December 2026)
**JUDGED (Rosvita, `judge/push_memory_that_ends_derivation.md`, 27 December 2026): UNSOUND as worded in three conclusions; the core survives.** 1 SOUND WITH LIMITS, 2a SOUND WITH LIMITS, 2b UNSOUND as printed, 3 SOUND WITH LIMITS. These words replace the text below, which stays as written:
- Line 1: "At fixed places the exact answer to given lasting partners can grow, and for long waves the second-order rate follows it. So an end for any given partners is no fact of the fluid. Exactness at second order at each fixed age doesn't exclude an end; on paths the second-order rate ends in this example."
- Line 2: "In a given steady state with one rate for all ages, the same in energy and memory, and births in all directions, memory ends whatever the sign of the loss. Our forms aren't of this kind."
- 3.1: "The total velocity, or a vector only carried, keeps its size; the nudged answer doesn't." "Misses 5 to 23% for round partners, 7 to 26% for the lopsided set tried."
- 2b: "Exact at fixed places if B is what the past doesn't explain; with counted births an assumption."
- 3.3: "Bounded by the crowd's total energy, so weakly for weak swirls. A swirl with energy of its own makes partners pay; a nudge doesn't."

**HINT: one hand, unjudged. Candidates, no evidence. Made-up partners, no flow solved, no line fixed beforehand.** Read at 584f9a4d.

**In five lines**
1. **The demand can't be met as put.** For *given* partners the exact average answer itself can grow, without main flow, and there the second-order rate is exact. So "ends for any partners" and "exact at second order at all ages" exclude each other (section 1).
2. **What is lost is the bill, not the sign.** In a steady state a one-sided push ends by itself, whatever its sign and the main flow, *if memory loses what the energy loses and strangers bring a square* (section 2). Our memory, read on paths, pays only part of that bill.
3. **Not expanding at all: rejected as put.** A nudge in given partners isn't bounded: it can live on them. But half of the exact loss on paths *is* a motion that keeps energy in every draw.
4. Three candidates: **rides** (pressure only turns marked fluid), **one bill** (what is replaced can't be remembered), **a fresh crowd for each birth**. None meets all five; the table says where.
5. *Weakest points:* rides miss 5 to 23% of the S t³ term in shear and strain and have no proof of an end in shear; one bill has an open choice of turning, no exact start, and lets viscosity act only through the births; the fresh crowd is bounded, not ended, and dear.

## 1. Why (1) and (2) clash
**A. A real flow, no main flow.** One lasting partner, the shear wave U sin(qy); nudge along y, wave along x, k << q. Textbook (Meshalkin & Sinai 1961, [cited here](https://arxiv.org/pdf/2303.05212)); in our words

    growth = -nu k² (1 - Re²/2),   Re = U/(nu q);     the partner enters as U², so second order is exact as k -> 0

| Re | 1.0 | 1.3 | 1.5 | 2 | 3 | (`nogo.log`, k/q = .05) |
|---|---|---|---|---|---|---|
| exact growth / nu k² | -.503 | -.161 | **+.116** | +.98 | +3.43 | |
| second order, late age | -.502 | -.159 | +.119 | +.99 | +3.48 | |

Every closure right at second order for given lasting partners grows here. A square damps, so it is wrong. In the fluid the partner *pays* and dies. **So the bound isn't a property of G for given partners; it belongs to swirl and partners together.** Read at fixed places; on paths I haven't followed it to late age. Round partners don't do this (published, same sources).
**B. With shear, energy-keeping partners aren't enough.** Toy: L = [[-.05, 1], [0, -1]], partners that only turn the state (energy kept in every draw), fading in T = 5. The *average* answer decays at strength .1 (-.022), **grows at .2 and .4 (+.015, +.030)**, decays again at .8. Turning keeps bringing the swirl back to where shear feeds it. So no bound on the partners' part alone proves an end in shear.
**What stays askable:** (1') bounded by the energy actually held, for any partners; (1'') ends in a steady state; (2') exact through S t³, and through second order at each *fixed* age. *I found no proof that (1'), (2') and (3) clash, and no form that has all three with shear.*

**C. Where the sign went.** With round lasting partners in simple shear (30 cases, five waves, partner size .5, 1, 3, nu 0 and .05; `strong_96.log`; half step within .06): the *accumulated* exact second-order loss, weighed by energy, takes in all 30 cases at S t = 1 and 2, feeds in 2 at S t = 4. The rate has no sign; what it has gathered nearly always does. On paths without main flow this is exact: the gathered loss is half the variance of a path shift, a square. "Rate" was the step that lost it.

## 2. The wording "one-sided or a square" (also the prior-art reader's point 2)
**Too crude; I agree, with one change.** Take any steady state R > 0 with births F > 0, and one-sided loss K without any sign:

    (L - K) R + R (L - K)^H + F = 0,   G = exp((L-K) a)    =>    G R G^H = R - int_0^a G F G^H  <=  R,   and G -> 0

Textbook (Lyapunov). If F >= 2 lam R, then the R-size of G is at most exp(-lam a). Check: 2000 random cases, K feeding some direction in every one, all fade (`nogo.log`). L may be as non-normal as it likes, **even unstable alone**. So a mean flow that feeds swirls isn't a second culprit in a steady state. Better wording:
> "The trouble is **two bills**: energy loses by the whole exchange, memory only by what is read on paths. With one bill and square births a one-sided push ends; at fixed places that one bill counts carrying."

*Limits:* one rate for all ages; R must exist; F > 0 (or: no direction that no stranger ever reaches). It proves an end, not a state. It covers DIA only in spirit; there the bound comes from its model system.

## 3. Candidates
### 1. Rides: pressure only turns marked fluid
**Core.** Marked fluid carries velocity W; pressure keeps it on the fields that are free of divergence *at the moved places*. It can turn W, never add to it. Exact without viscosity (by hand; Pi the projector at moved places, main flow counted in the total velocity):

    dW/dt = [dPi/dt, Pi] W       skew, so |W| is constant in every draw, for any partners; zero for a uniform speed

**Second order, new and exact here:** answer = *the swirl rides on its partners* + *partners ride on the swirl*. Against the judged S t³ numbers (`rides.log`: my exact kernel gives (.418, 2.833, 1), (2, 2.2, 1), (3.088, 1.765, 1)):
- without main flow each half is h/2, any partners (to 1e-15);
- **the whole turning part comes from the first half** (C = 1 at all sizes), nothing from the second;
- first half + h/2: exact in turning flow, misses 5 to 23% in shear and strain. `rest.log`, gradients drawn once.

**Forms.** Omega[u] = pressure link between partner u and swirl, skew, linear in u; u^1, u^2 two independent crowds with the averages C.
- *1a, draws:* dw/dt = (L + Omega[u^1] + Omega[u^2]) w, G = P<w>. Two like rides alone give C = 2: **wrong**. So crowd 1 must ride with the main flow acting where the swirl was carried to, crowd 2 without; that is the "first half + h/2" above.
- *1b, one equation:* dG/dt = L G - int dr <Omega(t)^H G~(t,r) Omega(r)> G(r,s), G~ the like answer of the pressure part. Many copies with random couplings obey it exactly, hence |G| <= 1 without main flow. **Mixed copies are allowed here because Omega vanishes for any uniform speed;** the judged clash (mixing against carrying) needs couplings that carry.
- *1c, cheap:* partners as two-valued signals (Bourret): G~ becomes linear motion; exact and bounded for one such partner only.

*Mechanism.* Partners move marked fluid; divergence appears; pressure removes it by turning the velocity; averaged over partners the turned pieces cancel: that is forgetting.
*Wall:* Pi with no flow through the wall is still a projector, so the step holds; viscosity and no slip stand in L. Streaks with streak partners: pressure has no grip, only viscosity ends them. *Strong shear:* partners never feed by themselves; the main flow may (section 1 B; first half feeds in 4 of 30 at S t = 4). *High speed:* nothing small; box constant unknown (G~ differs from Kaneda from fourth order on). *Cost:* 1b pairs of ages, as the working candidate: about 3 to 5 core hours a round; 1c about 1c's.
*Surprise:* drop (g.grad)u and the nudge's own path shift from the exact equation, and for round partners the turning reading on paths doesn't change at S t³, while the unsheared loss halves.
*Kills form:* no skew coupling gives the missing strain part (one try, a stretching of the gathered part, failed: `crowd2.log`). *Kills core:* only a fault in the identity; what can die is "partners are strangers to the riding swirl". *Cheapest test:* one wave, three given partners, real Navier-Stokes couplings, exact draws on paths against 1a at strengths .5 to 2, no shear, then S t to 2; minutes.

### 2. One bill: what is replaced can't be remembered
**Core.** Energy held now that strangers brought since s can't be memory of s. Exact at fixed places: R(t) - C R(s)^-1 C^H is the part of the swirl that its own past doesn't explain, a square.

    2a  steady:   K R + R K^H = F' - (Y + Y^H),  F' >= 0 net births;   dG/da = (L - K) G          (section 2 applies, any F' > 0)
    2b  ceiling:  working memory as now, but  G R(s) G^H <= R(t) - B(t,s)  in place of  <= R(t);   B = births since s that are still there

**Carrying.** A slow partner takes from wave k and gives as much back from k ± q: births that aren't new. Count only the net: for each partner, F' = the positive part of (what the neighbour sends - what it gets), a positive part of a Hermitian difference, no number. It fades with size, but by hand only as q/k at fixed k²V², not (q/k)².
*Mechanism.* In a steady state all energy has an age. Ages run out since strangers keep coming; no swirl remembers longer than its oldest energy. **1c's cap forgets this:** it lets a swirl fill all of R(t) with old memory for ever, which is what the late restarts in `push/memory-end` show.
*Meets:* 2a ends by proof in any steady state with F' > 0, in shear, at walls, any viscosity. *Not:* S t³ (2a has a rate at age zero; 2b keeps it only while idle: hoped). **Weakest points of 2a:** (i) in a steady state (L - K) R has only -F'/2 and a turning part, so viscosity and stretching cancel out of the memory; a judge held just that against form A (`judge/push_paths_to_places_derivation.md`, ruling 3), and it holds here too. (ii) The turning part (K + skew x R^-1) is an open choice; I have no physics for it. 2b has neither fault. Out of steady state no bound by itself.
*No shear:* 2b idle if net births stay below the pressure loss (unknown; if not, it moves Kaneda's constant). *High speed:* pure ratios of energies, no drift seen by hand. *Cost:* 2a one small matrix equation per wave; 2b one more sum per age, like h.
*Surprise:* memory's end is set by R over F', so lasting streaks (much energy, few strangers) remember longest and the answer doesn't depend on viscosity unless F' does.
*Kills 2b:* it bites before S t³ in a round start. *Kills 2a:* F' = 0 in a direction a solved state fills. *Kills core:* nothing at places; on paths, a true flow that remembers more than the ceiling. *Cheapest test:* the made-up state II of `push/memory-end` at viscosity 1, 1/10, 1/100, ceiling in place of cap, last age 24, 48, 96; then a round start for S t³. Minutes.

### 3. A fresh crowd for each birth
**Core.** What a swirl did before s is known to it only through averages: at each birth its partners are strangers with today's averages, and from then on they and the swirl live, pay and fade *together*.
**Forms.** *3a:* for each s, run the judged path system (`push/system-behind`: many copies, volume keeping randomised, paths labelled once, **at s**) from a Gaussian start R(s); G(t,s) is its answer, the exchange uses these G. In a steady state one run serves all births. *3b:* the same run on the exact equations cut to few waves, by draws: a yardstick, not an equation.
*Mechanism.* Section 1 A: a swirl that feeds on partners stops because they pay. Given partners can't show this; a crowd that keeps its own energy does. The known flaw, that mixed copies can't be labelled anew, isn't met: nothing is relabelled inside a run, only pair averages pass on.
*Meets (by the judged algebra):* second order at every age, any gradient, S t³ and turning included; carrying harmless for any speed of any copy; no number; G R(s) G^H <= the crowd's own energy, at most e^(S t) in simple shear. *Not:* an end by construction. A crowd left alone fades, but shear may feed it; and the bound is the crowd's energy, not R(t), so averages in the exchange still need a cap. *No shear:* partners aren't renewed, so memory should run longer than Kaneda's: the constant moves, direction by hand lower. *Wall:* not written (volume keeping among copies with no slip). *Strong shear:* bounded at each age. *Cost:* two-time equations with products of path shifts, my guess ten or more core hours a round.
*Surprise:* restart a steady flow as strangers and the same swirls remember *longer* than in the flow that runs on.
*Kills form:* its answer from a Gaussian start misses exact draws on the same few waves more than h alone does, at one lifetime. *Kills core:* the restarted exact flow (3b) has another exchange than the flow running on, beyond the closure's error. *Cheapest test:* section 1 A with a partner that pays, 3 waves in two dimensions: exact draws against 3a.

## 4. The five demands
| | ends or bounded | S t³, turning | slow carrying | energy | no number |
|---|---|---|---|---|---|
| Exact linear answer over drawn partners | **no**: section 1 A | exact | harmless on paths | partners don't pay; T can still serve three legs | yes |
| 1 rides | bounded without main flow: *shown*; in shear: only by what the main flow feeds, *hoped* | turning *shown*, strain part missing | *shown*, all orders | any G; cap stays for averages | yes |
| 2a / 2b | ends if steady: *shown* / *hoped* | no / while idle | q/k, by hand | yes; 2b replaces the cap | yes; one open choice |
| 3 | bounded at each age (judged algebra) | exact (judged algebra) | *shown* there | any G; cap stays | yes |

**The exact linear answer, in full.** Kept: second order, carrying on paths, main flow. Lost: the partners' answer to the swirl, hence the bound: in one three-swirl system <cosh(t u sqrt(A_k A_q))> = exp(+A_k A_q R t²/2) when A_k A_q > 0. A wall solve needs hundreds of draws of a 3-D linear problem a round, for each nudge: over the line by my guess. A closed equation exists only for special partners (two-valued, or random couplings). Given partners also need more than pair averages (Brissaud & Frisch, by the reader's report). Rides are what can be saved from it.

**Together:** 1 gives the start and a bound, 2b the end. That sum isn't written or tested, and may bite in the wrong place.

## 5. Archive, sources, not checked
**Ours.** Searched book, ideas, push, judge, ledger, derivations, results: Kolmogorov flow, Meshalkin, Lyapunov, Bourret, telegraph, geodesic, parallel transport, skew, fresh crowd, accumulated, negative viscosity. *Already there:* R as limit of memory (the cap); C = R + exchange - what strangers brought (`paths-to-places`; its forms A, B died: gain no square, viscosity cancelled; 2a mends the first only); half of d/dt of the path-shift variance as h (`shear-exact`, 1b); the path system; "memory lasts as long as its energy" (`ideas/v2_memory_across_flows.md`); instability of a lasting wave under its own force (`judge/lopsided_memory_derivation.md`). *No hit:* pressure as a turning on paths, the two halves, the "two bills".
**Sources.** Meshalkin & Sinai through the page linked; Brissaud & Frisch 1974, [doi](https://doi.org/10.1063/1.1666678), abstract only; Kraichnan 1961, Bourret, Arnold 1966, Lyapunov from memory. Nothing is called new in print.
**Not checked.** A second hand on anything; lopsided partners at late age; fading partners in 1 C; walls (all by hand); 1b, 2 and 3 were never run; every cost. Programs: `rides.py`, `rest.py`, `crowd2.py`, `strong.py`, `nogo.py`, logs beside them. Nothing refused, no closed file opened, repository untouched.
