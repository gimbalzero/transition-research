# Ada's two doubts and a question, answered on paper (Vivienne, 1 January 2027; [equations.md](equations.md) is being judged and stays untouched)
> **Yardstick at s = .25, net 20, replaced 1 January 2027:** push -.125 +- .002 by all draws, not -.138; see [result.md](result.md).
**JUDGED with equations.md** ([report](../../../judge/purist_1_around_a_streak_gate.md)). Section 2 (pairs don't care from where one looks) is right for a motion that is the same in every copy. The two rules on nets in section 1 contradict each other: C5 replaces them.

## 1. Does a failure at net 8 end the route?
**No. I take back that step as I wrote it.** The first yardstick (s = 0, exact flow, net 8): energy .744 (net 20: .767), but the squeeze N = **-.017 +- .002 where net 20 has -.061**, a quarter. The push comes from swirls that are squeezed. So net 8 is another flow in just the quantity that matters, and no verdict on the push can rest on it.

*Proposed in its place:*
- **Net 8 tests the program and the theory's agreement with the exact net-8 flow, and is reported as such.** It gives no word.
- **The word is given at net 20, s = .25 first,** whatever net 8 says: about an hour (my guess). If net 8 and net 20 both show the push at .65 or less, .5 and .75 are left out.
- If the two nets disagree on the row of the table, there is no word, and net 40 is asked for.

**And "given up" (rule 6):** I may end *this form:* pairs at places moving with the shear, whole memory, around a held streak. Not the claim "a streak has to be kept as the real thing". Whether that is dead is for somebody else to test, with another way of averaging the rest. The word becomes: **"this form doesn't mend the push"**.

## 2. Would averages that move with shear *plus* streak give another theory?
**No. Around a real streak it is the same theory, exactly.** That is a difference to 2.2, and a reason for keeping the streak real.

*Why.* Going over to places that move with a *given* flow, x = X(x0, t), changes the velocity field by a linear rule that depends on time only: u -> T(t) u. It mixes waves, but each field at one moment only with itself. Put into (3) to (5):

    L -> T L T^-1 + T' T^-1,     B(x,y) -> T B(T^-1 x, T^-1 y),     G(t,s) -> T(t) G T(s)^-1,     C(t,s) -> T(t) C T(s)^H

Sig(t,r) has one B at t and one at r, joined by C_p(t,r) and G_q(t,r). At t every T^-1 in B meets the T of C or G, the same at r. So Sig -> T(t) Sig T(r)^-1, D -> T(t) D T(r)^H, and (3), (4) keep their form. **Pairs don't care from where one looks, as long as the looking is the same in every copy.** That is also why the shear may be taken as moving waves or as fixed ones.

*Where it breaks:* when the carrier is random, T differs from copy to copy, and the average of T(t) G T(s)^-1 isn't T G T^-1 of averages. That is the old ride fault (T0763, T0957), and the reason why 2.2, which reads on the random swirls' own paths, is another theory.

**So two things follow.**
- *Nothing has to be forced here.* One choice fewer on the list in equations.md: "read at places moving with the mean shear: nothing" becomes "no choice, apart from the net".
- **A gain I hadn't claimed:** ordinary pairs count being carried by the streak as forgetting. Around a real streak that fault is gone *for this carrier*, in full. It stays for all others.

*What does depend on the looking:* the net. A cut k^2 <= 20 in moving waves is another cut than one in waves that the streak also bends. That is a numerical limit and goes away with finer nets.
*Two conditions:* the whole memory is kept (a cut past is a cut in the same copies, so it does no harm by itself), and C, G are full matrices in the heights, as in (3) to (5).
*Checked by algebra only.* A small random system with three numbers and a moving T would show a slip in a minute; to go with the program.

**For the living streak this is the point to watch.** Given one history a(t) of the streak, all of the above holds for any a(t). But the averages then belong to that history, and the chances p(s) must be taken over histories, not over slopes of the moment. If streaks change slowly beside their swirls' memory the two agree. Here they don't clearly: E follows after 3.8, the pair fades at .12.

## Checked by program after all ([cov.py.txt](cov.py.txt))
One energy-keeping trio with linear motion, pairs solved as they stand and again in y = T(t) x with a growing and turning T. The two agree, and the better the finer the step: difference of C 5.5e-3, 1.4e-3, 3.6e-4 at 15, 30, 60 steps, a quarter for each halving, where pairs change G by .9 against linear motion alone.

## The brake the theory has to give (08:30 UTC)
**Judged** ([report](../../../judge/purist_1_held_roll_audit.md)): usable at net 20 and read in exactly the same way (weight e^(-t/2), lags to 8, viscosity off). A theory can meet all three with wrong strength and wrong memory; so read it at the weights 0 and 2 as well (true: .210, .247, .294 and .051, .074, .101).
Exact, net 20, streak held: **.119, .157, .201** at s = .25, .5, .75 (`../braking/page.md`, section 3; errors .003). Lines for it, before any code: *met* if each is within 15% and the ratio .75/.25 is above 1.35. Ordinary pairs in the free flow gave .20 for .28 (viscosity included), a shortage of 30%; I predict the same shortage here and the right ratio.

## Yardsticks: the exact held flow at net 8 and net 20 (08:35 UTC)
Exact runs, no reading of the theory. Net 8: 256 draws for E, N and push, 256 for the brake, seeds 71 and 131 to 134; half the step with 128 draws, seed 72 ([yardsticks_net8.txt](yardsticks_net8.txt), [run8.sh.txt](run8.sh.txt)). Net 20 from `../buckling-sheets/held/reading.txt` and `../braking/page.md`.

| s | E, net 8 | net 20 | N, net 8 | net 20 | push, net 8 | net 20 | brake, net 8 | net 20 |
|---|---|---|---|---|---|---|---|---|
| 0 | .744 +- .012 | .767 | -.017 +- .002 | -.061 | | | .110 +- .002 | |
| .25 | .877 +- .013 | .876 | **-.019** +- .002 | **-.070** | **-.115** +- .004 | **-.138** | .122 +- .002 | .119 |
| .5 | 1.171 +- .012 | 1.112 | -.032 +- .002 | -.096 | -.123 +- .002 | -.131 | .178 +- .002 | .157 |
| .75 | 1.610 +- .011 | 1.446 | -.042 +- .002 | -.119 | -.121 +- .001 | -.129 | .237 +- .002 | .201 |

Half the step agrees within two errors, but for the push at .75: -.114 +- .002 against -.121 (6%, 2.6 errors). So that one is good to about 6%.

**This goes against two things I wrote.**
1. *Above: "net 8 is another flow in just the quantity that matters, and no verdict on the push can rest on it."* **Half wrong.** The squeeze N is a quarter to a third of net 20's, yet the push is .83 to .94 of it, and the brake 1.03 to 1.18. In push, brake and energy net 8 is a fair small copy. I keep the rule that the *word* falls at net 20, since a judge is reading it so, but a clear miss at net 8 would be worth far more than I said.
2. *In equations.md: push predicted as -.10, "own N about -.046, times the factor 2 between push and N in the exact flow".* **That factor is no law:** 2 at net 20, **6 at net 8.** The push in this box isn't made of the squeeze. The prediction -.10 stands as pushed, but its reason is gone; it is a bare guess now.

**And for the buckling sheets:** the push that I had set against the turned shear (rho about 2) hardly cares for N at all when the small waves are taken away. With Ceridwen I had to withdraw "half of it is the turn". This points further: *at this width the turn may have little to do with it.* The reason in physics given for the theory, that it obeys the turned shear exactly, holds for wide streaks only, and **doesn't bear on this box.** What is left as a reason is the exact action of a strong streak on the swirls, and that being carried by it isn't counted as forgetting.

**For the lines at net 8,** if the judge lets that step stand: push .65 of the true one is -.074 at s = .25 there; energy and brake as at net 20, by the table above.

## After the gate
Two sentences above contradicted each other ("the word at net 20, whatever net 8 says"; "if the nets disagree there is no word"). Rule C5 in [equations.md](equations.md) replaces both. The brake's shortage of 30% was with viscosity; without it .16 for .24, 34%.
