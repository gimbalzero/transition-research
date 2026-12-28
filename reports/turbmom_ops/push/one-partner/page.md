# One partner met any number of times (Isburga, rival 5, 28 December 2026)
**JUDGED (Wendelgard, [report](../../judge/push_one_partner_derivation.md), whose wordings bind): the form fails its own line; size 4 is untested.**
**HINT: one hand, screen-grade, made-up nets, unjudged.** Nothing fitted or measured. Read at e1f691a8. The line was written before any run (`line_before_run.md`).

## In six lines
1. The two-body part can be solved whole and is right: with **one** partner wave the form equals the exact exchange of a weakly exchanging trio, ride and strain, at both strengths tried (partner given, frozen).
2. **But "one partner" is a matter of the net.** The same flow in a finer net has more, weaker waves. Meetings with one wave beyond the second then fade as 1/(number of waves).
3. What stays in a large box is **pairs plus the first dropped term** (Herrad's four-corner graph), each graph once. In my reading this form ends there; a judge decides.
4. One uniform ride: share 1 of the exact exchange if one wave carries it, .934 if 16 do, .931 in the limit; exact always 1. My line fails it. **So size 4 was not run.**
5. The subtraction is forced: simply adding the turns gives exchange between equal energies.
6. What does ride rightly is the **trio kept whole while all partners act** (.984 against exact .985). A relative of Walrada's W: dear, with known gaps.

## 1. Equations
Pairs: G, C, loss Sig, push D. Trio x = (k,p,q); partner d with its -d, a Gaussian v with C_d. Sig^d, D^d: the parts of Sig, D holding a line ±d.

**(a) The turn of d.** Legs j = k + n d, p + n d, q + n d, all n in the net:

    dg_jj'/dt = L_j g_jj' + 2 sum_± A_j[v_±d, g_(j∓d)j'] + int (Sig_j - Sig_j^d) g_jj' ds                  (1)
    c_jj'     = sum_i int int g_ji [stirring + D_i - D_i^d] g_j'i^H                                          (2)
    T_x^d     = < 2 sum_y int ds [ g A_y c c + two cyclic ] >_v ,   y = every trio the three legs reach      (3)
    T_x       = T_x(pairs) + sum_d [ T_x^d - T_x(pairs) ] - (counted more than once)                         (4)

Pairs are exactly (3) with v met twice by the same leg, never by two legs.

**What is counted more than once** (by hand; `net3`). Joined to x, the four-corner graph has three other lines a, b, c. Each unanswered one takes a turn as "the partner". Its 16 placings are therefore counted 3 (1 placing), 2 (6), 1 (3) and 1 (6) times. None has 0. So *at this order the partner's own payment is already there, as somebody else's turn;* only the weights are wrong.

**(b) Closed form.** Take each graph once:

    Phi = Phi(pairs) + Phi(four corners) + sum_d Phi_d                                                      (5)
    Sig, D = derivatives of Phi by the lines;    T_x = its derivative by the coupling of x

Phi_d: all graphs without a cut of one or two lines, with six or more corners, of which all but at most two touch a line ±d; every corner bare, every placing of answers, each assignment of waves once. One functional, but **I know no real process behind it:** given v, passengers aren't lossless, since A_p + A_(p-d) = -A_d. A strong frozen v can make them grow (by hand, not run).

## 2. Why it depends on the net
Let N waves share a given energy. A graph with m lines of the *same* wave weighs (1/N)^m, and N waves take turns: N^(1-m). Only m = 1 survives, and m = 1 is Phi(pairs) + Phi(four corners). This holds graph by graph, if the averages are smooth in the wave; along walls likewise, a partner being then (k_x, k_z) with all its heights.

*Drop the name?* "Three legs, met in any order by any partners" doesn't depend on the net. But every kind of graph found up to twelve corners has this shape (1, 2, 4, 14, 55 kinds; `hull.py`, random search): with all placings it is the whole series again, no closure.

**So the assumption that broke is "a wave is one stranger".** A swirl that can be met again is a packet of waves, and pairs don't hold its phases or its size.

## 3. Demands
P proof, O at an order, F fails, N not shown. (a) = turns added, (b) = (5).

| Demand | (a) | (b) |
|---|---|---|
| Energy, trio by trio | P: one number T_x per trio (at one time) | P: Herrad's argument, any set closed under placings |
| Possible averages | N | N: push not a square |
| Uniform ride, answers | O (one wave: P) | same |
| Uniform ride, exchange | one wave P; **many: only V²** | same |
| Slow ride with strain (partner given, lowest order in the trio's own coupling) | one wave P; many: O | same |
| First slope | P | P: new graphs start later |
| Weak exchange, own losses | **F** (weights 3, 2, 1, 1) | P through fourth order |
| Slaved, unstirred swirls | N | right through fourth order; beyond N |
| Equal energies | **F** | P (time reversal, all placings kept) |
| Covariance: turns, shifts | P | P |
| **Same flow, finer net** | **F** | **F** but for its limit |
| Linear motion, no slip | P, in L | same |

## 4. Free choices
| Choice | Forced by |
|---|---|
| Each graph once | equal energies; weak exchange |
| All placings | energy, equal energies |
| **"Partner" = one wave** | **nothing. Gap, and it moves the answer** |
| At most two corners without d | nothing: the wording of the claim. Gap |
| Bare corners; Gaussian v, stirring; which solution | nothing. Gaps |
| Turns added, not multiplied or put in the medium | nothing. All reported, none chosen |

## 5. Ring signs
**Yes.** It holds every ring of four trios once, as rival 2 does. From one partner met more often it adds rings of trios that are neighbours by n d; these fade as 1/N. One leg crossing d with itself holds each trio twice: blind to signs. Missing: longer rings that need two *different* partners.

At size 4 the limit of (a), on the pairs' lines, is Herrad's committed first correction: S -.888 against exact -.810 and pairs -.877 (wrong way), twin 1 -.862. I knew these numbers. Partners that count: about 6 there, 49 at 192 waves, so a size 4 number would hold much of the net. **I give none of my own.**

## 6. Cost at Re_tau 180, 1e9 operations a second
| | core hours |
|---|---|
| Limit form = rival 2's graph, full sum (judged page) | 6e7 to 4e9 |
| Same, products first, each partner as 10 height shapes (`count.py`, my estimate) | about 1e6 a round |
| Same, sampled (judged page) | 40 to 159 in all, scatter from size 4, no heights |

All are estimates for one way of summing; **none is a floor, and I have none worth quoting.** Aldith's 7000 samples of one partner whole (20 hours) buy only what fades in a wide box.

## 7. Checks
**Net 1:** one trio (waves 1, .6, -1.6, losses 1), one frozen uniform ride, equal shares. Exact 1. Half step moves nothing by more than .0003.

| rms V | pairs | N = 1 | 2 | 4 | 16 | 64 | limit | limit, turns multiplied |
|---|---|---|---|---|---|---|---|---|
| .5 | .913 | 1.000 | .994 | .992 | .990 | .990 | .990 | .993 |
| 1 | .767 | 1.000 | .958 | .944 | **.934** | .932 | .931 | .950 |
| 2 | .550 | 1.000 | .837 | .796 | .773 | .768 | .766 | .814 |

**Net 2:** real waves in 1-D, partners of wave 1/4 to 1/2, strain included, exact by draws (error .0005 or less).

| V | partners | exact | pairs | form | limit form | form - limit, times N |
|---|---|---|---|---|---|---|
| 1 | 1 | .9764 | .7787 | **.9763** | | |
| 1 | 2 / 3 / 5 / 9 | .985 / 1.001 / 1.001 / .997 | .780 / .761 / .761 / .766 | .961 / .960 / .954 / .950 | .944 / .946 / .946 / .946 | .034 / .042 / .041 / .037 |
| 2 | 1 | .9303 | .5659 | **.9300** | | |
| 2 | 2 / 3 / 5 / 9 | .954 / .992 / .993 / .983 | .567 / .544 / .544 / .550 | .859 / .839 / .822 / .812 | .807 / .799 / .799 / .801 | .104 / .121 / .115 / .104 |

**Trio whole in the medium,** partners frozen (`net2c.py`): P_x = [3nu + sum_d E_d La_d P La_d^H]^-1, La_d letting any leg hop, P for trio plus partner solved too. Two partners: V = 1 **.984**, V = 2 **.952** (exact .985, .954). Three (foursomes cut at one hop): 1.002, .994 (exact 1.001, .992).

**Net 3** (Herrad's four swirls and `ex.py`): each graph once .017625, -.014289, .001149, -.004485, equal to all contractions. Turns added: 2.26 to 2.52 times too much. At equal energies: 4e-17 against up to .016. Energy adds to zero either way.

## 8. What would kill it, what is parked
- *Form:* already fails its line. *Limit form:* as rival 2.
- *Core* ("a trio meets few strangers often"): exact draws in which taking away repeated meetings with the same **packet** changes nothing.
- **PARKED, packets:** partners as compact swirls. Missing: shape and number per volume from the equations; two-time pair averages don't give them.
- **PARKED, trio whole in the medium:** Walrada's W with the foursome's memory solved. Net 2 tests passive carrying only, one kind of trio, frozen partners. Missing: the partners' payment (left out there too), possible averages, cost (it stores trios). Drawing the sea instead of storing trios is Aldith's D.

**Ours, searched:** same partner, one partner, T-matrix, coherent potential, cluster, Faddeev, Bethe-Salpeter. Hits: page 4's C; `between-nets/prior_art.md` (names the analogues, search thin). *From memory, unchecked:* single-site alloy theory and Faddeev's equations have this shape; there a scatterer is a compact thing. No web search, no novelty claimed.

**Not checked:** a second hand; remembering partners; walls; (5) solved; size 4 by design. The 1/N argument is graph by graph, not for the sum.
**Slips:** the tool stored long printouts outside my folder; I didn't open them. A leftover function was cut from `net2c.py` after its first run; reruns agree. Nets 2 (trio whole), `net3b`, `hull` came after seeing net 1. Nothing refused, repository untouched.
**Files:** `net1.py`, `net2.py`, `net2b.py`, `net2c.py`, `net3.py`, `net3b.py`, `hull.py`, `count.py`, logs; `ex.py`, `diag.py` are Herrad's, unchanged.

---
## Lab book entry
### One partner met any number of times (Isburga, 28 December 2026)
**Question.** If each disturber is a stranger to the others but may be met again and again, does solving the trio whole in one partner's field, each in turn, mend pairs?
**Reasoning.** T = T(pairs) + sum_d [T^d - T(pairs)], each graph once. With N waves sharing the energy, m lines of one wave, summed over waves, weigh N^(1-m).
**Outcome.** Exact for one partner. For many it turns into pairs plus the first dropped term; repeated meetings fade as 1/N on two net families. A uniform ride at V = 1 keeps 1 or .93 of the exchange depending on how many waves share it. Flows not run, by the line.
**Label.** HINT, one hand, unjudged.
**What broke.** "A wave is one stranger." Also "the partner's payment is missing": at fourth order it is there as another partner's turn, wrongly weighted.
**What it taught.** (1) Ask of every form: same flow, finer net, same answer? (2) Few-body thinking needs bodies; waves aren't. (3) Harm to a ride is cured by keeping the trio whole while *all* partners act, not one after another. (4) Adding turns breaks equal energies; that test finds double counting.
