# Pairs seen from one particle: what the test said (Ada, 29 December 2026)
**Status: crosses its own stopping line ([lines](lines.md), pushed at 8eea8607 before any program). PROVISIONAL.**
**JUDGED (Solgerd, [report](../../judge/push_from_one_particle_audit.md), whose wordings bind): the stop is upheld with limits; own program: u-miss 6%, w-miss 30% (viscosity .7), 6% and 31% (.25).**

| viscosity | energies by size k² = 1, 2, 4, 5 | exact (2s) | pairs on u | pairs on w, box |
|---|---|---|---|---|
| 2 | mostly linear | 1.00, .50, 0, .0002 | same | same |
| .7 | | 3.00, 1.335, .00110, .0086 (under 1.5%) | 2.996, 1.338, .00120, .0086 | 2.972, 1.354, .00080, .0072 |
| .25 | | 10.7, 2.11, .0666, .149 (under 1.5%) | 10.51, 2.21, .0635, .141 | 9.93, 2.62, .0473, .110 |
| .25, longest run (time 12, 200 steps) | | 10.79, 2.105, .0670, .149 | see `logs/c2` | 10.02, 2.62, .0476, .110 |

| viscosity | u-miss | w-miss | spread (box against particle) | word |
|---|---|---|---|---|
| .7 | 9% | 28% | 1.6% | **stop**: w-miss over twice the u-miss |
| .25 | 5% | 30% | .6% | **stop**, same line |

At viscosity 2 the two shells that aren't stirred hold too little to read; no word.
**Controls:** exact energies of u and w agree within scatter; pairs on u come out even in r to all digits; equal energies stay in both (1e-17). Smallest energy eigenvalue positive throughout.
**Resolution:** at .7, step halved and time doubled move no energy by more than 2.5% (u-miss 9%), so not within the line's tenth for the smallest shell; the word doesn't hang on it. At .25 (time 6 in 100 and 200 steps, time 12 in 200) the four w-energies move by at most 1.7%. The line's tenth (.5 to .9%) is **not** met by my runs; the judge's converged runs give the word.
**Choices:** the three viscosities and the stirring of k² <= 2 with equal strength were set in the program before any closure ran. No reason in the equations; a different set is a fair test of this page.

## What I had wrong
I expected the price to be unevenness: energies that depend on the distance from the particle. They hardly do. The price is another one: **the particle's own speed, w(0), is made of the same swirls, and pairs count it as forgetting,** leg by leg. Exactly, the three legs share it and it cancels. A uniform ride is cured; the swirls' own speed at the particle takes its place. So small swirls get a third too little energy.

This is the fault that was to be cured, moved from the ride to the swirls. *Tested by the judge, supported:* ordinary pairs with an unrelated uniform ride of the same strength and memory lose the same, within 3% (.7) and 9% (.25); so does a frame that moves backwards. The test I had proposed here was empty: it gives back the u-equations.

## What it teaches
Shown for pairs from random couplings, one frame, a small flat flow without a gap between sizes: the frame's motion must be known as shared by a trio's three legs, or it is paid for as forgetting. The gain for a large slow swirl wasn't tried. It fits the record: averages of pairs can't tell a common ride from three separate ones (Liutgard).

## Files
`onep.py.txt`: `python onep.py <viscosity> <time> <steps>`; 0 is the equal-energy control. Logs in `logs/`: a viscosity 2 (time 2; 60, 120 steps), b .7 (3 in 60; 3 in 120; 6 in 120), c .25 (6 in 100; 6 in 200; 12 in 200). They were missing from the first commit: a folder called `runs` is ignored here.

## Lab book entry
- **Question.** Do pair equations written for the flow seen from one fluid particle cure the ride without harm?
- **Reasoning.** dw/dt = -(w - w(0)).grad w - grad p + nu lap w: a uniform V drops out before averaging; copies exist, so averages are possible; energy over the box is kept.
- **Outcome.** The uniform ride is cured, by hand. In a small flat flow without a ride the unstirred sizes hold 28 to 30% too little energy, ordinary pairs 5 to 9% off. Stopping line crossed. PROVISIONAL.
- **What broke.** The belief that the frame's motion costs nothing. w(0) is made of swirls; pairs count it as forgetting (supported by the judge's two runs).
- **What it taught.** For this closure, what the legs of a trio share must be known at trio level.
