# A swirl carried by a larger one: averages given the large swirl (Eydis, 30 December 2026)
**HINT, by hand, one hand, unjudged. For Tyra's desk.** I haven't read Marit's page or any value of the carrying exam. The numbers are from `eydis_check.py.txt`, log beside it; no form was run.

## Answer
**It can't be done as asked.** No rule that is told only pair averages, or the laws of groups of any fixed size, meets demand 2 for every large swirl that nobody can change. One large swirl alone can be held exactly. For many together, something must be *claimed* about their joint law, and *which* swirls are held is a border.
**What ends k's memory, and what only moves it?** Given everything that others can't change, its motion is exact and nothing is forgotten. Forgetting comes in only when we average over what we don't hold. So the line between the two isn't in the flow: it is in what the description holds.

## 1. The record
My route is **average last** (`../average-last/`, judged with limits): pairs inside each course of the large swirls, averaged afterwards. Its bars: nothing says who is a course; an unstirred course is never fed. One partner at a time (`../one-partner/`, judged) is exact for a ride by one wave and wrong for the same ride split over many. Drawing the sea and averaging last (`../sea-first/`) is out with unequal losses.
*New here:* the proof in 2; holding the **state** and not the course, which mends the feeding (3).

## 2. The step a judge can check
**Case.** Weak trio (k, a, b) with drive S and total loss g. Frozen swirls, which nobody can change, turn k into another wave k' and back at total rate s; the trio (k', a, b) has the same loss and no drive. Then exactly

    T = S < g/(g² + s²) >  over the law of s                                    (1)

**(a) Pair averages don't do.** One frozen swirl, < s² > = g². Gaussian: T g/S = **.656**. Two-valued, s = ±g: **.500**. Every pair average of the frozen swirl is the same at all times. A rule told only these, with the losses, couplings and starts, gives one answer to both.
**(b) No fixed size of group does.** Take n frozen swirls, n = 4, 6, ..., each ±1, s their sum. *Free:* all signs independent. *Tied:* the product of all signs is +1. Every group of n - 1 has the same law in both. With < s² > = g²:

| n | 4 | 6 |
|---|---|---|
| free | .650 | .649 |
| tied | .800 | .571 |

**So for any s there are two flows with the same laws of all groups of s and different exchange, both under demand 2's own terms.**
**(c) If a claim is added** ("large swirls are strangers to each other", "Gaussian"), (1) is an average over the sum of *all* of them at once. One at a time won't do (the split ride). So all that can't be changed must be held together.
**(d) The border.** The rule must hold a swirl whose partners change it by nothing. If they change it a little, either it is still held, and so on until all is held, which is the flow itself; or holding stops somewhere, a border; or it is held in part, with a share between 1 and 0 that nothing here fixes. For rules with a power series the record already says it more strongly: meeting demand 2 for all nets makes every order exact (`../../judge/push_between_nets_derivation.md`; connected terms, no means).

*Limits.* (b)'s tied signs are made up. *Added after handing in, for the desk to weigh:* a fluid may well make their like, since in an endless flow any few waves are Gaussian strangers whatever the law at a place ([eydis_claims.md](eydis_claims.md), top). So this binds a rule *for every* passive law, and says that a claim on the law is needed, not that no claim is good. (d) is an argument on rules that hold or average, not a proof for every rule. Settled swirls are frozen here.

## 3. What does work: one large swirl, its state held
Unknown: the law p(q) of one swirl and M_kp(q) = < u_k u_p | q >, for every present q. The trio is then a *pair*: T = < q M_kp(q) >.

    d(p M)/dt = p (L_q M + M L_q^T) + stirring - d/dq [ p ( -nu_q q M + < (push on q) u u | q > ) ]
    dp/dt     = - d/dq [ p ( -nu_q q + sum A_q M_kp(q) ) ] + noise                                       (2)

L_q: exact linear motion of the small swirls in U and in q, no slip included. *Closed by one claim:* **given q, the small swirls are Gaussian;** then < u_k u_p u_l u_m | q > is a sum of products of M.

| | by hand |
|---|---|
| **Demand 1** | a uniform ride by q: phases cancel for each q, any p(q). *Fails* if the ride is split over waves that aren't held |
| **2** | q unchanged: (2) is the exact linear law for each q, any p(q). One q only |
| **3** | first order: drive of T = A_q R_k R_p + A_k R_p R_q + A_p R_k R_q, all three legs, q unstirred too. The first comes from the last term of (2): with a *course* held it is missing (one example: drawn -.613, by hand -.615, course held -1.275) |
| **4** | one number T for the three legs |
| **5** | the brake on q is A_q M(q) at the present q; k's loss sits in L_q. No common integral |
| **6** | p stays positive only if the push on q keeps a proper form; **not shown** |

**What replaces "slow":** nothing is needed. (2) moves q and the small ones together.
**What closes q's law:** the second line of (2).
**Why it isn't the answer.** (i) One q. A real flow has many large swirls at once, and by 2 they must be held together; the law of many is out of reach. (ii) Without a role each swirl gets a table of its own, so T_kpq is held three times: given q, given k, given p. "Gaussian given q" and "Gaussian given k" are different claims, so beyond weak exchange I expect three answers for one number. An average of the three would be a choice. (iii) Trios without q give each other no forgetting here; adding pairs for them is a second claim.

## 4. Unknowns, equations, choices
Unknowns and equations match for one q: p and M(q). For all swirls: three tables per trio, one T too many twice over.

| Choice | Forced by |
|---|---|
| which q | **nothing: the border** |
| Gaussian given q | nothing: the physical claim |
| state and not course | the feeding of an unstirred q (demand 3) |
| trios without q: left out, or by pairs | nothing |
| frozen passive swirls in 2 | simplest case; one is enough to refute |

## 5. What I'd change in the brief
**Demand 2 is too strong for any closure on averages,** and Marit's form should not be failed for missing it in full. What can be asked: (2a) one passive swirl at a time, any law; (2b) for many, a stated claim on their joint law; (2c) an error that falls with (q/k), whose power is computed and not chosen. The judged (d/k)² for a trio disturbed as a whole (`../../judge/push_riding_pairs_derivation.md`) is of kind 2c.
*Would change my mind:* a rule outside "hold or average" that sees the law of the sum in (1) from few-swirl averages for the laws a fluid really makes.
