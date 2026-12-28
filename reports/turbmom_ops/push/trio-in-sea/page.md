# One trio whole, in a passive sea (Swintha, 28 December 2026)
**JUDGED (Rikarda, [report](../../judge/push_trio_in_sea_derivation.md), whose wordings bind): (1) to (5) are sound with limits, checked without draws up to c = 1. N, T and K are hints, not ready to freeze. Unsound as worded: "the answer needs no new choice" (the Gaussian start is one, and N adds three), the reason given for N's runaway, "energy kept in every copy" (it is kept in each tied trio and in the sum over copies). T is no better than form B on the made-up nets and no better than pairs on the sets with six wave trios.**
Read at 83e8e8a5. **HINT: one hand, screen-grade, small nets, unjudged.** Nothing measured or fitted; every form tried is here.

## In six lines
1. The statement splits. *Passive and shared* gives form N; *a stranger that answers* gives form T. I found no form that is both.
2. **N:** nudge a trio in a random sea and add what the nudges do to each other. That is the sea's answer; it follows from an exact formula, without a new choice, and is as large as the push.
3. At given energies N's T is off by 0 to .6% at exchange c = .25 and 1.5 to 4% at c = 1 (four of five nets). **At c = 3 it has no answer:** in a sea that never tires, nudges grow without end. A cut in age would hide this; I use none.
4. **T** is a real process: energy kept, averages possible, no growth. On real waves with a gradient its stress is within about 3% on two nets with six wave trios, 35 to 37% too high on one with two.
5. T loses the slow ride, and with many weak trios it should become the known pair closure.
6. Neither is an equation for a channel.

## 1. Exact
du/dt = L u + A(u,u) + f, f white of strength Q, A symmetric, R the settled pair average. Take strangers (Gaussian with R). In a first instant the equations push them by S on trios and D on pairs. All later effects of that push, added up, give the settled flow, if the start is forgotten:

    T = int_0^inf da [ (1/6) S_ijk < X_ijk(a) > + (1/2) D_ij < X_ij(a) > ]                  (1)
    S = 2 A(R,R) on each of three legs,    D = L R + R L^H + Q = -(W + W^H)

X_ijk: change of X = u u u at age a by small nudges at age 0 on swirls i, j, k; X_ij likewise.

    dv_i/da   = L v_i + 2 A(u,v_i)                                                           (2)
    dv_ij/da  = L v_ij + 2 A(u,v_ij) + 2 A(v_i,v_j)                                          (3)
    dv_ijk/da = L v_ijk + 2 A(u,v_ijk) + 2 A(v_ij,v_k) + 2 A(v_ik,v_j) + 2 A(v_jk,v_i)       (4)
    X_ijk = v_i v_j v_k  +  [ u v_ij v_k + ... ]  +  [ u u v_ijk + ... ]                     (5)

First group: three threads carried by one sea. **The other two are the sea's answer.**
*Check* (`t_check`, no stirring, 200,000 draws, exact u): memory from (2) to (5) equals the memory of X. Largest entry at age 1: .115 both ways; threads alone -.03.

## 2. Forms
**N, passive shared sea.** *Assumed:* u in (2) to (5) is a Gaussian random motion, whatever the nudges do, with

    < u(a) u^H(0) > = G(a) R,     G = the mean answer < v_i >                                (6)

(6) is exact for a start as strangers, not in developed flow (judged for our box). Couplings and R force the sea's correlations between legs, 4 A A <u u>. Nothing is counted twice: (1) is one formula for the whole flow, the trio's own exchange included. *N0* is N with threads only, the bare statement.

**T, strangers that answer (cavity).** *Assumed:* what reaches a trio through one swirl knows nothing of what reaches it through another. n copies of all swirls; every trio t ties them by its own random matching P_t:

    du_i^a/dt = L u_i^a + sum_t A_t( u_j^b, u_k^b' ) + f_i^a,    (a,b,b') matched by P_t      (7)

For n to infinity no short closed ring is left around a trio: own exchange in full, the sea without this trio, the answer real.

**K.** As T, but two waves that meet in one trio meet the same copies in every trio they share. Made because T shuffles neighbouring trios that ride one wave.

## 3. The demands

| | N | T, K |
|---|---|---|
| Energy | one T per trio | in every copy, sea's account included |
| Possible R | not shown | yes, a real process |
| Weak exchange, foursomes' own losses | right to order c³ of T (by hand) | **no:** rings of four trios missing |
| Uniform ride; mean gradient | exact | exact |
| Slow large ride | threads yes, **sea swirls aren't carried along** | **no** |
| Equal energies | T = 0 while memory ends | T = 0 |
| Pair balance (int b^H T) | imposed | yes |
| Slaved, unstirred | not checked | one slaving trio: yes, by hand |
| Memory ends | **not at c = 3** | none seen to grow |

**Ride against strangers.** Copies keep a trio's ride only if its three swirls meet the same copy of the rider. On six wave sets of 4 to 40 waves (`cover`) this leaves no commuting matching but the trivial one: the exact flow. Others aren't excluded. It fits the judged T1 of `followed-swirls`.

## 4. Made-up nets 11 to 15
Miss of T at the flow's energies, weighted by coupling, %, net by net (T's energies agree within .1 to 1.1%). B and pairs from `foursomes`.

| c | N0 | N | T | B | pairs |
|---|---|---|---|---|---|
| .25 | 3.4 to 4.1 | .6 .0 .3 .2 .2 | not run | 2 to 3 | 3 to 5 |
| 1 | 14 to 28 | none, 3, 1.5, 2 to 4, 4 | 5 5 9 4 4 | 4 4 8 6 6 | 9 to 19 |
| 3 | **none** | **none** | 11 14 7 10 8 | 13 8 13 9 5 | 20 to 44 |

