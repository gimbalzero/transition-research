# Which trios make the flow part from its sign-scrambled twin? Lines (Solvor, 29 December 2026, asked by Ada)
**Cleared with limits at the second [gate](../../judge/v4_where_runs_gate_2.md); its changes of wording and printing are made, words, thresholds and runs are as it read them. The first [gate](../../judge/v4_where_runs_gate.md) found NOT TESTABLE: the launcher's stop left solvers running and a restart wrote twice, a step said more than its word, and my ring estimate was wrong. Written before any planned run; I have looked at no stress of a part-scrambled run (short timing and launcher tests made some, unread).** Exact draws only, no closure. Screen-grade; no number enters a rule.

**Why.** A pair closure gives one answer for the flow and for its twin, in which each trio of waves gets a random sign. The two differ in stress by 5 to 8% ([many-waves](../many-waves/run/report.md), judged; branch `claude/upbeat-ptolemy-prz23u`). That gap is what no pair closure can see. Would a form that keeps the trios with a streak exact, and is blind to the signs of the rest, give it back? (The run scrambles the rest and solves them exactly. A pair closure of the rest is something else: at 94 waves pairs miss the twin itself by a quarter to a third of the gap. So no step speaks of that.) And do streak trios matter more for it than other trios as strong?

## By hand, before the runs
**An exact split.** The steady stress is a function f of the signs s_t = ±1. Every such function is a sum over sets O of trios, f(s) = sum_O f_O prod_{t in O} s_t. Averaging over the signs of class A removes just the terms whose O meets A. With D(A) = the change of stress when only A is scrambled, and B = all other trios:

    terms with O inside A = D(all) - D(B)       inside B = D(all) - D(A)       in both = D(A) + D(B) - D(all)

Nothing is left over and no smallness is used; one steady state for each choice of signs is assumed.
**Which O count.** Turning the sign of one wave changes the signs of all its trios and no stress. So f_O isn't zero only if O holds each wave an even number of times: closed rings.
**Counted** ([log](logs/where_rings.log.txt)): the smallest closed rings, four trios on six different waves (1058 at 94 waves, 10996 at 192; longer rings and trios with a doubled wave not counted). Share of them *touched* by a class, and held *whole*:

| | streak | others | hub | random | far | near |
|---|---|---|---|---|---|---|
| 94 waves, touched | .30 | .98 | .26 (.20 to .32) | .45 | .73 | .13 |
| held whole | .016 | .70 | .005 | .000 | .006 | .000 |
| 192 waves, touched | .18 | .99 | .16 (.13 to .19) | .31 | .57 | .08 |

What follows:
- "Streak trios carry a third of the gap" would say nothing by itself; a control as strong is needed.
- **RESTORES is close to ruled out by counting, if rings weigh about alike** (they have either sign and may cancel): it needs the 1.6% of rings held whole by streak trios to carry over half the gap. So DOESN'T RESTORE is weak news, and never "streaks don't matter".
- Far and near trios sit differently in the rings. A difference between them would not show that size ratio matters.

**My guess, now, blind:** every ring weighs alike, so each arm's part of the gap is its "touched" row: at size 20 streak .30, others .98, hub .26, random .45, far .73, near .13; at size 40 streak .18, hub .16. Read arm by arm, paired with the whole gap: within its bar or outside. Within means "consistent with counting", no more; bars of about .1 can't part streak from hub. The row uses equal energies and U's draws; the judge's recount with the flow's energies moves it by at most .03.

## Runs (`programs/where/where.py`; `build.py`, `mw.py`, `ex.c` are unchanged copies)
Three-component waves between free-slip planes, the mean shear given, 94 waves (size 20) or 192 (size 40); U unstirred, S stirred, as in `many-waves`. No wall flow, no benchmark row.

| Arm: random signs on | |
|---|---|
| all | every trio |
| streak | trios with a wave constant along the stream (110 of 774; 306 of 3292) |
| others | every other trio. *This is "streak trios exact, the rest scrambled"* |
| hub | all trios of a few other waves drawn at random, as strong together as the streak trios |
| random, far, near | trios drawn at random; with the largest, the smallest ratio of longest to shortest wave number (ties at random); same strength |

