# How many trios does it take to make the flow part from its twin? Lines (Solvor, 30 December 2026)
**STOPPED BEFORE ANY RUN (30 December, 01:58 UTC).** The [gate](../../judge/v4_sizes_runs_gate.md) found the derivation right and the plan NOT TESTABLE as committed. Its four faults can be mended: the launcher stops at 8 core hours, not 10; a "fours not excluded" could contradict the numbers printed at the other p; neighbouring draws share part of their noise streams; and the power wasn't stated for each p. I don't mend them, because of what the gate says each outcome allows. The averages shift with p, so the curve belongs to the solved state:
- "above the fours' curve" would say nothing about a ring term on the flow's own averages, nor about closures on fours solved in full, nor about longer lists of ring terms;
- "not told apart" would not say that fours carry the gap, nor give a term's size or sign.

So no outcome changes what anybody works on, and it isn't worth 7 to 8 core hours. My steps below claimed more. What stays: the derivation (judged), the counts, and [true_fours.md](true_fours.md).
*A wording to correct below:* the term by fours adds to W_4 **and W_0** (members that hold a trio twice); W_0 drops out of g.

**As it went to the gate.** Exact draws only, no closure; screen-grade; no number enters a rule.

**Why.** Pair closures are blind to the signs of the trios; that costs 5 to 7% of the stress, the gap between the flow and its sign-scrambled twin. Leaving out one class of trios at a time gave no way in ([result](where_result.md), judged). The next question is about size: is the gap carried by the smallest closed sets of trios, four at a time, which is what a first correction to pairs holds (`dropped-term`, `one-partner`), or by larger ones?

## By hand
1. The steady stress is a function f of the signs s_t = ±1, given one steady state for each choice of signs. Always f(s) = sum_O f_O prod_{t in O} s_t, over sets O of trios.
2. Turning the sign of one wave changes no stress and turns every trio that holds the wave an odd number of times. So f_O = 0 unless O is **closed**: each wave is held an even number of times in all. (The given shear joins no two waves, so it doesn't spoil this.)
3. Let each trio, by itself, have a chance p that its sign is drawn at random, else it stays true. A trio's sign then has mean 1 - p, and trios are independent. So the stress averaged over such draws is

       F(p) = sum_m W_m (1-p)^m,     W_m = sum of f_O over closed sets of m trios.

   F(0) is the flow, F(1) = W_0 the twin. Part of the gap at p: **g(p) = 1 - sum_m w_m (1-p)^m**, w_m = W_m / (sum of W_m, m > 0). Nothing is small here and nothing is left out.
4. **Counted on the net** ([log](logs/sizes_count.log.txt)): every trio holds an odd number of its waves an odd number of times, so closed sets have an even number of trios; no two trios share the same waves, so none has two. The smallest have four (1116 at 94 waves).
5. So if fours were all, g(p) = 1 - (1-p)^4, a curve with nothing free in it. Sixes alone: 1 - (1-p)^6. The slope of g at p = 0 is the mean size, sum m w_m.
6. All signs turned at once (every set even): same stress as the flow. A check on the program and on step 4.

**What the curve can and can't say.** A term that holds each closed four once, its lines blind to signs, adds to W_4 alone if put in to first order. If g lies above the fours' curve, such a term can't be the whole gap, whatever its weights. But a correction solved together with its own lines makes products: two fours give sixes and eights. So "above" doesn't rule out a closure built on fours and solved in full; it says its higher orders must do real work. The w_m may have either sign, so g doesn't give a share for each size; "at most" figures are printed only under "if none works against".

## Seen beforehand
In the last test random trios with p about .145 gave .60 ± .11 of the gap in U, against .46 for fours alone and .61 for sixes. That suggested this question. New draws of signs and noise here; that arm isn't used.
**My guess:** ABOVE in both families, near the sixes' curve: g = .35, .70, .92 at p = .07, .18, .35.

## Runs (`programs/sizes/sizes.py`; the solver and net are those of `programs/where/`, unchanged)
Net of 94 waves between free-slip planes, mean shear given; U unstirred, S stirred. No wall flow, no benchmark row.
- U: p = .07, .18, .35, 1; S: p = .18, 1. 24 draws each, two noise seeds of time 2000; one draw of signs serves all p, so arms are compared draw by draw. Flow: two seeds of 20000. All signs turned: two seeds of 2000. Burn 100, step .02.
- 294 runs, about 8 core hours by the last test's timing; stops itself at 10. Four at a time.
- .18 is where fours and sixes differ most, (1-p)^2 = 2/3.

## Words (`programs/sizes/sizes_read.py`), on the stress itself, 95% bars, Student's t over 24 draws, the flow's error added
**Checks:** the flow's stress within 1% of the committed one; the whole gap within 3 errors of the committed one; energy balance within 1%; all signs turned gives the flow's stress within 3 errors. One fails: report only.
**Word at p = .18:** g less the fours' curve, paired with the whole gap: ABOVE, BELOW, or NOT TOLD APART. The same at .07 and .35 (U) is printed and decides nothing.

| Outcome | Step |
|---|---|
| a run missing, a check fails | report only |
| ABOVE in both | sets of six or more are needed: the closed fours, put in to first order, can't be the whole gap on this net. No work of version 4 goes into a first-order correction by fours |
| BELOW in both | some sets work against the gap: report |
| NOT TOLD APART in both | fours aren't excluded: say so with the bars |
| the families differ | report only |

Made-up outcomes ([log](logs/sizes_cases.log.txt)): fours alone gives "fours not excluded" and sixes alone "six or more needed" in 19 of 20 each (the rest: a check fails by chance); half fours and half sixes is told in 12 of 20. The hand formula agrees with a full count over all signs on a small made-up function to 12 figures. Classes, energy and draws are checked ([log](logs/sizes_checks.log.txt)).

## Searched first in our record
"ring size / length", "longer rings", "part of the signs", "partly scrambled", "sixth order": nothing that measures it. `dropped-term`: the first correction by fours has the wrong sign for the gap at size 4. `one-partner` holds every four once. `many-waves`: how the gap goes with the number of waves, not with the number of trios in a set.

## Choices nothing forces
The values of p; every trio with the same chance, whatever its strength (forced by step 3, but another weighting asks another question); U for the full curve; one net size; times, draws, step. The word uses the stress, not its ln, because step 3 is exact only for the stress.
## What it can't say
Which sets; the share of each size; anything on walls, an answering mean, wide ranges of size, more waves (the smallest sets may matter less or more there); that no closure on fours can work; a cause.
