# What makes a foursome forget (Irmburg, 28 December 2026)
Read at b22748ff. **HINT: one hand, screen-grade, made-up nets of six, unjudged.** Nothing measured or fitted; no form was dropped or changed because of the draws.

## In six lines
1. The settled series is worked out one order further (c^4, relative) and checked two ways to rounding on seven nets.
2. Beyond its own losses a foursome is disturbed in **three** ways: one swirl alone, two swirls together, one swirl splitting while two others merge. A fourth term isn't forgetting: **two trios meet and feed the foursome.**
3. One swirl alone is the smallest of the three. So "a foursome forgets as four single swirls do" can't be the answer.
4. This order excludes forms. It doesn't single out one resummation.
5. New form, **glue**: *a foursome forgets as the two trios it is made of, less the swirl they share.* It is exact in the weak limit for unequal losses, stores only pairs and trios, and has no number. It isn't exact at the next order.
6. At the strongest exchange glue's T is mostly worse than B's. **I have no form that meets all demands.**

## 1. Exact
Connected averages k_m of m swirls, R given; stirring and R's own shift drop out. V splits a swirl into two; VR splits it and pairs one part off with another leg.

    N3 T  = c S + c V k4                                                  (1)
    n4 k4 = c [ VR T + V k5 ]                                             (2)
    n5 k5 = c [ VR k4 + V(T,T) ] + c V k6 ,   k6 = O(c^4)                 (3)

Lowest order of (2) is the judged term. Put (3) into (2): **every term of the next order is V (1/n4) V (1/n5) [ VR (1/n4) VR T + V(T,T) ]**, each group with its own losses. *Check* (`t1.py`): the sum over all histories against moments about the given R: 1e-13 or better.

Shares of the new terms (sizes added up, five nets with unequal losses):

| by what happens to the foursome | | by graph | |
|---|---|---|---|
| one swirl alone | 16 to 25% | a swirl's own forgetting | 46 to 63% |
| two swirls together | 32 to 46% | corner solved again | 27 to 37% |
| one splits, two merge | 24 to 34% | crossed | 10 to 22% |
| two trios meet | 4 to 27% | | |

## 2. Forms
**O4, own losses.** Drop k5. (F1 of `rings/inventor/card.md` is this in a frame that proves positive energies; not new.)
**O5.** Drop k6.
**Legs.** 1/n4 becomes int ds G_a G_b G_c G_d, each G a swirl's own answer from the pair closure. (Form S, parked in `trio-memory`.)
**Glue.** Foursome K is born when leg i of trio t is split through trio s:

    w_K = w_t + w_s - w_ii                                                (4)
    w_t = N_t + c² sum_K (what returns to t itself)/w_K                   (5)
    w_ii = 2 n_i - 2 c² sum_t A_i (A_p E_q + A_q E_p)/w_t                 (6)

With own losses only, (4) gives n4 exactly: the shared swirl is counted twice and taken off twice. Every group in it is closed, so its waves sum to zero.
- *Glue-b:* the loss belongs to the birth.
- *Glue-K:* one loss per foursome, mean over its ways of being glued, in F1's frame.
- *Glue-t:* w_t = cS_t/T_t and w_ii = 2 n_i F_i/E_i (turnover) instead of (5), (6).

**Full vertex.** The three-swirl answer with one loop. Known (Martin-Siggia-Rose vertex equation, 3PI), at given energies.

**Against the exact next order** (miss of the new term, five nets):

| O4 | Legs | Glue-b | Glue-t | Full vertex (by graph count) | O5 |
|---|---|---|---|---|---|
| 100% | 74 to 87% | 13 to 57% | 40 to 104% | 10 to 23% | 0 |

- Legs gets exactly "one swirl alone" and nothing else. Glue gets no class exactly.
- Full vertex gets all but the crossed graph. Adding that graph would get all, still with pairs and trios as unknowns: **not programmed**, and no reason to stop there is known.
- O5 gets all, by following fives; it isn't self-consistent. B is wrong one order earlier.

