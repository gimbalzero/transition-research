# What fits the budget? (Aldith, 28 December 2026)
**JUDGED (Wiborgis, [report](../../judge/push_rivals_comparison.md), whose wordings bind): SOUND WITH LIMITS; neither A nor B is a candidate. The full ring's count is about 64 times too low; ring weight + ride harm = 1 holds for one symmetric table, the shortest ring and lowest order; "28 to 56%" may not be quoted for the ring.**
Read at 47afc202. **HINT: one hand, screen-grade, size 4 only, unjudged.** Nothing fitted or measured. Every variant tried is here.

## In six lines
1. **I found no form that fits the line and is shown to supply a missing part.** Two come near in cost. Neither is an equation yet.
2. Pairs take .4 to 1.0 core hours a round. That leaves 2 to 7 times as much.
3. For copies with one coupling table for all trios, both missing parts are **one number**: ring weight + harm of a shared ride = 1.
4. A real process, **three flows less their mean**, halves the pairs' miss in stress. It costs three simulations (63 h) and can't ride.
5. **The crossed ring alone doesn't mend the flow.** With loss and push from one graph it closes .3 of the twin's gap and none of the flow's.
6. A looser booking of the same ring seems to mend 28 to 56%. That gain is the booking's.

## 1. Budget (`count.py`; counts; only the pairs' round at 24 ages was ever timed)
| | core hours at Re_tau 180 |
|---|---|
| Pairs, ten rounds, 24 / 60 ages | 4 / 10 |
| One true simulation (project's count) | 14 to 31 |
| Ring, all trios and ages, 224 waves | 9e5 a round |
| Ring, random loops, known to 20% / 10% | 40 / 159 in all |

*Random loops:* draw three waves, three ages, and one line as a random shape; the rest is matrix products over heights. At size 4 one sample scatters 165 times the ring, because its patterns nearly cancel; heights will add to that. Sampling the patterns together should help; not tried.

## 2. Candidates
**A. Three flows less their mean.** *Claim: a swirl's pushers know each other in all ways but the shortest ring.*

    du^a/dt = L u^a + g [ A(u^a,u^a) - (1/q) sum_b A(u^b,u^b) ] + f^a,    sum_a u^a = 0,    g² = (q-1)/(q-2)

- g is forced by the exact first slope. **q is a choice: gap.** q -> infinity is the flow.
- A graph's weight against the flow's 1 (`weights.py`):

| q | one ring | six trios, two-coloured | eight trios (cube) |
|---|---|---|---|
| 3 | 0 | **1** | **1** |
| 4 | .5 | .5 | .5 |
| 6 | .75 | .625 | not run |
| scrambled, many waves | 0 | 0 | 0 |

- No copy obeys the flow's equation, so it isn't the flow. But it is solved by simulation: I have no closed equation for its averages.

**B. Pairs plus one ring.** *Claim: what pairs miss is one trio ring at a time.* Loss and push are both cut from the one graph with four trios (`two_time.py`):

    Sig = 4 A G C A + 16 [ four patterns ],     D = 2 A C C A* + 8 [ two ] + 16 [ three ]

Free: only that it stops there (**gap**). The graph isn't new: it is the triangle of `push/three-swirl-answer`, with bare corners.

**C. PARKED: one partner met any number of times.** *Claim: of all its disturbers, a trio meets only one more than twice.* Solve the trio's three legs in the whole field of one partner wave, and all others as pairs do. Take off what pairs already count, and sum over partners. A slow partner should ride and strain rightly, with no dividing size. 7000 samples in 20 h. *Missing:* the partner's own payment, possible averages, a program.

**D. PARKED: linear flow in a stranger's field,** du = L u + 2 alpha A(z,u) + a loss with memory. *Claim: a swirl is stirred by strangers.* Right push asks alpha² = 1/2; an unharmed ride asks alpha = 1. An alpha that depends on size meets both, but nothing forces its shape (`followed-swirls`, form B, again).

## 3. One number for both gaps
For one symmetric table f_abc with sum f_abc f_a'bc = 1, let lam be the weight of a triangle of three f along f:

    sum |[M_b, M_c]|² / 2 sum |M_b M_c|² = 1 - lam,         (M_b)_ac = f_abc

The left side is the harm of a ride shared by a trio. By hand; `potts.py` agrees to all printed digits for A and three random tables. For A, lam = (q-3)/(q-2). *So in this class ring signs can't be right while rides are wrong.* lam = 1 makes all M commute: separate flows (judged in `system-behind`). Couplings that differ by trio, or by who carries, lie outside.

## 4. Demands
| | A | B |
|---|---|---|
| Energy | each trio, summed over the copies | each trio; total to 1e-15 |
| Possible averages | yes, a real process | **no proof.** Push spectrum dips below zero in U, by 1e-4 of its largest (settled twin) |
| Uniform ride | mean speed exact; random ride harmful as 1 - lam (q = 3: wholly) | V² cancels at lowest order; harm from V⁴ on (judged for this triangle) |
| Slow ride with strain | no | same order only |
| First slope | exact | exact |
| Weak exchange, foursomes' losses | **no** at q = 3: that ring is missing | exact through fourth order (by hand; judged for this graph) |
| Slaved, unstirred swirls | not checked | not checked |
| Equal energies | exchange 0 | 0: ring sum .05 against 11 with unequal energies |
| Linear motion, no slip | exact | exact, in G |

## 5. Size 4
*Checks.* Pairs .8774 and .7789, as committed. My flow .8105 and .6966 (.8104, .6977). Ring sum against a separate scalar sum: 3e-9; against random fields: 1.02 ± .08. Exchange from Sig, D against exchange from the third moments: 1e-14.

**Stress, minus sign left out** (draws ± .001 to .002):

| | S flow | S twin 1 | U flow | U twin 1 |
|---|---|---|---|---|
| exact | .8105 | .821 | .697 | .714 |
| pairs | .8774 | same | .7789 | same |
| A, q = 3 | .842 | .856 | .740 | .749 |
| q = 4 | .859 | .857 | .757 | not run |
| q = 6 | .844 | not run | .736 | not run |
| **B, forced form** | **no answer found** | .861 | **no answer found** | .760 |
| B, ring booked as white stirring | .859 | .860 | .748 | .759 |
| B, ring booked as a motion L + W R^-1 | .847 | .858 | .734 | .756 |

- **B on the flow.** Followed up from pairs, the stress stays put: S .880, .881, .881 at ring weight .2, .4, .6; U .780, .780, .779. At .8 and at 1 the turns don't settle, damped or not. That is a statement about my search, not about whether an answer exists.
- **The two bookings** obey the same one-time balance, and nothing forces either. For the flow they differ by .012 and .014. They come nearer than the forced form; I choose neither.
- **q isn't a smooth road.** q = 4 is further off than q = 3, because it halves the two-coloured graphs. A quadratic in 1/(q-2) through q = 3, 4, 6 gives .8125 and .696 for the flow. That checks the program; it isn't a prediction, since infinite q *is* the flow.

**With the overall transfer taken out** (one factor beta; noise removed by halves):

| what is left, energy / stress transfer | S | U |
|---|---|---|
| pairs | .078 / .031 | .077 / .031 |
| A, q = 3 (ring weight 0) | .079 / .030 | .076 / .030 |
| q = 4 (ring weight .5) | .048 / .016 | .040 / .017 |
| pairs + computed ring, loop open | **.157** / .023 | **.155** / .025 |

So A's gain over pairs is *only* the overall factor (.923 to .961 in S), the likeness the brief warned of. Its pattern is no better. My reading, made after seeing this: the short ring sets which trios exchange, the longer two-coloured ones how strongly. The bare ring overshoots the pattern twofold.

## 6. Choices, and what would kill them
*Forced:* g (first slope); the two-time form of B (one graph). *Nothing forces:* q; stopping at one ring; bare corners; the two bookings (not to be used); taking the answer followed up from pairs. All are **gaps**. *Numerical:* ages to 6 and ring step .2. The ring's share moves by .0006 or less at step .1, and not in four digits at age 9. The closed loop has no step check.
- *A:* a miss that doesn't stay half at 192 waves, or one slow wave. *B, form:* a second search that finds no answer either. *B, core:* dressed corners that still leave the flow's stress where pairs have it.
- *Next, cheap:* q = 3 at size 40. If it is right there, the long two-coloured rings are the whole overall miss.

**Prior work.** [Hu and Rosenhaus](https://arxiv.org/html/2303.03421v2), queried through a reader: random couplings solved at large numbers, corrections named as future work. Search summaries only: [skeleton sampling](https://arxiv.org/abs/1012.5808), [vertex sampling](https://arxiv.org/abs/1806.01232), [a large-N shell model](https://arxiv.org/abs/chao-dyn/9701015), [unphysical answers of such series](https://arxiv.org/abs/2102.04508). Nothing found on A for turbulence; thin search, no novelty claimed. *Ours, searched:* Potts, zero sum, triangle weight, random coupling, Wiener-Hermite, sampled sums. Hits: `three-swirl-answer`, `system-behind`, F3.

**Not checked.** Sizes above 4, walls, slow ride by program, a second hand, `verify_logs.py`.
**Slips.** The bookings were run before I derived the forced form. The first two-time program lacked a pattern, then had a wrong edge weight; the exchange identity caught both (`two_time_first_*.log`). A first, noisy ring estimator was dropped and its few outputs weren't saved; a sampling job was stopped unread. Small helpers ran for seconds beside three jobs. The named folder didn't exist; I made it. Nothing refused, no closed file opened, repository untouched.
**Files.** `theirs/` (committed programs, unchanged); A: `qdraw.c`, `qrun.py`, `potts.py`, `weights.py`; B: `rings.py`, `ring.c`, `two_time.py`, `open.c`, `loop_two.py`, `loop_damped.py`, `loop_weight.py`, `loop4.py` (bookings), `fields.py`; checks: `known.py`, `known2.py`, `t_ring.py`; readings: `flat.py`, `pattern.py`, `scatter.py`, `count.py`. Logs beside them.

---
## Lab book entry
### What fits the budget? (Aldith, 28 December 2026)
**Question.** Is there a form at a few times the pairs' cost that supplies the ring signs or the ride?
**Reasoning.** For copies with one table f, sum fff = lam f, the harm of a shared ride is exactly 1 - lam. q flows less their mean have lam = (q-3)/(q-2). The first dropped ring gives loss and push from one graph.
**Outcome.** None found. Three flows less their mean halve the stress miss for three simulations, all of it in the overall factor. The bare ring closes .3 of the twin's gap, leaves the flow's stress at the pairs' value up to weight .6, and has no answer found at full weight.
**Label.** HINT, one hand, unjudged, size 4.
**What broke.** "What pairs miss is one trio ring at a time", with bare corners. "Random sampling makes the ring cheap": its patterns nearly cancel.
**What it taught.** (1) In this class of copies, ring signs and rides are one gap. (2) A one-time balance leaves the ring's place in time open, and that freedom alone moves the stress by 1.5 to 2%. (3) How strongly trios exchange and which ones exchange go with different rings (hint).
