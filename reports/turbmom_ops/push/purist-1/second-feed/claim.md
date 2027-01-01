# What feeds the up-and-down motion? (Vivienne, 1 January 2027, paper, unjudged; no number yet, so nothing to run)
**From where:** pairs without a streak take in less than with one ([turned-head/second_step.md](../turned-head/second_step.md)). *After Richlinde's audit: that a streak does more for them than an even shear at the same nu/G isn't shown, so this page may be explaining something that isn't there.* Intake is -<u'v'> S: no up-and-down motion v, no intake.

## Exact
Mean flow U = S y + a(z), a the streak held; v the up-and-down velocity; f = Laplacian of v; a' and a'' slopes in z ([feed.py.txt](feed.py.txt), symbolic, both remainders zero):

    f_t + U f_x = nu Lap f   +   [ 2 a' (w_xy - v_xz) - a'' v_x ]   +   swirls on each other

1. **Without a streak nothing linear feeds f.** Shear only carries it about, viscosity eats it. In a settled flow on shear alone *all* of f is made by swirls acting on each other. (Known: the cross-stream equation of shear-flow stability. Used here for who lives on what.)
2. **A real streak opens a second feed, linear and exact:** it turns spanwise motion w into v.

## The claim (could be wrong)
*Pairs make too little f out of swirls on each other, about equally short with and without a streak. A streak kept real adds its own exact feed, and that is why pairs live with one and die without.*
**Speaks for it:** intake over G .242, .257, .259 in pairs for no, weak and strong streak; loss and handing down hardly move from none to weak.
**Speaks against it, or not at all:** the same numbers were the source of the idea. The second feed could be small, or take f away: by symmetry it vanishes at first order in the streak, and I have no sign at second. And pairs hold v short at s = .25 (.85 of the true <v^2>) but *too strong* at .75 (1.13).

## What is missing before any run
- **A number by hand:** the second feed's share of all f made, at second order in a weak streak, for a crowd with the memory it has. Then lines; then one reading of f's account in flow and pairs at slopes already run.
- What makes pairs short on the first feed. The known suspect is being carried counted as forgetting (T0769, closed: a uniform ride does harm pairs; its size here isn't known).
**On file:** searched four wordings; near are Vivienne-0101-3, -8, -9 (largest waves fed less, cause open), Ada-0101-4, T1068. Nobody split the feeds of v.

## The number by hand (21:50 UTC): the second feed is real, and it does **not** raise the intake
Linear swirls only (none acts on another), exact equations, no flow run: born round at one size (k^2 = 3, like the big swirls of the box), in shear plus a held streak as wide as the box's (b = 1), viscosity .04. With the streak over without it ([feed2.py.txt](feed2.py.txt), [check.txt](check.txt), finest angles):

| shear time | s | f^2 (what the streak feeds) | v^2 | **-`<u'v'>`** | E |
|---|---|---|---|---|---|
| 1 | .25 | 1.06 | 1.005 | **1.00** | 1.003 |
| 2 | .25 | 1.27 | 1.015 | **1.00** | 1.009 |
| 4 | .25 | 1.76 | 1.02 | **1.00** | 1.015 |
| 1 | .75 | 1.54 | 1.04 | **1.00** | 1.03 |
| 2 | .75 | 3.5 | 1.12 | **.99** | 1.08 |
| 4 | .75 | 7.1 | 1.17 | **.95** | 1.14 |

More heights and half the step: same to four digits. Angles move v^2 and -`<u'v'>` by up to 2%, 5% at t = 3 and s = .75. *(A first try with a very wide streak kept too few heights and was wrong; not used.)*

- **Sign: the streak does feed f,** already at weak slope, as s^2 (x 9.4 from .25 to .75 at t = 1).
- **But it feeds the fine heights:** f weighs small swirls by k^4. The motion v itself gains 1 to 2% at s = .25.
- **And the shear's intake gains nothing:** within 1% at s = .25, and it falls at .75. Pairs without a streak take in 6% less than with the weakest one. **This feed can't be the reason.** The second half of the claim ("that is why pairs live with one") has my own sum against it, for linear swirls born round.
- **The assumption that broke:** that more f means more intake. It means finer swirls.

**After the fact, no claim:** -`<u'v'>`/E in the exact flow falls with the streak, .275, .267, .237 at s = 0, .25, .75: .97 and .86 of its value without one. Linear swirls give .99 to .98 and .92 to .84 (t = 2 to 4). Pairs go .242, .250, .230: *up* at first, where flow and linear swirls go down. So the odd one out is pairs' state **without** a streak, the one still dying away. That fits the judge's remark (a steep fall near the edge of dying, no work of the streak) better than my claim.

**What I don't do:** declare it dead (I made it). I put no lines and ask for no run. What is left open and mine to say: the first half, that pairs make too little f out of swirls on each other, has no test yet.
**Choices:** round birth, one size, one birth moment, t up to 4: nothing forces them.
