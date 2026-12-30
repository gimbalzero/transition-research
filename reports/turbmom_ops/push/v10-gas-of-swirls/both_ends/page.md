# The trio as a body in a gas (Hallveig, version 10, for the rivals' round "both ends", 30 December 2026)
**Result: NO FORM.** First version (3b1ac67f): **JUDGED, sound with limits; its headline unsound as worded** (Torgunn, [report](../../../judge/push_v10_copies_with_strangers_derivation.md)): "only unmixed copies pass" fails on small nets, by two counterexamples. Corrected below. **Step 5, new, for a flow with all its waves, is unjudged.** Brief: `push/both-ends/brief.md` (e9d3a257). No other rival's page or branch was read since the brief. No equation is offered, so the desk and the exam have nothing to read. One attempt, one repair. Machine time: under an hour.

**In short.** I took the gas literally: each trio flies in many copies of the flow, and partners may be strangers from other copies. Energies are then possible because something real has them (E7 for nothing). **The whole first correction (E6) then asks that it doesn't matter in which order a trio meets its partners.** On small nets some strangers survive that. In a box with all its waves, for factors fixed on whole trios, none do (step 5): what is left is the flow itself, a simulation and no equation.

## 1. The claim tried
*In words:* a trio is a body that meets partners; a partner met later may be a stranger, one from another copy with the same energies, and nothing is lost by that. **It fails E6 in the class of section 3.**

## 2. Why the trio's own equation, written straight, isn't new
For the trio's average T, with N the sum of its three losses and N4 of a foursome's four: a partner turns the trio into a foursome, and a second meeting brings it back.
- E6 fixes what feeds the foursome (trio average times energy) and how it dies (N4). Nothing else enters at that order.
- Solved as it stands this is "averages of two, three and four, fives left out": judged, blind to a uniform ride, **negative energies at strong exchange** (`judge/push_rival_two_accounts_derivation.md`).
- To mend that, the foursome must be disturbed too. A loss put on its legs feels a uniform ride (E1), so the loss must act on the foursome as a whole; that is the next rung of the ladder (`push/rungs/`), and so on.
- What the foursome loses to partners first shows two orders beyond E6. So E1 to E6 don't fix it, and E7 is a bound, not a rule. **On this road a further physical claim on how a group forgets is needed, and I have none that follows from the equations.** (By counting orders; not a proof that none exists.)

So I went the other way: secure E7 first, by a real process, and ask whether E6 can be had.

## 3. The attempt: copies, and what the first correction asks of them
Copies a = 1..n of a net of swirls, each with its own stirring, the same losses. Trio t = (k, p, q), coupling A, true energy balance:

    du_k^a/dt = - N_k u_k^a + stirring + sum over trios A_k sum_bc phi^t_abc u_p^b u_q^c ,      phi^t real numbers, held fixed

n = 1, phi = 1 is the flow; strangers in the wide sense are any other phi. Averages are over draws and copies. *Every phi keeps energy trio by trio (E2) and possible averages (E7).*

**Step 1. Leading order right in every copy** (E3): sum_bc phi_abc phi_a'bc = 1 if a = a', else 0; call it S = 1, on each leg.
If only the mean over copies were asked, E6 brings it back: a leg disturbed twice by the same trio carries (1/n) tr S², which must be 1 while (1/n) tr S = 1, so (1/n) tr (S - 1)² = 0.

**Step 2. The first correction.** With S = 1, a disturbance that starts and ends on one leg (K) is exact for every phi. One that joins two legs (the loop, L) runs through four trios that share six swirls. All its orders in time carry one and the same weight

    w = (1/n) sum phi¹_abc phi²_ade phi³_bdf phi⁴_cef        (a ring; the four trios may also be one trio four times over)

Losses, energies and couplings can be chosen at will and a rule must serve every net, so **E6 asks w = 1 for every ring whose loop isn't zero.** *(Needed: the factors don't depend on losses, energies or couplings; else rings could cancel each other.)*