- *Loop closed:* N, c = 1, nets 12 to 14: energies off .1 to .2%, T 1.8 to 3.1%. T: energies .2 to 1.2%, T 2 to 6% (c = 1 and 3). Energies are a blunt test here (judged).
- *Growth isn't only sampling* (`grow`, no draws, sea of exponential memory, for this check only). Net 11, c = 3: the mean of three threads falls to .1, then rises to 17 by age 4, more the finer the sea is resolved. Net 11, c = 1: it still falls at age 10, while draws scatter without bound after age 5: undecided.
- *Why:* a swirl that feeds two others pays for it. A passive one never does, and N's answer returns only the nudges' effect; it doesn't tire the sea.

## 5. Real waves with a gradient, loop closed (cells of `real-waves`)

| stress, % off exact | wave trios | T, two matchings | K, two | B | pairs |
|---|---|---|---|---|---|
| S2 | 2 | +37, +35 | exact by construction | +48 | +53 |
| S6 | 6 | +.2, -.9 | -4.9, -6.1 | +28 | +2 |
| U1, unstirred | 6 | -3.1, -2.8 | -1.7, -1.7 | +39 | about +4 (judge) |

Energy by wave: T 23 to 24, 3, 3%; K 3 to 4 and 1.5%. Exchange by wave: T 16 to 17, 7, 3%; K 7 to 8, 4%. My exact stresses are within 1.3% of the committed ones, their errors .4 to .7%. **N wasn't run on waves;** from c = 3 I expect it to run away.

**Few against many.** T fails where two trios share two of their three waves (S2) and does well with six. That fits "better among many"; two nested sets don't show it. **But** with many weak trios on a swirl, one trio stops mattering and the sea turns Gaussian: T becomes pairs with their own two-time average (argued, not proved). I'd then expect no gain over pairs in a full flow.
*Fair test:* 6, 12, 24, 48 waves in one shell, same total exchange, lines first; again with a slow long wave; T against pairs and exact draws, trio by trio.

## 6. Choices

| choice | forced by |
|---|---|
| start as strangers | (1), if the start is forgotten |
| N: Gaussian sea; C = G R | the statement; consistency with that start |
| T: own matching per trio | the statement; **breaks the ride** |
| K: pairs keep their matching | **gap:** half the ride |
| a wave that meets itself is one copy | right strength of its push |
| which solution | T, K: where one weak Gaussian start settles. N: turns from the uncoupled energies. **Gap** |

Numerical limits: copies (64 and 256 agree within errors), draws, step, last age.

## 7. Cost at Re_tau 180 (counts, untimed; line 30 core hours)
- **T, K as copies:** matchings spoil fast transforms. 2e6 wave trios, 130 heights, 30 operations: 1e10 a step; 1e5 steps: about 300 core hours a copy, growing about as Re^6; 1e6 numbers stored a copy. **T trio by trio,** 100 draws of 1,000 steps: over 100 a round.
- **N:** one draw is some ten simulations of about 70 each.
- *Cheaper, statement kept:* only T's limit, the pair closure (10 to 30, an earlier guess).

## 8. Whose method
N is Kraichnan's derivation (exact random answer) without his last step, plus v_ij and v_ijk. T is a cavity method; it isn't constrained decimation, as nothing is imposed on the sea. *Search summaries only:* [cavity on hypergraphs](https://arxiv.org/html/2412.14794v1), [Gaussian cavity](https://arxiv.org/abs/2406.14200), [sparse graphs](https://arxiv.org/abs/2606.08689) (few strong neighbours aren't Gaussian). Nothing found for turbulence; thin search. *Ours* (*cavity, Bethe, covering, Novikov, nudge*): the like-size card. Its loops ran away with a sea that was replayed; T's sea answers, N's runs away too.

## 9. What would kill them
- *N:* no answer at c = 3, once confirmed by other means. *T:* a miss that doesn't fall with the number of trios, or one slow wave.
- *The core:* in a true flow the answer in (5) stays as large as the threads however many trios there are.
- **PARKED:** a sea that is shared *and* tires. Missing: how a sea swirl pays for what it feeds without being followed.

**Not checked:** walls, slow ride by program, N on waves, novelty. **Slips:** N first lacked D, which (1) demands; I added it after seeing misses of 7% at c = .25. K was made after T's S2 and S6 numbers. For some minutes four processes ran, not three. Nothing refused, no closed file opened, repository untouched.
**Files** (`prog/`, logs beside): `six` (T), `threads`, `t_check`, `t_n6`, `n_loop`, `grow` (N), `lift`, `lift2` (T, K on waves), `cover`; `lib`, `core`, `truth` are committed programs.

---
## Lab book entry
### One trio whole in a passive sea (Swintha, 28 December 2026)
**Question.** If what disturbs a trio is passive for it, can that random problem be solved whole, and what is the sea's answer?
**Reasoning.** T = int [S <three nudges> + D <two nudges>] from a start as strangers. The answer is what nudges do to one another: u v_ij v_k and u u v_ijk. Put in a Gaussian sea (N), or let copies meet as strangers but answer (T).
**Outcome.** N: T within .6% at weak exchange, 1.5 to 4% at c = 1 on four of five nets, no answer at c = 3. T: always an answer, 4 to 14% at given energies; stress within about 3% on two wave nets, 35 to 37% off on the smallest; no slow ride.
**Label.** HINT, one hand, unjudged.
**What broke.** "The sea is passive": right for the ride, wrong for the account. "The sea is a stranger": right for the account, wrong for the ride.
**What it taught.** (1) The answer needs no new choice and is as large as the push. (2) On the sets tried, commuting copies that keep a trio's ride are the exact flow. (3) Missing is a shared sea that tires.
