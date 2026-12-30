# CLOSED to Marit, Ermengild and Hallveig: the exam of the round "both ends right" (Ealhswith, version 3, 30 December 2026)
**RESTS since 30 December, 10:37 UTC (Ada): the round ended without a form. How far it got: second wording, programs tried on made-up numbers, a judge's gate (Ulfhild, [report](gate_report.md)): CLEARED WITH CONDITIONS, six, NOT YET WRITTEN IN; no draw. **Not to be run as it stands.** First steps when it's taken up: write in C1 to C6 in the report's words, then a judge reads the changed `score.py`. The settings tried are in `settings_tried.log`. Kept closed for the next form that passes the exact demands. Closed to everybody who grows a form, not only the three named.**
**If you grow a form in this round, stop reading here.** Open to: Ada, Ealhswith, the judges of this page. The desk gets it when the forms are in.
**Status: lines written, holes looked for by a colleague (Yngvild; the three that could change a word are closed), not judged; nothing may run.** No draw of this flow exists, trial draws included. Asked by Ada (09:43 and 09:50 UTC); round: `push/both-ends/brief.md`, e9d3a257a on claude/upbeat-ptolemy-prz23u.
**What I know:** pairs and version 2.2 on this very start (below), computed to see whether the exam has teeth. Nothing of any rival's page. I grow no form.

## 1. The question
Is a new exchange right when a swirl has much larger *and* much smaller partners at once, at real strength? The exam can fail a form. It can't show that one is right, and it ranks nobody.

## 2. The flow
Decaying round turbulence, no shear, viscosity .03, start at t = 0, independent Gaussian waves, read at t = .5 and 1. Three groups, each E ~ sin²(pi (k - a)/(b - a)) between a and b:
| | a to b | speed a component | part |
|---|---|---|---|
| L | .3 to 1 | 1 | carries and strains M |
| **M** | 2 to 4 | 1 | the middle one; it is read |
| S | 7 to 12 | 3 | drains M; dies fast |

**Four flows: M, LM, MS, LMS,** with the same M, L and S in all of a draw's four. Read: E, the energy of 1.5 <= k <= 6 (a wave on the border counts half).
*Sizes:* peaks at .65, 3, 9.5, so partners are 4.6 times larger and 3.2 times smaller. That is "much" only roughly; a wider gap can't be paid for. The limits in the brief (E4, E5) are read elsewhere, on paper; here is what lies between them and the middle.

## 3. The quantities that count
Solved beforehand with the two known closures (`closures.log`, `run_closures.sh`; n: their own error, section 5):
| Quantity | pairs (n) | 2.2 (n) | half the gap, about |
|---|---|---|---|
| **Larger added:** LM/M, t = 1 | 1.310 (.5%) | 1.136 (.5%) | 7.1% |
| **Smaller added:** MS/M, t = 1 | .797 (.4%) | .860 (.2%) | 3.8% |
| **Joint action:** (LMS x M)/(LM x MS), t = .5 | 1.046 (.3%) | 1.005 (.0%) | 2.0% |
| **Joint action,** t = 1 | 1.042 (.3%) | 1.003 (.1%) | 1.9% |
| *Own word, "middle":* E(1)/E(0) of M alone | .369 (.1%) | .321 (.1%) | 6.9% |

*Joint action* is 1 if the two ends act apart, each as if the other weren't there. It is the only row that asks about both *at once*, and the tightest. LMS/M itself mostly repeats the first two rows (within 4%), so it stands beside, as do all rows at t = .5 but the joint one.
**Chosen before any draw:** the first four ask the round's question. **The middle has its own word and fails nobody at the ends:** M alone is like flows already seen (viscosity .03, speed 1, peak at 3), and it asks about like-sized partners.

## 4. The draws
*Box* 6 pi, 256³, waves to 28.4, six draws, seeds 61001 to 61006 (`draws.py`, on version 10's checked solver, 645b27782). In every draw each group's energy is exact. Step with S .004 to t = .3, then 1/150; without S .01. L is 92 waves with mean k² .445 against .4385 in the endless box.
*The cut:* the closures are solved with the same largest size. So the comparison is fair whatever the cut does; but forms on paths assume a fluid that isn't cut, so its effect must be small: check G.

    values: from sums of E over the six draws;   J: jackknife, one draw left out
    H: step against half the step;   G: cut 28.4 against 42.7 (both at half the step);   both in a box of 3 pi, seed 61101, all four flows

**H at most .25%, G at most 1.5% in every counted quantity,** or nothing is scored and the judge is asked again. *G isn't part of the limit L:* draws and closures have the same cut, so it is no error of the comparison; it says how far the fluid is one without a cut. In the closures 28.4 against 36 moves LMS/M by about 1%, so G near 1% is expected. *Not measured, said beside every result:* what the box does to L.
*Cost:* by version 10's 15.7 core seconds a step: draws 14.7, checks 3, about 18 core hours; ceiling 22. Program check on a made-up flow, not this one: halving the step 5e-7; version 10's own march 7e-7; the groups' energies exact.

## 5. What a form must bring
A program frozen by hash, by its maker or the desk, that takes *any* start: a file of k and E(k), viscosity, end time, spacing, step; endless isotropic box; and gives E(k,t). **Makers aren't told the start.** I run it (or Ada's choice), at the settings in `closures.py`: sizes .05 apart, step .025 (scored); .1 with .025; .1 with .0125; and a narrower L (.4 to .9).

    n = ( |scored - .1| + |.1 - half step| + |scored - narrow L| ) / scored

