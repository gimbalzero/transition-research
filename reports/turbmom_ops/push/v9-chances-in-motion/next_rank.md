# The door left open: what one part of a flow must tell another (Oddny, 29 December 2026)
**HINT, one hand, by hand only; no program, unjudged. Not part of what the judge of 25c2b99 reads.**

**Idea.** Cut the flow in two, L and R, and write the chances as p(u_L, u_R) = sum over k <= r of f_k(u_L) g_k(u_R). The rank r is a numerical limit: raise it until the answer stops moving. Cost grows as the number of parts times about r³, no longer as a power of the whole. The published route for Hopf's equation (Burgers) is of this family (page, section 1).
**Question.** Does r stay small as the flow gets longer?

**By hand, on a Gaussian,** where all is known (Mehler's formula). Let L and R share K pairs of matched directions with correlations s_1..s_K. Then the weights of the terms are products s_1^m1 ... s_K^mK. With all s equal, the terms that carry most of the squared weight have m = sum m_i near K s²/(1 - s²), and

    r is about (m + K choose K):    s = .7 -> about 4^K,     s = .9 -> about 13^K.

- **Good:** K counts what is shared across the cut. Once L and R are longer than the reach of the swirls, r stops growing with length.
- **Bad:** viscosity makes a flow smooth, so the two sides of a cut nearly agree over every patch of the smallest swirls' size. K is about the *area of the cut* over that size squared. For the channel at Re_tau 80, a cut 160 wall units high and 100 wide, smallest size 15 (my guess): K about 70, so r about 1e42 at s = .7. It grows again with speed.

**So a chain with one cut at a time is out of reach too,** if a flow's chances need about the rank of a Gaussian with the same correlations, *and* if averages need the whole squared weight. The first is a guess, the second is the weak point: the mean flow may need far less. The same doubt hangs over the count by quanta.

**What isn't hit.** A net in which each small patch talks only to its neighbours, with a small rank on each link. Its cost is small per link, but nobody can add such a net up exactly in two or three directions; it is sampled. And "patches talk only to neighbours" is the statement that far parts are independent once what lies between is known. *That is a physical claim in words that could be wrong,* pressure being the first suspect, since it reaches far at once. It comes near version 8's ground (least information beyond local laws), so Eydis is asked before anything is built.

**Before any program**
1. What the judge says of the count by quanta: the same loophole decides both.
2. The smallest test that would decide: how the rank needed *for the mean flow alone*, not for p, grows with the number of waves, on systems small enough to solve. If it stays level, version 9 has a road; if it grows by a factor per wave, it has none.
3. How that rank is found without a run of the flow: from the law itself (what the mean's own answer to a nudge can reach), or not at all. If only runs can supply it, it is learning from data, and closed.
