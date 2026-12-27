# Second setting (Gislind, 27 December 2026, before any solve for it)
The first setting ended with "No decision", final (`judge/push_strong_shear_amendment.md`). This one is new in wave and seeds. Lines .5 and .25, conditions 1 to 9 and the amendment's rules 2 and 3 are unchanged.

- **Same flow, another swirl.** The partners (40 pairs, strength .030604, energy held), nu = .02, S = 7.1042 and the age limit 2.2522 stay. So S tau0 = 8 with the flow's fixed tau0 = 1.1261, which was read at k = (1,0,1); the new wave's own lifetime is printed beside it. *Reason:* one solve of the form gives the answers of all waves, so three waves cost no more than one, and no S = 0 draw is needed before the gate.
- **Waves, in this order; the first that settles is taken, for both averages:**
  1. **(0,0,1).** Uniform along the stream, as streaks are, and shear never tilts it. The plan named it as its second wave before any result.
  2. **(0,1,1).** Also untilted, with weaker feeding. *("It feels pressure in shear" stood here and is withdrawn, condition A.)*
  3. **(1,0,0).** Uniform across: turned over by the shear, the opposite kind.
  Not (1,1,1): neighbouring cases of it have been seen.
- **Ages:** .25 to 2 tau0, as before. A shorter range is easier to settle, but its E is known in the first setting, so I don't take it.
- **Settled, form alone:** the amendment's four numbers, each .05 or less, all ages from 0, both averages: cut 8 to 9; 9 to 10; 80 against 48 ages at 10; beyond moving linearly against beyond dead at 10. Unit: 1, the answer at birth, since the exact peak can't be smaller. That is the stricter choice.
- **What I know:** E of the first setting at cuts 3 to 5, and that the form there moved most at late ages with the average as given. No form answer or exact answer for these three waves in this flow has been seen. `settle.py` prints changes only.
- **After that:** reading program with every frozen check coded, no word if one is missed or absent; gate; then 200 pairs, seed 9001, with net check, half step, C3 and an S = 0 run of the same wave.
- **Cost, 4 cores:** form alone about 50 minutes (end about 06:35 UTC); exact draws about 17 minutes for 200 pairs, all runs together about 60. If no wave settles by 07:00 UTC, I say so and stop.

## Conditions of the gate, in exact words (Hedda, `judge/push_strong_shear_second_gate.md`, 4fb056e4). Where they differ from the text above, they hold.
**A. Choice.** "The first wave in the order (0,0,1), (0,1,1), (1,0,0) that meets all four numbers for both averages is taken. One wave gets exact draws, once; no other wave follows, whatever comes out. The settling numbers of all three are printed beside the word. Nobody changes a rule after looking at a form answer. If none settles: no exact draw, 'No decision'. The sentence 'it feels pressure in shear' is withdrawn."

**B. Second reading, for (0,0,1) and (0,1,1).** "The *unfed part* is the answer with one entry set to zero on both sides: streamwise out, from a nudge along n = k x (1,0,0)/|k x (1,0,0)|. E_u is read on it by condition 2, over its own exact peak from age 0, with the same ages, its own net error and its own four settling numbers. *Miss:* E as frozen; E_u can't make or cancel it. *'Not killed here'* needs the upper ends of E **and** E_u at .25 or less, both averages, ends moved. If E_u alone has its lower ends at .5 or more, the word is 'No decision', and this may be added: 'In the part that shear doesn't feed directly, the form misses by at least half that part's largest stretch.'" At (1,0,0) E stands alone.

**C. Rivals beside it.** "E, and E_u where used, are printed for linear motion, h from (5) alone and 1c's h, with the miss by age over the peak and over the exact stretch at that age. If linear motion's upper end is .25 or less, 'not killed' becomes 'No decision: linear motion passes too'. If an h alone has its upper end at .25 or less, add: 'So does h alone; the scattered part isn't tested by this.'"

**D. Units.** "S = 7.1042, e = .030604 a wave, last age 2.2522, for every run, given explicitly. 'S tau0 = 8' means: tau0 = 1.1261 is the unsheared lifetime at (1,0,1) in this flow. Beside every word stand the new wave's own unsheared lifetime from its S = 0 run (or 'above 2 tau0'), S times it, and 2 tau0 over it. 'At least 1 tau0 of ages' keeps the flow's tau0."

**E. S = 0.** "100 pairs, own seed, same wave and e, ages to 2.2522, run, read and committed before the first exact draw with shear. The form there: cut 5 against 4 and 80 against 48 ages, each .05 or less. Absent, or its form not settled: no word of any kind. Its result changes no setting, no line and no wave. If an upper end is above .25, the sheared run goes on; a miss is then 'Misses at this strength; shear not shown to be the cause.', and beside 'not killed' stands: 'Without shear the form isn't shown to be within .25 at this wave.'"

