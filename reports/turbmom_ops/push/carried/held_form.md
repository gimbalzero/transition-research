# Averages given the state of one swirl: declared for the testing desk (30 December 2026)
Asked for by the desk (`push/desk/README.md`, branch `claude/v7-kept-and-dropped`) before any line is worked. **What counts:** section 3 of [eydis.md] at commit 63c7945c *with this page as first committed*; where they differ this page holds. Readings made only now are marked **(chosen now)**. No row was tried on a program to make one; what I knew before is in 5.

## 1. The form
**The net.** One held swirl with real components q_a (its *whole* state: real and imaginary parts, every component; if it is pushed from outside by something with a memory, that memory's variables too). All other swirls: real components u_i. In place of waves, sums over repeated indices:

    du_i = ( L_ij + q_a B^a_ij ) u_j dt + noise,  power 2 D_ij            exact motion, given q
    dq_a = ( l_ab q_b + f_a + G^a_ij u_i u_j ) dt + noise, power 2 Q_ab
    G^a = - (B^a + B^a transposed)/2                                       energy kept, trio by trio

| Symbol | Meaning |
|---|---|
| L, l | all linear motion of the u and of q: loss, mean gradient, pressure, no slip; given, may change in time. L has no term between q and the u |
| f | a steady force on q (a mean flow counted as q); zero else |
| B^a | what q_a does to the u: true couplings, carrying and straining alike |
| G^a | what pairs of u do to q_a: true couplings, symmetric |
| D, Q | white Gaussian stirring, that of q separate from that of the u |
| p(q,t) | law of q |
| M_ij(q,t) | < u_i u_j given q >, the full table, ties between different trios included |
| N | p M |

**The claim:** *given the present q, all u together are Gaussian with zero mean.*
**The equations** ((2) in full; d_a = d/dq_a):

    dp/dt = - d_a [ (l q + f)_a p + tr(G^a N) ] + Q_ab d_a d_b p
    dN/dt = (L + q_a B^a) N + N (L + q_a B^a)^T + 2 D p
            - d_a [ (l q + f)_a N + N tr(G^a M) + 2 N G^a M ] + Q_ab d_a d_b N                  (2)

The last term of each line is the spread of a stirred q; it was only named in [eydis.md]. p and N vanish far out. The claim is used once: in N tr(G M) + 2 N G M, which stands for p < (u.G u) u u | q >.
**It gives:** p, M(q), and from them every one-time average, the exchange T of each trio that holds q (T_kp = integral of q N_kp), and fourth averages. **It doesn't give** a two-time average, an answer to a nudge or a memory.
**q given from outside** (nothing changes it): G = 0 in the first line and in the bracket. Then no claim is used.

## 2. The word
**Stated starts.** At t = 0 any law of q; given q, the u are Gaussian with zero mean and any M(q) without negative eigenvalues. Then marched. A settled state is claimed only as an answer of (2) set to rest that has p > 0 and no negative M. *Not claimed:* that one exists, is single, or is reached. Not every state: a state whose u aren't Gaussian given q isn't offered.

## 3. How it is read in a net
| Question | Reading | Forced by |
|---|---|---|
| Which swirl is q? | the one the case names. If none is named: **any one may be taken, and a failure or a missing answer with one of them counts (chosen now)** | **nothing** |
| Several trios that share q | all u in one table M(q); ties between trios through q are in it. One Gaussian for all u together, not one a trio **(chosen now)** | the claim's wording "the small swirls" |
| **Trios without q** | **not offered.** By the claim < u_k u_p u_l given q > = 0, so such a trio would exchange nothing, wrongly. The form isn't meant for a net that has one | nothing fills the gap; pairs with memory there would be a second claim |
| One T or three? | one: T stands in the budgets of q, k and p with their own couplings | the exact motion (G from B) |
| Zero mean given q | kept at all times | turning the sign of all u changes nothing if every trio holds q once; with other trios it fails |
| State and not course | the present q only | first drive of an unstirred q |
| Two swirls held | not offered: q is one swirl | - |

**So it is meant for nets in which every trio holds q exactly once, and for nothing else.** It is no closure for a flow.

## 4. Which rows
"By build": a pass that couldn't have been a fail.

**memory.md**
| Row | Applies? |
|---|---|
| M1 | yes, by build |
| M2 | no: with the ride as q, the exchange among the others is in trios without q |
| M3 | yes, by build |
| M4 | yes, by build: (2) keeps L(t) whole and in a sudden bend nothing else acts |
| M5, M6 | no: they bind forms for every state |
| M7 | yes; the start is offered. Only first order is asked, so I expect little chance to fail |
| M8 | can't be tried: no two-time average |
| *Prints* | one-time ones can be had, T4 and T6 of the e⁶ print too, for nets as in 3. Nothing about memories or answers |

**carried/checks.md**
| Check | Applies? |
|---|---|
| 1, 5a | **no, and this is a gap, not an excuse:** the trio asked about doesn't hold q |
| 2 | yes, by build: q is given from outside and its state is all that matters. For the other q in the text, with (1 + bt) exp(-bt), its second variable belongs to the state |
| 3, 5b | yes. One trio, q as named |
| 4 | yes, by build |
| 6a, 6b, 6c | **yes; these can fail.** Nothing in (2) is shown to keep p and M possible |
| 6d | yes, but once 6c holds a real law stands behind the averages, so by build |

**cases.md**
| Case | Applies? |
|---|---|
| 1 | no: each leg has its own outside swirl, and the trio holds none |
| 2 | only for a net in which every trio holds q. *I know its answer:* p Gaussian, M = F solves (2), by hand, done while writing this page. So it can't count as a blind pass |
| 3 | **yes, and it can fail:** all pairs share q, which is the large swirl. Not tried |
| 4 | yes, by build, if the outside swirl's state is held |
| 5 | no: programs with copies |

## 5. What was known before
*Added after the desk's first row (30 December, 01:45; nothing above is changed):* 6a and 6c pass along the march, and "nothing in (2) is shown to keep p and M possible" is overtaken by Jodis's argument ([held_trio.md](held_trio.md)). The missing answer named in the first point below was a failed search for a settled state; the march runs on. It no longer counts as shown against the form.
- One stirred trio solved to rest by two programs apart: T within 1.3% with swirl 1 or 2 held; with swirl 3 held **no possible answer from coupling .5 up** ([held_trio.md]). By the reading in 3 that is a missing answer, and it counts against the form.
- Told by another version, at a judge there: the claim is false at second order in the coupling in the true law of a trio.
- First order with an unstirred q: right by hand ([eydis.md], demand 3), so checks 3 and 5b are expected to pass.
