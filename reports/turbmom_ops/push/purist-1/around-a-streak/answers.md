# Ada's two doubts and a question, answered on paper (Vivienne, 1 January 2027; [equations.md](equations.md) is being judged and stays untouched)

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
Exact, net 20, streak held: **.119, .157, .201** at s = .25, .5, .75 (`../braking/page.md`, section 3; errors .003). Lines for it, before any code: *met* if each is within 15% and the ratio .75/.25 is above 1.35. Ordinary pairs in the free flow gave .20 for .28 (viscosity included), a shortage of 30%; I predict the same shortage here and the right ratio.