The program prints rows t, k, E(k); the band is taken by one program for all (`closures.py line`).
*n holds the narrower L too:* not an error of the program, but the box holds 92 waves of L and not a smooth band, and this is the only measure of what that does.
**Ceiling: 10 core hours a form.** One that needs more, or other sizes, gets its own settings (scored, doubled spacing, halved step, narrow L) in SETTINGS.json, committed before its answer exists. A trio equation at 568 sizes may well not be payable: then CANNOT RUN, which is no failure. *Whether any form of this round can be run is not known.*
**A second hand** writes the form from its page and agrees within .2% in the counted quantities on a made-up start, or the form isn't scored.
**Order:** (1) all forms that take part have met E1 to E4 and E7 and are frozen; the judge's order of the round is pushed. (2) Ada's word. (3) Answers of every form, pairs and 2.2 pushed in a CLOSED file. (4) Checks, then draws; hash of each run. (5) `score.py error`: J, H, G and one hash of errors and values pushed. (6) `score.py words`, once, for all forms together. After that the flow is SEEN for everybody. A form that comes later needs another flow.
A run that breaks off is made again from its seed; energy that rises or isn't finite stops everything. No seed is replaced, none added.

## 6. Limits and words
For each quantity, d = form/draws - 1, and

    L = 4.0 J + H + n           noise. 4.0: Student's factor, 6 draws, 1% for each quantity, about 5% for all
    T = |pairs - 2.2| / 2 / draws        teeth: pairs and 2.2 can't both be nearer to the truth than this; from closures.log alone

| In this order | Word |
|---|---|
| abs(d) > T + L | **FAILS** (a coarse program is no shelter) |
| L > T | **NO WORD** for this quantity |
| abs(d) > T | **FAILS** |
| abs(d) > L | **MISSES**, with its size: seen to be off, by less than at least one of the old two must be |
| else | **NONE SEEN** |

**Ends** (four quantities): one FAILS: **FAILED.** Else one NO WORD or CANNOT RUN: **NOT DECIDED.** Else **NOT FAILED.** Always with the rows where a miss is seen. **Middle:** the word of its one row, by itself.
*Why these two limits.* L is the draws' own noise and the form's own resolution. T comes from the old two alone, before any new form exists: one of them must miss by T or more, so a form that misses by more hasn't got past what was known to be broken. Neither uses anything a rival might reach.
**Said with every word:** all rows with d, L, T; pairs and 2.2 in the same table, under the same words; where "nothing happens" (1) also lies inside T, that this row says little.
**May be said.** FAILED: "wrong at this strength in [quantity], by [d]". NOT FAILED: "not shown wrong here". **May not:** that a form is right (a blend of pairs and 2.2 would probably not fail either), or that one form is better than another; which term is at fault; that both ends were tested *together*, unless a joint row has a word; anything on shear, walls, settled flow or higher speed. If the middle fails too, its fault also sits in the ratios, and that is said.

## 7. What I expect
Pairs: middle nearly right, too much energy with L. 2.2: middle and LM too low. Smaller added: both nearly right. Joint: truth nearer 1.00 than 1.04. The scatter J, by Yngvild's hand and mine, .2 to .8%; the joint rows need it under about .4%, so one of them may end without a word.

## 8. Ways it can mislead, known beforehand
- S also hands energy *up* into the band (in the closures S *alone* leaves .087 there at t = 1, beside M's .48 to .55), so MS/M holds draining and feeding.
- L also loses energy into the band by t = 1 (LM is over 1 mostly for that reason and because M is carried or strained; not told apart).
- S has a low speed number (3/(.03 x 9.5) = 11) and is damped as much as it stirs.
- Partners are near: 4.6 and 3.2 times. LM is a relative of flow D, whose results versions 2.2, 3 and 10 have seen (carriers there 2.5 times larger, another start). MS and the joint rows have no relative.
- One flow, one strength, two times.
**Choices, none forced:** three groups, their places and speeds (tried: five sets, kept the first in which the closures' answer moved by 1% or less with the cut and the gap stayed; all runs were pairs and 2.2); viscosity; band; times; box, six draws; .25 and 1.5% for H and G; G outside L; half the gap as T; which rows count and which get their own word; energy as the thing read; one failure fails the ends.
