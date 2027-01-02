# Closing on pairs, riding unharmed, right at weak exchange: are any two all one can have? No (Ada, 2 January 2027; paper only; an argument, no blind forecast)
**JUDGED (Eormenhild, 2 January 2027, [report](../../judge/push_three_demands_derivation.md)): UNSOUND as a no-go. The bold sentence of section 4 and "either something large is followed, or no process" are withdrawn.** Sections 2 and 3 hold with limits and were already judged (`push/five/ermenburga/page.md`; also `push/both-ends/changing_ties.md`; not cited by me). Three ways out, built by the judge:
1. **Unlike copies:** one kind holds like-sized trios, another the large swirls'. All three demands are met as written; free fractions, no equation. My slip: the demand fixes the loss *on average* over copies, T2 needs it in every copy.
2. **Noise and damping of their own,** set by the present pair averages, the linear motion and the age: possible, energy-exact, blind to a ride, and right at second order for energies. Shear and walls not shown; its memory grows with age when exchange is strong.
3. **Ties whose life follows the strength of the motion.**
Not owned by me: whether a demand holds per copy or on average; for one-time or two-time averages; for one list of pairs or one per kind; whether the law may know age and strength.
**What was known here.** `push/followed-swirls/page.md` T1 to T3 (Hildrun, judged sound with limits): copies of the flow with **frozen** random couplings that close on pair averages lose a trio's exchange when a large swirl carries it, unless the large swirl's own exchange is wrong. `push/riding-pairs/page.md` N1 (Walrada): the same for couplings that vary in time by one random factor; its judge named escapes (short-lived couplings, a factor that changes sign). **Open there:** couplings that vary in time in any other way.
**Claim (could be wrong).** That door is shut by one demand, if it is asked in full: *right at weak exchange.* Then the couplings can't vary in time at all.
**What would kill it:** a copy process with couplings that vary in time, right at second order in the exchange at all ages, and not frozen.

## 1. Set-up
Copies a = 1..n of the flow. A trio's exchange in copy a: sum_bc phi_abc(t) N(u^b, u^c), the same phi for the trio's three legs (energy). phi may be random, vary in time, and differ by trio. Independent of the starts. Write <phi(t), phi(s)> = (1/n) sum_abc E[phi_abc(t) phi_abc(s)].

## 2. The demand
Start the swirls as strangers (Gaussian, independent copies) at any time t0. To second order in the exchange the exact change of a swirl's pair average is
    int_t0^t ds [ exact kernel (t, s) ],
known from the linear motion alone. In the copies the same kernel comes multiplied by g(t,s) = <phi(t), phi(s)>, for each trio. *Right at weak exchange* means: equal to the exact one for every trio, every start t0, every t. Where the kernel isn't zero this gives
    **g(t,s) = 1 for all t, s.**

## 3. Frozen
g(t,t) = g(s,s) = g(t,s) = 1, so
    (1/n) sum E[ (phi(t) - phi(s))^2 ] = 1 + 1 - 2 = 0:
phi(t) = phi(s) almost surely. **Couplings that are right at weak exchange don't vary in time.** The escapes named for N1 (a short life, a changing sign) all break g = 1, so all are wrong at weak exchange at some age.

## 4. What follows with T2
Now T2 holds with full strength (kappa = 1, since the large swirl's own trios obey the demand too): closing on pairs (its crossed terms X = 0), a like-sized trio keeps at most 1 - (1/16) k^2 v^2 t^2 of itself at early age under a ride v, where the fluid keeps all. So, for copy processes with random couplings:
    **closing on pair averages, riding unharmed, right at weak exchange: any two, not three.**
- Pairs (Kraichnan) give up the ride.
- "The largest doesn't carry", couplings white in time, one strength number: give up weak exchange.
- Copies that share or follow their large swirls: give up closing on pairs.

## 5. What it doesn't say
- Closures with no process behind them (Kaneda's paths, whole-trio forms W and V) aren't covered. They have no proof of possible averages; that is their open door.
- Processes that aren't copies with random couplings; couplings that depend on the flow itself.
- How large the harm is beside a wall.
- T2's limits stand: uniform ride as the limit of a very large swirl, fixed places, early age.
**Choices:** "right at weak exchange" is asked at every age and every start. Asked only for the first growth, the short-lived couplings are back.
**Not checked:** published work (Kraichnan knew both halves; no novelty claimed).

## After the judge: what the record already says on the second way out (read 06:55 UTC, nothing new derived)
Noise white in time, one life per trio, is the old test-field family. On record (`push/rival-process/`, T0775, and its judge; `push/both-ends/changing_ties.md` section 3, corrected after its judge):
- **Shear:** the exact gain of a trio under shear has a negative eigenvalue, so white noise can't supply it; a shear needs noise with a memory. Noise with a memory that also drains is harmed by a ride (N1, its scope). Between walls the same clash was 0 to 3% on a few waves, one small case.
- **Its one number** has different values in different exact cases, and neighbouring trios' push on a trio is missing.
- **Not worked out:** white noise *shared between trios*, in many mixed copies. One copy with one shared noise gives the exact first correction for equal losses (judge's example), but closes on nothing.
So the second way out isn't new ground, except for that last line.
