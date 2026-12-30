# Ties between copies that change in time (Ada, 30 December 2026)
**Status: by hand. JUDGED (Alvhild, [report](../../judge/push_changing_ties_derivation.md), whose words bind): section 2 SOUND WITH LIMITS; section 3's reason and section 4's list UNSOUND as first worded** (3ec7b420), corrected here, the corrections unjudged. The door that the three pages of the both-ends round leave open. No program. Not a form; a look at whether one can be there.

## 1. The question
Copies a = 1..n of all swirls; trio t = (k, p, q) ties them with real numbers phi_abc(t), alike in all three legs. The round looked at fixed numbers. Here they are **random in time**, settled, with any memory. Their law may differ from trio to trio, may know the losses, the couplings and the swirls' own settled energies. It doesn't know what the swirls are doing just now, nor how they are carried, nor how strongly. Copies have equal energies and losses and are stirred independently. n may be endless if (1/n) sum Q(0) stays bounded.

    du_k^a/dt = - N_k u_k^a + stirring + sum over trios A_k sum_bc phi_abc(t) u_p^b u_q^c

Energy balances and averages are possible, as something real has them (E2, E7).

## 2. A ride that differs from copy to copy (demand E1)
Copy a is carried at a steady speed V_a; the V_a are independent, Gaussian, width V, independent of all else. At leading order in the exchange (E3), what trio t hands to leg k is the exact bracket times

    (1/n) sum_abc integral_0^inf ds  Q_abc(s) e^(-N s) < exp(i (k.V_a + p.V_b + q.V_c) s) >,      Q_abc(s) = < phi_abc(t) phi_abc(t-s) >

with N the sum of the three losses. The exact flow has 1/N, whatever V.
- a = b = c: k + p + q = 0, so the ride drops out. Call this part D. It doesn't depend on V.
- At least one copy differs: the last factor is exp(-c² V² s²/2) with c > 0. Call this part M(V).

Three facts. *(i)* D + M(V) = 1/N for every V, so M doesn't depend on V. *(ii)* If Q_abc(0) is finite, |M| <= sum Q_abc(0) sqrt(pi/2)/(c V) -> 0 as V grows. So M = 0 for every V, V = 0 included. *(iii)* Q_abc is the correlation of a settled process with itself, so it is a sum of cosines with weights >= 0, and the integral of cos(w s) e^(-N s) is N/(N² + w²) > 0. So M(0) = 0 only if every Q_abc in it vanishes.

**Judge's words:** "Copies of equal energy, independently stirred, each carried at its own independent speed. If settled ties have a memory that can be integrated, and their law knows neither the ride nor its strength, then a harmless ride at leading order leaves no tie between different copies." (Finite Q(0) is enough but not needed: heavy short memory, s^-.9, is no door either. A fixed turn of the copies is out too.) Each copy then goes by itself, with trios whose strength may flicker; that looks as dear as the flow (no count made).
*A reading, not forced by the flow:* that copies inside one draw ride independently. A ride alike in all copies drops out for any ties; one shared by groups allows mixing inside a group.
 This needs only E1 and the leading order; E6 isn't used, and the numbers needn't be fixed.

## 3. White ties escape this argument
Fact (ii) fails if phi has no memory at all: Q = 2 theta delta(s) feels no ride, mixed or not. *With a noise of its own for each trio and endless mixed copies* the energies close on themselves: one number theta >= 0 a trio times the trio's present push, the old family (test-field, eddy-damped). That one misses E6 (`judge/push_rival_process_derivation.md`): where a trio's own push is zero its neighbours still push it.
**Withdrawn:** that white ties as such miss E6. *The judge's counterexample:* one copy, all trios sharing **one** white noise, phi_t = xi/sqrt(N_t), gives the exact first correction for equal losses (and on three trios in a row for unequal ones; on a ring of four with unequal losses it misses, .0035 for .0072). It is unmixed and closes on nothing. **Withdrawn too:** that memory beside a white part mixes nothing; related parts can cancel.
*Not worked out:* white ties that are mixed and shared between trios, under E1 and E6 together.

## 4. What is left (known to me; not shown complete)
1. **Real processes that aren't tied copies,** such as swirls moved by noise with a memory of its own. The widest hole (Ingileif; Marit's and Hallveig's pages name it).
2. Ties that know the ride or its strength: read on paths (`push/system-behind/` section 2, Kaneda's step). Ties that know the state.
3. A ride shared by all copies or by groups: large swirls followed, not averaged (form A of `push/followed-swirls/`).
4. Noises shared between trios; unequal or related copies; ties that act on direction or spin, or on several trios at once; E1 or E6 nearly met.
5. Averages without a process behind them that stay possible by their own rule.
*No way round for copies of section 2's kind:* more of them, slower ties, ties that know the losses.

## 5. Choices
Ties blind to direction, spin and which leg carries; V_a independent between copies and steady (a settled law of rides that is the same for all copies would be case 3); E1 read at leading order; settled ties; equal, independently stirred copies; a law that doesn't know the ride's strength. All are limits of a "no", not of a form.

## 6. The round in one table
| | Marit | Ermengild | Hallveig |
|---|---|---|---|
| Form | none | none | none |
| Shown (judged with limits; Ermengild: that section only, the page as first worded was unsound) | finitely many copies of equal energy, fixed ties, whole first correction at all energies, full set of waves: after a turn the copies don't mix | the same for equal, unrelated, finitely many copies at all energies and losses, by sum (X - Y)² = 2n(1 - tau), where foursomes can be rejoined | the same for a trio by itself, on nets of real swirls with free couplings; small nets where strangers do pass, and go wrong one order later |
| Claimed too much, cut by the judge | that E6 and E7 can't both be had from such a process | that the most disordered law doesn't exist | the step to a box with all its waves |

*Reading:* three hands, one wall. But they searched one record, which held the same setting, so they are three hands and not three independent ideas.
*What none of them shows:* that no equation has both ends right. Not covered: closures with no process behind them, and the points of section 4.
**By the rules of the round there is no order among the three:** no form, no demand read.