## 3. Nets 11 to 15 (all losses unequal; chosen before any run)
Miss of T **at given energies**, weighted by coupling, %, net by net. Reference: moments (c = .25); committed draws, error .2 to .5% (c = 1, 3).

| | c = .25 | c = 1 | c = 3 |
|---|---|---|---|
| B | 2.8 2.6 2.1 2.2 2.2 | 4 4 8 6 6 | 13 8 13 9 5 |
| pairs, own two-time average | 2.9 3.5 3.5 4.8 3.4 | 9 19 18 18 17 | 20 44 39 22 33 |
| O4 | .5 .5 1.1 1.4 .8 | 14 17 24 30 21 | 53 49 61 71 59 |
| F1 | .4 .5 1.3 1.5 1.0 | 13 17 25 30 22 | 53 49 61 71 60 |
| O5 | .06 .05 .15 .18 .11 | 6 8 13 19 12 | 57 54 69 127 82 |
| Legs | .4 .4 .8 1.0 .7 | 8 10 14 18 12 | 18 21 29 40 29 |
| Glue-b | .35 .06 .09 .20 .32 | 7 2 5 3 8 | 27 18 26 8 25 |
| Glue-K | .25 .06 .19 .19 .37 | 8 2 5 3 6 | 28 19 25 7 24 |
| Glue-t | .5 .3 .3 .6 .4 | 10 7 none 8 9 | 30 31 34 17 27 |
| Full vertex | (two nets) .03 .20 | 1 1 5 .6 2 | 7 15 9 4 7 |

- Full vertex at c = 3 moves by up to 1.8 points between two grids: not converged.
- Glue-t on net 13 stops where a T passes through zero.
- *At the form's own energies* (four nets), miss of T: c = 1: B 3 to 5, Glue-K 1 to 4, O4 9 to 23. c = 3: B 3 to 7, Glue-K 2 to 11, O4 27 to 47. Net 15 ran out of time; Legs, pairs, full vertex not run.

**A swirl with negative own loss (-.1), unstirred; a slaved one (loss 10, unstirred).** c = 1, nets 11 and 12, own draws:

| | B | O4 | O5 | Legs | Glue-b |
|---|---|---|---|---|---|
| negative loss | 5, 9 | 15, 23 | no answer, 8 | 9, 11 | 11, 6 |
| slaved | 3, 6 | 14, 8 | 4, 4 | 9, 5 | 6, 3 |

All n4 were still positive there (least .26).

## 4. The demands

| | O4 | Legs | Glue-K | Full vertex |
|---|---|---|---|---|
| Energy trio by trio | yes | yes | yes | yes (judged) |
| Uniform ride, foursomes too | yes | yes | yes | yes |
| Slow large ride | rider cancels in each foursome, by hand | no | **no** | no (judged) |
| Start: first slope, second order in time | yes, if fours are marched | T yes; later not shown | not shown | not shown |
| Weak settled limit, unequal losses | yes | yes | yes | yes |
| Slaved swirl, lasting pushers | yes, by hand | yes, by hand | yes, by hand | not shown |
| Possible energies | not shown; F1 has a proof | not shown | F1's proof, only if all w_K > 0 | not shown |
| Steady solution exists | F1: yes if every swirl is stirred | not shown | not shown | not shown |
| Which counts | followed up from weak c: **gap** | same | same | same |
| Equal energies | T = 0 | T = 0 | T = 0 | yes (judged) |
| March needs | T's past, or fours | T's past and G | form not written | two-time vertex |

Glue-t gives 0/0 at equal energies.

**One loss per foursome is forced.** Under a slow rider, births of one foursome from three neighbouring trios cancel only if they die alike (by hand). So Glue-b is out here, whatever its numbers. Glue-K still fails: (5) counts the ride as a trio's forgetting, which shortens other foursomes' memory.

