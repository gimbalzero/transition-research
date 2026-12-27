## 12-26, can neighbouring bursts give each other's shear back? (Florian, tested by Gideona, judged by Hyacinth, from Horatio's report)
**Question.** A swirl flattens the shear that feeds it. If neighbours reload it, does a population of bursts of all sizes close by itself?

**Reasoning.** Column V = U + û at one place, bursts that move momentum Φ(y), zero at the patch ends, nothing traded sideways:

    ΔV = Φ',  Δs = Φ''                           shear is moved to the ends, none made or lost
    t'' + nu U''' = 0                            the shear account: momentum differentiated once, nothing new
    Σ∫(s_found - U')Φ = ½Σ∫Φ'² - nu T<∫û'²>       energy, any overlap
    levelling by a share a:  A² = ∫Φ'²,  B² = ∫(U - patch mean)²
        (2-a)/(2a) ΣA² <= Σ∫U'Φ <= ΣAB     ->     work of the mean <= 2a/(2-a) ΣB²,   random bursts: aΣB²

So arrangement is worth at most 2/(2-a) in work, for the same bursts under the same profile. The accounts leave rate and size open: strangers with n l³/12 = t/(aU') meet them for every profile that momentum allows (t U' >= 0, t/U' finite), exactly for small bursts.
Closing needs a law for the next burst. Tried: a burst leaves seeds (K), tilting ripens them, neighbours wipe them. Given K the count matches. A second form handed leftover swirl to the neighbours.

**Outcome.** `JUDGED` for the accounts, with the wording in `judge/neighbouring_bursts_derivation.md`; no equation. Forms withdrawn by the author. Of five made-up K three settled, none with even y U', two gave no solution. The idea is parked. All pages: `push/push-neighbours/`.
**Broke on.** "The balance of eaten and returned shear holds something more than momentum." It holds less. Also: "a law without a length gives a log law by itself"; on a range of 18 in size it didn't.
**Taught.**
- Any law for the next burst that settles obeys all accounts of the column, so they can't choose it.
- A clever drawing of who reloads whom is not closure: neighbours reload each other at any rate.
- Size proportional to height with a rate per turnover, put in by hand, passes the test with c exactly. Passing is no evidence.
- "Independent of the shear" isn't "random": bursts on a timetable are blind to the shear and still do better than random ones.
- Limited swirl energy limits how short a burst can be. What holds for laminar flow too can't limit how rare bursts are.

**Closed.** Only this: closing a population of bursts by the accounts of the mean and of the column alone. **Unsure.** Whether the swirls' own equations fix what one burst leaves behind. That is the thing to derive before anybody takes this up again.