**Step 3. w is at most 1.** Join phi¹ and phi² over a, and phi³ and phi⁴ over f: X_bc,de = sum_a phi¹_abc phi²_ade, Y_bc,de = sum_f phi³_bdf phi⁴_cef. S = 1 gives |X|² = |Y|² = n, and w = X.Y/n <= 1. **Equal to 1 only if X = Y:** it mustn't matter in which order the partners are met.

**Step 4. Real swirls with free couplings, one trio alone (judged: holds).** Take one trio's ring with itself. Write phi_a for the matrix (phi_abc) in b, c. X = Y, joined over each leg in turn, makes phi_a^T phi_d and phi_a phi_d^T symmetric for all a, d. Such matrices are made diagonal together by one turn of the b's and one of the c's, and S = 1 then gives

    phi_abc = sum_i e_i(a) f_i(b) g_i(c),      e, f, g three orthonormal sets of n

So, with the copies of each swirl turned (which changes neither its losses nor its stirring), the trio is **n separate trios of the flow itself.** If one and the same symmetric phi serves all trios of the net, the turn is the same for all, and the copies are n separate flows. []

*What this doesn't give (the judge's counterexamples):* (1) Three trios in a closed cycle of swirls, the third joined to the other copy: E6 holds, the next order doesn't. No ring of four closes that cycle. (2) Six complex waves in four trios with quaternions as factors: a wave's ring with itself has no loop there, w = 1 for the one ring of four, and the trios aren't the flow's. The next order is wrong again.

**Step 5. A box with all its waves (new, unjudged).** *Assumed:* every wave k but 0 is there; one factor per trio, fixed, the same for all components of the swirls; E6 for every ring of four waves with a loop, those included where one wave comes twice.
Each wave has a space V_k of its n copies, V_-k its conjugate. Read a trio's factor as a product: a in V_k and b in V_p give a.b in V_k+p. **A trio has one factor, so a.b = b.a.** Three waves k, p, q can be joined in three ways, and each pair of ways is a ring. So w = 1 says

    (a.b).c = a.(b.c)        for all k, p, q.          With a.b = b.a: the maps L_a: b -> a.b all commute.

This is what the quaternions lack: with one factor per trio at most one of the three rings can be right (check 3).
1. The adjoint of L_a is the L of the conjugate of a. So the maps L_a L_b^H, a and b in one V_k, take each V_p into itself, commute, and are made diagonal together: V_p = sum of parts, named by the eigenvalues chi. Every L_a keeps chi.
2. On one part L_a L_b^H = L_b^H L_a = m(a,b), a number, and S = 1 makes sum_a m(a,a) = 1. So all L_a with a in V_k are multiples of one unitary map there: a.b = f_k(a) U_k b.
3. a.b = b.a: f_k(a) U_k b = f_p(b) U_p a. Were a part of dimension 2 or more, a b with f_p(b) = 0 and an a with f_k(a) not 0 would give U_k b = 0. So each part has dimension 1, and there are n of them, one unit vector e_k in each V_k.
4. e_k.e_p = c(k,p) e_k+p, |c| = 1, c(k,p) c(k+p,q) = c(p,q) c(k,p+q), c symmetric. Such a c is s(k+p)/(s(k) s(p)): a new phase for each e_k takes it away (for signs that is the judged theorem of `push/no-go`).

So the copies of each wave, turned among themselves, are **n separate flows.** Strangers in, first correction wrong. []

**With phi changing in time** by a law that doesn't look at swirls, losses or strength, the same inequality between two times points the same way. *A sketch only;* the judge finds laws tied to a trio's losses that keep the leading order right, untested on E6.

**What follows inside this class:**
- *Pairs* are w = 0.
- *A uniform ride* (E1), **if the ride is itself a swirl of the copies:** at order V² the harm to a leg is exact and the loop pays back w of it, so (1 - w) of the harm stays, where all these rings have one w. If all copies of a draw share the ride it drops out for any phi (the judge; `followed-swirls`, form A). For a partner much larger than the trio but one of the copies' swirls, the same share leaves an s⁰ where E5 allows only s².

## 4. The repair: strangers only at strong exchange
Let the copies be the flow while exchange is weak and swap partners at a rate r that grows with the exchange. A swap rate adds to the trio's loss, so T loses the share r/N. The first correction is of order (exchange)² relative to T, so E6 asks r = 0 at that order. A rate that starts later passes E6, but wherever r > 0 the ride of section 3 does harm again, so **E1 isn't met either** (my first version said it was). And nothing I found fixes its size, start or shape. Not taken.

