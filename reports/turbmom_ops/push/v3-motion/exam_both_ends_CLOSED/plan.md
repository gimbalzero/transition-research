# CLOSED to Marit, Ermengild and Hallveig: the exam of the round "both ends right" (Ealhswith, version 3, 30 December 2026)
**If you grow a form in this round, stop reading here.** Open to: Ada, Ealhswith, the judges of this page. The desk gets it when the forms are in.
**Status: lines written; not judged; nothing may run.** No draw of this flow exists, trial draws included. Asked by Ada (09:43 and 09:50 UTC); round: `push/both-ends/brief.md`, e9d3a257a on claude/upbeat-ptolemy-prz23u.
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
| **M alone:** E(1)/E(0) | .369 (.1%) | .321 (.1%) | 6.9% |
| **larger added:** LM/M, t = 1 | 1.310 (.5%) | 1.136 (.5%) | 7.1% |
| **smaller added:** MS/M, t = 1 | .797 (.4%) | .860 (.2%) | 3.8% |
| **both added:** LMS/M, t = .5 | .951 (.5%) | .886 (.5%) | 3.5% |
| **both added:** LMS/M, t = 1 | 1.087 (.6%) | .980 (.8%) | 5.2% |
| *beside:* M; LM/M; MS/M at t = .5 | .660; 1.077; .845 | .650; 1.031; .855 | .8; 2.2; .6% |

**Chosen before any draw by one rule:** the gap between pairs and 2.2 is over 5%. Left out by it, given beside without a word: M, LM and MS at t = .5.

## 4. The draws
*Box* 6 pi, 256³, waves to 28.4, six draws, seeds 61001 to 61006 (`draws.py`, on version 10's checked solver, 645b27782). In every draw each group's energy is exact. Step .005 to t = .3, then .01. L is 92 waves with mean k² .445 against .4385 in the endless box.
*The cut:* the closures are solved with the same largest size. So the comparison is fair whatever the cut does; but forms on paths assume a fluid that isn't cut, so its effect must be small: check G.

    ratio = sum of E over the draws, one flow over the other;   J: jackknife, one draw left out;   e = sqrt(J² + H² + G²)
    H: step against half the step;  G: cut 28.4 against 42.7 (both at half the step);  both in a box of 3 pi, seed 61101, all four flows

**H and G each at most 1% in every counted quantity,** or nothing is scored and the judge is asked again. *Not measured, said beside every result:* what the box does to L.
*Cost:* by version 10's 15.7 core seconds a step: draws 13.6, checks 2.5, together about 16 core hours; ceiling 20. Program check on a made-up flow, not this one: halving the step 5e-7; version 10's own march 7e-7; the groups' energies exact.

## 5. What a form must bring
A program frozen by hash, by its maker or the desk, that takes *any* start: a file of k and E(k), viscosity, end time, spacing, step; endless isotropic box; and gives E(k,t). **Makers aren't told the start.** I run it (or Ada's choice), at the settings in `closures.py`: sizes .05 apart, step .025 (scored); .1 with .025; .1 with .0125; and a narrower L (.4 to .9).

    n = ( |scored - .1| + |.1 - half step| + |scored - narrow L| ) / scored

A form that can't be run at these settings gets others of the same kind (one spacing doubled, one step halved), fixed by me before its answer exists and written here. One that can't be run at all: CANNOT RUN, which is no failure.
**A second hand** writes the form from its page and agrees within .5% on a made-up start, or the form isn't scored.
**Order:** (1) all forms that take part have met E1 to E4 and E7 and are frozen; the judge's order of the round is pushed. (2) Ada's word. (3) Answers of every form, pairs and 2.2 pushed in a CLOSED file. (4) Checks, then draws; hash of each run. (5) `score.py error`: e and the hash of the values pushed. (6) `score.py words`, once, for all forms together. After that the flow is SEEN for everybody. A form that comes later needs another flow.
A run that breaks off is made again from its seed; energy that rises or isn't finite stops everything. No seed is replaced, none added.

## 6. Limits and words
For each counted quantity, d = form/draws - 1, and

    L = 4.0 e + n               noise: Student's factor, 6 draws, 1% for each of five quantities, so 5% for all
    T = |pairs - 2.2| / 2 / draws        teeth: pairs and 2.2 can't both be nearer to the truth than this

| In this order | Word |
|---|---|
| L > T | **NO WORD** for this quantity |
| abs(d) > T | **FAILS** |
| abs(d) > L | **MISSES**, with its size: seen to be off, less than at least one of the old two must be |
| else | **NONE SEEN** |

**For the form:** one FAILS is enough: **FAILED.** Else any NO WORD or CANNOT RUN: **NOT DECIDED.** Else any MISSES: **NOT FAILED, MISSES SEEN.** Else **NOT FAILED, NO MISS SEEN.**
*Why these two limits.* L is the draws' own noise and the form's own resolution. T comes from the old two alone, before any new form exists: one of them must miss by T or more, so a form that misses by more has not even got past what was known to be broken. Neither uses anything a rival might reach.
**Said with every word:** the five numbers with d, L, T; pairs and 2.2 in the same table, under the same words; and where "no partner matters" (ratio 1) or "both = larger x smaller" also lies inside T, that this quantity says little.
**May be said.** FAILED: "wrong at this strength in [quantity], by [d]". NOT FAILED: "not shown wrong here". **May not:** that a form is right, that one form is better than another, which term is at fault, anything on shear, walls, settled flow or higher speed. M failing alone at t = 1 says the *middle* is wrong, not an end; the ratios then hold part of that fault, and it is said.

## 7. What I expect
Pairs: M nearly right, too much energy with L. 2.2: M too low, LM too low. So both fail, on opposite sides. That S's draining is nearly right in both.

## 8. Ways it can mislead, known beforehand
- S also hands energy *up* into the band (in the closures S *alone* leaves .087 there at t = 1, beside M's .48 to .55), so MS/M holds draining and feeding.
- L also loses energy into the band by t = 1 (LM is over 1 mostly for that reason and because M is carried or strained; not told apart).
- S has a low speed number (3/(.03 x 9.5) = 11) and is damped as much as it stirs.
- One flow, one strength, two times.
**Choices, none forced:** three groups, their places and speeds (tried: five sets, kept the first in which the closures' answer moved by 1% or less with the cut and the gap stayed; all runs were pairs and 2.2); viscosity; band; times; box, six draws; 5% for counting; 1% for H and G; half the gap as T; energy as the thing read; one failure fails the form.
