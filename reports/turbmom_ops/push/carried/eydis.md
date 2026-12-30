# A swirl carried by a larger one: averages given the large swirl (Eydis, 30 December 2026)
**JUDGED: SOUND WITH LIMITS for (1), 2(a), 2(b) and the form for one swirl; UNSOUND as first worded for "all must be held", 2(d) and "any closure on averages" ([report](../../judge/carried_two_proofs_derivation.md), whose wordings bind; quoted sentences are the judge's).** Corrected here. Numbers: `eydis_check.py.txt`, log beside it; no form was run.

## The limits, first
- **What is shown:** "For made-up nets with frozen passive swirls: no rule that is told only one-time pair averages, or the joint laws of groups of a fixed number of those swirls, together with couplings, losses and pair averages at the start, gives the exact settled exchange for every joint law the swirls can have. [...] It gives no lower bound on the miss as the group grows."
- **Not excluded:** a rule told *memories or answers* (in my own example the small swirl's exact answer gives the exact exchange); a rule with *one stated claim* on the large swirls' law ("Gaussian" gives the exact value there); settled flow of a given geometry; walls.
- **Withdrawn:** "demand 2 is too strong for any closure on averages"; that all large swirls must be held; that a border or a free share can't be avoided.
- **What works:** "One swirl that nothing can change, frozen or driven so that its present state is all that matters, can be held exactly by averages given its state." Which swirl is held is still a border, so this isn't the answer to the brief.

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
**(c) If a claim is added** ("large swirls are strangers to each other", "Gaussian"), (1) is an average over the sum of *all* of them at once. One at a time won't do (the split ride). So they can't be averaged one after another. *They needn't be held:* with "Gaussian" claimed, (1) is a closed function of the pair averages of the sum (judge).
**(d) Withdrawn as a proof.** For rules that hold or average I see three ways: hold all, stop at a border, hold in part by a free share. That the list is complete isn't shown.

*Limits.* The misses in (b) shrink with n: .15, .08, ..., .0002 at n = 40 (judge). All n swirls turn k into the same k', which a real box doesn't offer. (b)'s tied signs are made up. *Added after handing in, for the desk to weigh:* a fluid may well make their like, since in an endless flow any few waves are Gaussian strangers whatever the law at a place ([eydis_claims.md](eydis_claims.md), top). So this binds a rule *for every* passive law, and says that a claim on the law is needed, not that no claim is good. (d) is an argument on rules that hold or average, not a proof for every rule. Settled swirls are frozen here.

## 3. What does work: one large swirl, its state held
Unknown: the law p(q) of one swirl and M_kp(q) = < u_k u_p | q >, for every present q. The trio is then a *pair*: T = < q M_kp(q) >.

    d(p M)/dt = p (L_q M + M L_q^T) + stirring + (spread of q, if stirred) - d/dq [ p ( -nu_q q M + < (push on q) u u | q > ) ]
    dp/dt     = - d/dq [ p ( -nu_q q + sum A_q M_kp(q) ) ] + noise                                       (2)

L_q: exact linear motion of the small swirls in U and in q, no slip included. *Closed by one claim:* **given q, the small swirls are Gaussian;** then < u_k u_p u_l u_m | q > is a sum of products of M.

| | by hand |
|---|---|
| **Demand 1** | a uniform ride by q: phases cancel for each q, any p(q). *Fails* if the ride is split over waves that aren't held |
| **2** | q unchanged: exact for each q, any p(q), if q is frozen or its present state is all that matters. One q only |
| **3** | first order: drive of T = A_q R_k R_p + A_k R_p R_q + A_p R_k R_q, all three legs, q unstirred too. The first comes from the last term of (2): with a *course* held it is missing (one example: drawn -.613, by hand -.615, course held -1.275) |
| **4** | one number T for the three legs |
| **5** | the brake on q is A_q M(q) at the present q; k's loss sits in L_q. No common integral |
| **6** | first written: not shown. *Since then:* p and M can't turn negative while the solution is smooth (desk, by hand, [held_trio.md](held_trio.md)) |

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

## 5. After the ruling
Demand 2 stays in full (Ada: the fluid meets it), reported for each form in three lines: one passive swirl; many, under a stated claim; the error with its power, computed. The opening left is a rule with memories *and* a claim: [eydis_claims.md](eydis_claims.md).