## 5. The three cases by hand (for the class, S = 1)
| Case | Answer |
|---|---|
| Strongly damped swirl | right as long as its two pushers aren't tied to each other: its energy needs S = 1 only. If they are, their joint average enters, and strangers miss it |
| A group that is only fed | leading order right (E3 with unstirred members holds: nothing divides by an energy) |
| Slow uneven ride | the uniform part leaves (1 - w) k²V² as harm; only w = 1 frees it, or a ride shared by all copies |

## 6. Choices
| Choice | What forces it |
|---|---|
| Copies with a number phi per trio as the picture of "strangers" | **nothing.** It is the class for which the result holds |
| Losses and stirring alike in all copies | copies of one flow |
| phi independent of the swirls' present state | **nothing;** section 4 treats one way out only |

## 7. Record searched, and why this isn't one of them
- `push/followed-swirls` T1, T2 (judged) and `push/riding-pairs`: *closest.* There a harmless ride makes the carrying matrices commute, and closing on pairs drops the crossed term. Here the demand is E6 instead of a ride, for the weight of every ring, and the end is stronger: not "groups that share a ride", but the flow itself.
- `push/no-go`, sign theorem (judged): signs on whole trios that keep the renaming rule are a renaming. That is my case n = 1.
- `push/possible-averages` (judged): copies with one memory must be frozen to be right in weak settled flow. Section 3 finds the same for changing phi and then goes on to frozen ones.
- Form B, foursomes, disturbers, one partner: closures of averages, no process; section 2 is their ground, and I add nothing to it.
- *Prior art:* the inequality is Kraichnan's setting (random couplings, 1961), and step 4 is ordinary algebra. I looked nothing up; no novelty is claimed.

## 8. Checks (screen-grade)
`crossing.py.txt`, `crossing.log.txt`: six swirls in four trios, exact expansion of all averages needed, no closure. *First try wrong:* I had forgotten each trio's ring with itself; the check showed it (residue up to .47 of the correction).
1. The first correction of each trio is K3 + w L3 + (w_t - 1) L0, w the ring of four, w_t the trio's ring with itself. L0 comes out the same from every try (to 1e-15).
2. Climbing w from random symmetric starts never passes 1; where it reaches 1 the matrices commute.

`waves.py.txt`, `waves.log.txt`: three waves and their sums, six trios, three rings.

3. Quaternions, each trio in either order, all 64 ways: one ring at 1 and the others at 1/4 in 24, all at 1/4 in 40. Never two.
A search from random starts for three rings at 1 was tried twice and dropped: too slow the first time, not climbing the second. It says nothing for or against step 5.

## 9. What this doesn't say
- Not that no equation meets E1 to E7. It covers real processes made of copies with fixed numbers on whole trios. **Not covered:** closures that aren't the averages of such a process, factors by component or by who carries (`followed-swirls` form B), factors that depend on the state, the losses or the strength, large swirls shared by the copies, noise with its own memory.
- **Nets cut to few waves:** strangers can pass E6 there (step 4). So passing E6 on a small net doesn't show E6 in a flow.
- Nothing on shear, walls or real strength.
- *Cost at Re_tau 180:* none to count.

**For the next try, a hint and no more:** a process whose strangers know the state, or possible energies proved without a process. Large swirls shared, small ones strangers (`followed-swirls`, form A) keeps E1; its known price is the push back on the shared ones.

## 10. Entry for the lab book (Ada enters it)
*Question.* Can a trio meet strangers as partners and keep both ends right? *Reasoning.* Copies with a factor on each trio give possible energies; the loop carries the ring weight w <= 1; w = 1 on all three ways of joining three waves makes the product of waves commute and associate, and then the copies are separate flows. *Outcome.* No form. Steps 1 to 4 judged with limits, step 5 unjudged. *What broke:* that a partner from the crowd is as good as one from the flow; and my first headline, on small nets. *What it taught:* the first correction knows whether a trio's partners know each other; a small net can hide it.