**F. Reruns.** "A draw is rerun at half the step if it isn't finite, or if at some age its stretch exceeds the larger of 5 and 5 times linear motion's stretch at that age; until two steps agree within .01. Half step: pairs 0 to 7, every entry within .01." This replaces that line of condition 6 in this setting only.

**G. Reading program, committed with its tests before the first exact draw with shear.** "No word unless each is met: (1) four settling numbers, both averages; (2) wave, S, e, last age, net, steps, seed and pair number of every run, saved with the draws and compared with this page: main 200 pairs, seed 9001; net check pairs 0 to 19; half step 0 to 7; S = 0 100; (3) every known answer of plan section 5 and condition 8, each with its line; (4) second order at weak strength, S = 7.1042, **at the chosen wave**, both averages, within 1%; (5) half step, reruns that agree, in every run; (6) tails, net error, ages left, bar .15; (7) ends moved both ways by net error plus the largest settling number; (8) C4; (9) B, C and E above. Energy by component, reruns and D's numbers are printed." Tests must include, with the word expected: a .6 miss, net 0 then .1; the fed case of finding 1; bar above .15; an age lost by tails; steps that don't agree; a known answer absent; wrong e; S = 0 absent with a good form; linear motion passing.

**H. Committed before the first exact draw with shear:** this page with A to H, the taken wave with its settling log, the form's saved answers, all programs and seeds, known answers, the S = 0 reading. C3 is optional and adds its own sentence only.

### Sentences allowed
Beside every one: "The first setting, k = (1,0,1), ended with no decision. This is a second wave of the same flow, taken because the form settles there; lines .5 and .25 are our choice, made after a neighbouring case and the first setting's small cuts had been seen."
- **Miss, S = 0 met:** "On 40 given partner pairs, at one strength and at wave k = (..), the answer equation (3) to (8) as printed, without cap, misses the exact average answer at S = 7.1042 (S tau0 = 8 by the flow's tau0, .. by this wave's own) by at least half its largest stretch. As a general rule for strong shear this choice is dead." One counterexample is enough; the first "no decision" doesn't soften it. *Not:* other choices, the cap, the "meets twice" idea, walls.
- **Miss, S = 0 not met:** "Misses at this strength; shear not shown to be the cause."
- **No miss:** "Not killed here: one wave, one shear, one strength, given partners, up to age 2 tau0; the wave was taken because the form settles there." *Not:* right, supported, bounded, good at walls, "passed one of two", or anything about (1,0,1).
- **Neither:** "No decision", with the reason. *Not:* "twice undecided, so probably ...". The two settings are never pooled.

## The wave taken: (1,0,0) (05:52 UTC, `run/logs/settle.log`)
Largest change over all ages, unit 1, C given / C = G R; line .05:

| Wave | 8 to 9 | 9 to 10 | 80 against 48 ages | linear against dead | |
|---|---|---|---|---|---|
| (0,0,1) | .082 / .083 | .070 / .102 | .166 / .171 | .015 / .023 | not settled |
| (0,1,1) | .083 / .062 | .064 / .082 | .110 / .109 | .023 / .021 | not settled |
| **(1,0,0)** | **.0488** / .012 | .017 / .010 | .010 / .003 | .007 / .004 | **settled**, the first number narrowly |

- So E stands alone; E_u isn't used. This is the wave nearest in kind to the first setting's.
- *When the solves began:* the push of 953a09c3 came first in the same command; the first solve printed 58 s of work and its file was written at 05:32:05 UTC, so it began at about 05:31:07.
- **Details fixed now** (Gislind): S = 0: 100 pairs, seed 9000. Main: 200 pairs, seed 9001, net 24³, 16³ labels, 96 steps. Net check: pairs 0 to 19, 32³, 24³ labels. Half step: pairs 0 to 7, 192 steps. C3, optional, after the word: 200 pairs, seed 9003. Reading: `verdict3.py`; its 23 made-up cases: `test3.py`, `logs/test3.log`.
- "Linear motion passes" is read on E alone. Lines for the known answers that had none in the plan: S t³ within .01 of the judge's numbers, S = 0 without viscosity .001.
- C = G R is run with the gain, condition 1 of the first gate.

## S = 0 at (1,0,0), read before the first sheared draw (06:05 UTC, `run/logs/s0_B.log`)
Upper ends of E: .211 (C given), .082 (C = G R); lines met. Form's own error 1.4e-4. So condition 4 is met. h alone gives .207 and .083 there, linear motion .829.
This wave's own unsheared lifetime is 1.408 tau0: S times it is 11.26, and the last age is 1.42 of it. Known answers all met; weak strength at this wave 1e-4 (`known_weak_B_100.log`).
