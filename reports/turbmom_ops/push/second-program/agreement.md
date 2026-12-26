# What is compared, when, and what counts as agreement (Anatole, 26 December, pushed before any run of these cases)
**Mine:** `src/turbmom/v2_second_form1c.py`, `v2_second_cap.*`; method in [method.md](method.md). **The first:** Emmeline's `RealTime`. Definitions: [questions.md](questions.md). Somebody else compares, after my numbers are committed.

## What I had already seen: not blind
The pages I was told to read print numbers of the first program for the small case at t = 0.4: `real_time.md` section 2 (stirred: energy at steps 0.04, 0.02, 0.01 and two borders, energy budget, lowest average) and the two rulings (unstirred energy at step 0.02; the same check number).
So **energy at t = 0.4 is a check, not a blind one**; everything else below is blind. My program was written, and checked against pair sums and known answers, before the first run of these cases, and its scheme isn't changed after it. If a fault is found later, the first numbers stay on the page beside the new ones.

## Cases
| | S: small, stirred | N: small, not stirred | B: start of the big case |
|---|---|---|---|
| Re_tau; box | 20; pi x pi/2 | the same | 150; pi x pi/2 |
| Waves; modes (Q2, Q3) | indices 0..2; 12 | the same | 0..7; 28 |
| Start | Q7, energy 60, no past | the same, Q = 0 | strong, energy 6 (Q8), no past |
| Steps | 0.02, 0.01 (mine also 0.005) | the same | 0.02 (and 0.01 if the clock allows) |
| Window; border | 1.5; 1e-6 and 1e-8 | the same | 1.5; 1e-6 |
| To; read at t = | 2; 0.2, 0.4, 1, 1.5, 2 | the same | 1; 0.2, 0.4, 0.6, 0.8, 1 |
| Read | energy, largest &#124;&lt;uv&gt;&#124; at the 24 Gauss points, lowest average over the largest, energy of each of the 8 wave nodes (all signs together) | the same | energy, largest &#124;&lt;uv&gt;&#124; at the 48 Gauss points |

Both use the same span of functions, so a difference can't come from the net. Mine is run once more with a larger span; that says how far the net itself is from settled and enters no line.

## Lines
The two programs step differently in time (mine takes the fading at mid-step, hers at the start of the step), so they agree only as the step shrinks. For each number:
- **Mine** is taken to step zero from 0.01 and 0.005 (second order: a third of the last change is added).
- **Hers** becomes an interval: from 0.01, plus a third of the change from 0.02 to 0.01, to 0.01 plus the whole of it (second and first order).
- *Distance*: from my number to the nearest point of her interval, relative to mine.

| Word | Small cases, at every time read | Big case (step 0.02 only: plain difference; with 0.01: distance) |
|---|---|---|
| **agree** | energy within 0.2%, largest &lt;uv&gt; within 0.4%, energy of each wave that holds over 1% within 0.5% | energy within 1%, &lt;uv&gt; within 2%, and with both steps the gap at 0.01 is at most 0.7 of the gap at 0.02 or below 0.2% |
| **disagree** | any of them over five times that | over 3%, over 6% |
| **open** | between, or her interval is itself wider than 0.5% (energy) or 1% (&lt;uv&gt;) | between |

- **Why 0.2%:** the two faults mended in the first program moved the energy of case N by 0.4 to 1.5% (first ruling, findings 1 and 2). A line of 1% wouldn't have seen them.
- **Lowest average:** no line. It hangs on step and border in both programs. Said only: whether each is below zero, and how deep.
- **Border:** if my own numbers at 1e-6 and 1e-8 differ by over a quarter of a line, that number is compared at 1e-8 as well.
- **My runs don't count** if a cap misses its certificate (demand to 1e-6 motion by motion, price times room to 1e-8 of the energy), if the energy budget misses by over 1% of the work at step 0.01, or if my last change from 0.01 to 0.005 is above a line.

**Disagreement** isn't settled by who is nearer to what somebody hoped. First both run without cap, then without fading, then the exchange of one given state is compared; the first of these that differs holds the fault.
**Agreement** says that the program solves the equation as written on this net. Not that the equation is right, that the net is fine enough, or anything after the last time read.
