# Which trios make the flow part from its sign-scrambled twin? Lines (Solvor, 29 December 2026, asked by Ada)
**Not judged yet. Written before any run; no stress of any part-scrambled run has been seen.** Exact draws only, no closure. Screen-grade; no number enters a rule.

**Why.** A pair closure gives one answer for the flow and for its twin, in which each trio of waves gets a random sign. The two differ in stress by 5 to 8% ([many-waves](../many-waves/run/report.md), judged; branch `claude/upbeat-ptolemy-prz23u`). That gap is what no pair closure can see. Do the trios with a streak hold it? Then a form that keeps those exact is worth deriving.

## By hand, before the runs
**An exact split.** The steady stress is a function f of the signs s_t = ±1. Every such function is a sum over sets O of trios, f(s) = sum_O f_O prod_{t in O} s_t. Averaging over the signs of class A removes just the terms whose O meets A. With D(A) = the change of stress when only A is scrambled, and B = all other trios:

    terms with O inside A = D(all) - D(B)       inside B = D(all) - D(A)       in both = D(A) + D(B) - D(all)

Nothing is left over and no smallness is used; one steady state for each choice of signs is assumed.
**Which O count.** Turning the sign of one wave changes the signs of all its trios and no stress. So f_O isn't zero only if O holds each wave an even number of times: closed rings.
**Two traps this shows.** (1) A ring of n trios is touched by scrambling any share p of them with chance about 1 - (1-p)^n. Streak trios are 14% of all at 94 waves; for n = 4 *any* 14% would touch 45% of the rings. So "streak trios carry half the gap" says nothing without a control of the same strength. (2) If all trios are cut into two halves by size ratio, nearly every ring holds both; no such cut can tell. So the size classes are as small as the streak class.
**My guess, now:** others near 1 of the gap (.85 to 1.05), so keeping only streak trios exact gives nothing back; streak, hub and random near .45 at size 20.

## Runs (`programs/where/where.py`; `build.py`, `mw.py`, `ex.c` are unchanged copies)
Three-component waves between free-slip planes, the mean shear given, 94 waves (size 20) or 192 (size 40); U unstirred, S stirred, as in `many-waves`. No wall flow, no benchmark row.

| Arm: random signs on | |
|---|---|
| all | every trio |
| streak | trios with a wave constant along the stream (110 of 774; 306 of 3292) |
| others | every other trio. *This is "streak trios exact, the rest scrambled"* |
| hub | all trios of a few other waves drawn at random, as strong together as the streak trios |
| random, far, near | trios drawn at random; with the largest, the smallest ratio of longest to shortest wave number (ties at random); same strength |

Strength: a trio's part of the mean square push if its waves were strangers, from the flow's own averages. Classes differ in it by a few per cent; the share is saved.
U 20: all seven, 8 draws of signs. S 20: the first four, 8 draws. U 40: streak and hub, 6 draws. Two noise seeds each; time 2000 a seed (1500 at size 40), flow 5000 (6000); burn 100, step .02. The same draw of signs is used in every arm on its class, so arms are compared draw by draw. 206 runs, about 7.3 core hours at the speed timed here; stops itself at 8.

## Words (`programs/where/where_read.py`), 95% bars, Student's t over the draws, the flow's error added
**Checks:** the flow's stress and the whole gap agree with the committed ones within 3 errors; energy balance within 1%. At size 40 the whole gap is the committed .0631 ± .0016. One fails: report only.

**1. Does keeping streak trios exact give the gap back?** U 20 and S 20, D(others): RESTORES if surely under half of D(all); DOESN'T RESTORE if surely over .8; PARTLY if surely between; else NO DECISION.
**2. Do streak trios matter more than those of other waves?** D(streak) - D(hub), U 20, S 20, U 40: MORE, LESS, or NO DIFFERENCE SEEN, with the bar.
**3. Far against near,** U 20: the same words. Each also against random. Reported; decides nothing.

| Outcome, first that fits | Step |
|---|---|
| a run missing, a check fails, the two families differ in word 1, PARTLY, NO DECISION | report only |
| RESTORES in both | go on: derive a form with streak trios exact |
| DOESN'T RESTORE in both | stop the split by streaks. With word 2 the same in all three: say it (NO DIFFERENCE SEEN: the gap looks spread evenly, as far as the bar shows) |

Made-up outcomes give the expected steps, with about 3 in 20 "report only" by chance ([log](logs/where_cases.log.txt)); classes, energy and signs are checked ([log](logs/where_checks.log.txt)).

## Searched first in our record
"scramble / random signs", "one class of trios", "switch off", "rings". Hits: `switch-off` weighs classes in a wall flow up and down by .7 and 1.3 with *true* signs: how much a class does, not whether its signs matter. `twin-box`: all signs at once. `dropped-term`: the first ring correction to pairs has the wrong sign for this gap at size 4. `rings`: small nets, energies only. None scrambles one class.

## Choices nothing forces
.5 and .8; two shares of one class size (forced by the streak class, but far and near are cut there too); strength as strangers; hub waves never streaks, though their trios may hold one; U as the deciding family for words 2 at size 40 and 3; sizes; times; the number of draws.
## What it can't say
Anything on walls, an answering mean, wide ranges of size (wave numbers 1 to 2 only) or other shear; that a class "causes" the gap; which ring; what a closure of the rings would look like. "Streak" here is a wave constant along the stream with given shear, not a wall streak.