Strength: a trio's part of the mean square push if its waves were strangers, from the flow's own averages. Hub sets come within about 13% of the streak class in strength and hold 4 to 5 whole waves against 4; the share is saved. Not matched: rings held whole, and the waves' own energy and stress.
U 20: all seven, 8 draws of signs. S 20: the first four, 8 draws. U 40: streak and hub, 6 draws. Two noise seeds each; time 2000 a seed (1500 at size 40), flow 5000 (6000); burn 100, step .02. The same draw of signs is used in every arm on its class, so arms are compared draw by draw; U and S have different draws, but the same net, so they aren't independent looks. 206 runs, 6.5 to 7.3 core hours (the judge's timing, mine); stops itself at 8. The launcher was cut at a cap, killed outright, started twice and called again: no solver outlives it, no batch is doubled, the result is bit-identical ([log](logs/where_launch_test.log.txt)). Size 40 runs last; if it is missing only its own word is.

## Words (`programs/where/where_read.py`), 95% bars, Student's t over the draws, the flow's error added
**Checks:** the flow's stress and the whole gap agree with the committed ones within 3 errors; energy balance within 1%. At size 40 the whole gap is the committed one, .0612 in ln (used for the printed shares only). One fails at size 20: report only; at size 40: no word there.

**1. Does keeping streak trios exact give the gap back?** U 20 and S 20, D(others): RESTORES if surely between minus and plus half of D(all); DOESN'T RESTORE if surely over .8, which leaves up to a fifth unseen; OVERSHOOTS OR NOT SURE below; PARTLY if surely between; else NO DECISION.
**2. Does scrambling these four (six) waves' trios do more than scrambling those of other waves drawn at random, about as strong?** D(streak) - D(hub), U 20, S 20, U 40: MORE, LESS, or NO DIFFERENCE SEEN, with the bar (about a tenth of the gap; the judge puts the chance to see a true tenth at .64, .42 and .36). MORE may be these waves' own share of the stress or their place on the net, not "streak" as such. **Decides no step.**
**3. Far against near,** U 20: the same words. Each also against random. Reported; decides nothing.

| Outcome, first that fits | Step |
|---|---|
| a run of size 20 missing, a check at size 20 fails | report only |
| RESTORES in both families | go on: derive a form with streak trios exact and the rest blind to signs |
| DOESN'T RESTORE in both | don't derive *that* form: over four fifths of the gap stays. The exact split and word 2 are reported beside it |
| anything else | report only |

Also printed, no word: the three parts of the exact split, and every arm beside its "touched" row.
Made-up outcomes give the expected words and steps ([log](logs/where_cases.log.txt)): with others at .98 "report only" comes by chance in about 4 of 20, with others at .90 in 17 of 20. Classes, energy and signs are checked ([log](logs/where_checks.log.txt)).

## Searched first in our record
"scramble / random signs", "one class of trios", "switch off", "rings". Hits: `switch-off` weighs classes in a wall flow up and down by .7 and 1.3 with *true* signs: how much a class does, not whether its signs matter. `twin-box`: all signs at once. `dropped-term`: the first ring correction to pairs has the wrong sign for this gap at size 4. `rings`: small nets, energies only. None scrambles one class.

## Choices nothing forces
.5 and .8; the gap as ln of the stress, and the stress alone (energy is saved, not read); two shares of one class size (forced by the streak class, but far and near are cut there too); strength as strangers; hub waves never streaks, though their trios may hold one; counting only the smallest rings, all alike; U as the family for word 3 and size 40; sizes; times; the number of draws.
## What it can't say
That streak trios don't matter; that the gap is spread evenly; anything on size ratio from far against near; anything on walls, an answering mean, wide ranges of size (wave numbers 1 to 2 only) or other shear; that a class "causes" the gap; which ring; what a closure of the rings would look like. "Streak" here is a wave constant along the stream with given shear, not a wall streak.
**After the runs** the measured series (`.npz`), the reader's log and the launcher's log are committed; until then progress is saved on this machine only.
