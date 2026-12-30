# The trio as a body in a gas (Hallveig, version 10, for the rivals' round "both ends", 30 December 2026)
**Result: NO FORM, and this stops it. Unjudged.** Brief: `push/both-ends/brief.md` (e9d3a257). No other rival's page or branch was read since the brief. No equation is offered, so the desk and the exam have nothing to read. One attempt, one repair, both below. Machine time: minutes.

**In short.** I took the gas literally: each trio flies in many copies of the flow, and partners may be strangers from other copies. Energies are then possible because something real has them (E7 for nothing). **But the whole first correction (E6) can only be right if the copies' trios are the flow's own trios, unmixed.** Strangers, in any amount, cost the first correction. What is left is the flow itself, which is a simulation and no equation.

## 1. The claim tried
*In words:* a trio is a body that meets partners; a partner met later may be a stranger, one from another copy with the same energies, and nothing is lost by that. **It is wrong,** by the proof in section 3.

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

Losses, energies and couplings can be chosen at will and a rule must serve every net, so **E6 asks w = 1 for every ring whose loop isn't zero.**

**Step 3. w is at most 1.** Join phi¹ and phi² over a, and phi³ and phi⁴ over f: X_bc,de = sum_a phi¹_abc phi²_ade, Y_bc,de = sum_f phi³_bdf phi⁴_cef. S = 1 gives |X|² = |Y|² = n, and w = X.Y/n <= 1. **Equal to 1 only if X = Y:** it mustn't matter in which order the partners are met.

**Step 4. X = Y means no strangers.** Take one trio's ring with itself. Write phi_a for the matrix (phi_abc) in b, c. X = Y makes phi_a^T phi_d and phi_a phi_d^T symmetric for all a, d. Such matrices are made diagonal together by one turn of the b's and one of the c's, and S = 1 then gives

    phi_abc = sum_i e_i(a) f_i(b) g_i(c),      e, f, g three orthonormal sets of n

So, with the copies of each swirl turned (which changes neither its losses nor its stirring), the trio is **n separate trios of the flow itself.** If one and the same symmetric phi serves all trios of the net, the turn is the same for all, and the copies are n separate flows. []

**With phi changing in time** by any law independent of the swirls: the averages in S and w are then over that law too, S must hold between two times within the trio's life, and equality in the same inequality makes phi the same at both times. So fresh strangers during a trio's life are excluded as well.

**What follows inside this class:**
- *Pairs* are w = 0. Each stranger let in costs the loop its share.
- *A uniform ride* (E1): at order V² the harm to a leg is exact and the loop pays back w of it, so (1 - w) of the harm stays, where all these rings have one w. The large end (E5) breaks by the same number: an s⁰ is left where only s² is allowed. So E1, E5 and E6 aren't three faults here but one.

## 4. The repair: strangers only at strong exchange
Let the copies be the flow while exchange is weak and swap partners at a rate r that grows with the exchange. **By hand it fails to be an equation.** A swap rate adds to the trio's loss, so T loses the share r/N. The first correction is of order (exchange)² relative to T, so E6 asks r = 0 at that order. A rate that starts later is allowed by E1 to E7, but nothing forces its size, its start or its shape: a free function (rule 11). Asking the next exact order pushes it one step further, and so on. Not taken.

## 5. The three cases by hand (for the class, S = 1)
| Case | Answer |
|---|---|
| Strongly damped swirl | right as long as its two pushers aren't tied to each other: its energy needs S = 1 only. If they are, their joint average enters, and strangers miss it |
| A group that is only fed | leading order right (E3 with unstirred members holds: nothing divides by an energy) |
| Slow uneven ride | the uniform part leaves (1 - w) k²V² as harm; only w = 1 frees it |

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

## 8. Check
`crossing.py.txt`, `crossing.log.txt` (screen-grade): six swirls in four trios, exact expansion of all averages needed, no closure. *First try wrong:* I had forgotten each trio's ring with itself; the check showed it (residue up to .47 of the correction), and step 2 now has it.
1. The first correction of each trio is K3 + w L3 + (w_t - 1) L0, w the ring of four, w_t the trio's ring with itself. L0 comes out the same from every try, two and three copies alike (to 1e-15). In one try all four w_t are 1 and w is .05: each trio is the flow's own and the net still isn't, so the ring of four is a demand of its own.
2. Climbing w from random symmetric starts never passes 1; where it reaches 1 the matrices commute.

## 9. What this doesn't say
- Not that no equation meets E1 to E7. It covers real processes made of copies with numbers on whole trios that don't look at the swirls' state. **Not covered:** closures that aren't the averages of such a process, factors by component or by who carries (`followed-swirls` form B), factors that depend on the present state, noise with its own memory.
- For phi that differ from trio to trio, step 4 is shown for each trio alone; that the turns of different trios then fit together isn't shown.
- Nothing on shear, walls or real strength. Step 2's "one weight for all orders in time" is by counting and by the check on one net.
- *Cost at Re_tau 180:* none to count. The only member that passes is the simulation itself.

**For the next try, a hint and no more:** a process whose strangers know the state, or possible energies proved without a process. "Take the partners from a gas" by itself is closed inside this class.

## 10. Entry for the lab book (Ada enters it)
*Question.* Can a trio meet strangers as partners and keep both ends right? *Reasoning.* Copies with a factor on each trio give possible energies; the loop carries the ring weight w <= 1; w = 1 needs the partners' order not to matter, and then the trios are the flow's own. *Outcome.* No form; unjudged. *What broke:* that a partner from the crowd is as good as the one from the flow. *What it taught:* harm by a ride, the wrong large end and the wrong first correction are one fault in such copies: partners who don't know each other.