**Feeding by a mean gradient.**
- In the motions that L itself keeps apart, n4 is a sum of four rates of L, with positive real part while the mean is linearly stable. Feeding then sits in R's off-diagonal part, not in a negative loss.
- If n4 <= 0, 1/n4 is no longer the integral of a memory: O4 prints a number that means nothing. Glue may stay positive, without guarantee; if w_K <= 0 it has no answer.
- Between walls "what returns to t itself" depends on the basis. **Gap: glue isn't defined there.**

## 5. Cost
- O4, Legs, Glue: trios stored, foursomes only summed. With 20 shapes a leg (untested): 3e8 stored, 6e11 foursomes of about 13 histories, so 1e13 terms a round before R's sums across height. A count, not a timing.
- O5 must solve for fours: out of reach. Full vertex: out of reach (judged).

## 6. Choices

| choice | forced by |
|---|---|
| one loss per foursome | slow ride |
| mean over the ways of gluing | **gap** |
| "returns to itself" as a trio's rate | **gap** |
| a rate instead of a memory in age | **gap**: a trio's memory needn't be exponential |
| F1's frame, gain used once | the proof only: **gap** |
| stopping at fours, fives or one loop | **gap** |
| Legs: C = E G in the partners | **gap** |

None is ready as a final equation.

## 7. What would kill them
- *Glue's equation:* a slow rider with growing speed on real waves; I expect it to fail. *Glue's core:* the flow's foursome lifetimes, measured one by one, bear no relation to their trios'.
- *Legs:* a slow rider too.
- *Best next step:* a trio's rate that ignores a slow rider without dividing by T. **PARKED:** I have none. Second: the crossed graph added to the full vertex, on nets only.

## 8. Sources, searches, slips
- *Seen as search summaries only:* [Berges 2004](https://arxiv.org/abs/hep-ph/0401172) (3PI complete to three loops, a four-point function needed from four), [Carrington](https://arxiv.org/abs/hep-ph/0401123) (4PI). *Abstract only:* [Calzetta](https://arxiv.org/abs/2509.03523). Nothing found on 4PI for turbulence, nor a rule like (4); no novelty check.
- *Ours, searched:* glue, superposition, Kikuchi, coupled cluster, four swirls, own losses, crossed, test-field. Nearest: F1 and F3 in `rings/inventor/card.md`. F3 gives fours their trios' mean clock, ratio 1 assumed; (4) has no ratio.
- The disk was full for a moment while I tried to open a PDF; I dropped the paper and removed that copy. No closed file opened, repository untouched.
- *Not checked:* waves, shear, walls, slow ride by program, many trios, a march.

**Files:** `exact.py`, `t1`, `t2` (series); `forms.py`, `t2b.py`, `square.py`, `fv.py` (forms); `truth.py`, `t4`, `t5`, `t6` (tables). `lib.py`, `ring.py`, `ring.c`, `follow.py` are copies of committed programs.

---
## Lab book entry
### What makes a foursome forget (Irmburg, 28 December 2026)
**Question.** Once exchange is strong, what ends the memory of the four swirls that disturb a trio, beyond their own losses?
**Reasoning.** With R given, n4 k4 = c[VR T + V k5], n5 k5 = c[VR k4 + V(T,T)] to the next order. Each history can be sorted by what it does to the foursome.
**Outcome.** One swirl alone, two together, one splitting while two merge, and two trios meeting, which feeds. The first is the smallest forgetting. Glue, w_K = w_t + w_s - w_ii, closes on pairs and trios and is exact in the weak limit, but not at the next order; at the strongest exchange it is mostly worse than B at given energies.
**Label.** HINT, one hand, unjudged.
**What broke.** "Four single swirls": a fifth of the exact term. "One more exact order helps at strong exchange": O5 is worse than O4 on all five nets at c = 3. A loss that belongs to the birth: it notices a slow rider.
**What it taught.** (1) Exact at weak exchange says little about strong. (2) One loss per foursome is forced by the slow ride. (3) A trio's own rate counts the ride as forgetting; that is the next thing to mend.
