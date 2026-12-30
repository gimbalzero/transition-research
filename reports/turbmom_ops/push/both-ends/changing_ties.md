# Ties between copies that change in time (Ada, 30 December 2026)
**Status: by hand, one person, UNJUDGED.** The door that the three pages of the both-ends round leave open. No program. Not a form; a look at whether one can be there.

## 1. The question
Copies a = 1..n of all swirls; trio t = (k, p, q) ties them with real numbers phi_abc(t), alike in all three legs. The round looked at fixed numbers. Here they are **random in time**, settled, with any memory. Their law may differ from trio to trio, may know the losses, the couplings and the settled energies. It doesn't know what the swirls are doing just now, nor how they are carried. n may be endless.

    du_k^a/dt = - N_k u_k^a + stirring + sum over trios A_k sum_bc phi_abc(t) u_p^b u_q^c

Energy balances and averages are possible, as something real has them (E2, E7).

## 2. A ride that differs from copy to copy (demand E1)
Copy a is carried at a steady speed V_a; the V_a are independent, Gaussian, width V, independent of all else. At leading order in the exchange (E3), what trio t hands to leg k is the exact bracket times

    (1/n) sum_abc integral_0^inf ds  Q_abc(s) e^(-N s) < exp(i (k.V_a + p.V_b + q.V_c) s) >,      Q_abc(s) = < phi_abc(t) phi_abc(t-s) >

with N the sum of the three losses. The exact flow has 1/N, whatever V.
- a = b = c: k + p + q = 0, so the ride drops out. Call this part D. It doesn't depend on V.
- At least one copy differs: the last factor is exp(-c² V² s²/2) with c > 0. Call this part M(V).

Three facts. *(i)* D + M(V) = 1/N for every V, so M doesn't depend on V. *(ii)* If Q_abc(0) is finite, |M| <= sum Q_abc(0) sqrt(pi/2)/(c V) -> 0 as V grows. So M = 0 for every V, V = 0 included. *(iii)* Q_abc is the correlation of a settled process with itself, so it is a sum of cosines with weights >= 0, and the integral of cos(w s) e^(-N s) is N/(N² + w²) > 0. So M(0) = 0 only if every Q_abc in it vanishes.

**So ties of finite strength that neither know the ride nor share it never mix copies.** Each copy goes by itself, with trios whose strength may flicker. That is as dear as the flow, and nothing is averaged. This needs only E1 and the leading order; E6 isn't used, and the numbers needn't be fixed.

## 3. The one way past it: ties white in time
Fact (ii) fails if phi has no memory at all: Q = 2 theta delta(s) feels no ride, mixed or not. Then the energies close on themselves, dE/dt with one number theta >= 0 a trio times the trio's *present* push. That is the old family (test-field, eddy-damped). **It misses E6:** where a trio's own push is zero its neighbours still push it, and no finite theta >= 0 gives that (judged, `judge/push_rival_process_derivation.md`).
A sum of a white part and a part with memory: the second mixes nothing (section 2). What such a sum gives on E6 isn't worked out.

## 4. What is left of copies
1. **Ties that know the ride:** read on paths. On record: the system of `push/system-behind/` section 2 and Kaneda's step.
2. **Ties that know the state** in another way.
3. **A ride shared by all copies,** that is: the large swirls are followed, not averaged. Form A of `push/followed-swirls/`; its price is the push back on the shared ones, and where "large" ends.
4. *Not a way out:* more copies, slower ties, ties that know the losses.

## 5. Choices
Ties blind to direction, spin and which leg carries; V_a independent between copies and steady (a settled law of rides that is the same for all copies would be case 3); E1 read at leading order; settled ties. All are limits of a "no", not of a form.

## 6. The round in one table
| | Marit | Ermengild | Hallveig |
|---|---|---|---|
| Form | none | none | none |
| Shown (judged with limits) | fixed ties that keep the whole first correction, at all energies, on a full set of waves: the copies don't mix | the same, by sum (X - Y)² = 2n(1 - tau), where foursomes can be rejoined | the same for a trio by itself; small nets where strangers do pass, and go wrong one order later |
| Claimed too much, cut by the judge | that E6 and E7 exclude each other | that the most disordered law doesn't exist | the step to a box with all its waves |

*Reading:* three hands, one wall. But they searched one record, which held the same setting, so they are three hands and not three independent ideas.
*What none of them shows:* that no equation has both ends right. Not covered: closures with no process behind them, and the four points of section 4.
**By the rules of the round there is no order among the three:** no form, no demand read.
