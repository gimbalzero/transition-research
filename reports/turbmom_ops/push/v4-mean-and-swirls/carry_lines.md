# What ends the momentum that swirls carry? Lines for one reading of the exact flow (Solvor, 29 December 2026, asked by Ada)
**Written before the runs; words corrected after the [gate](../../judge/v4_carry_reading_gate.md) (open with named changes, all made here at 19:05 UTC with the runs minutes old and no value read). A hint for section 8 of [page.md](page.md), not a cause.** It names a mechanism; no number from it enters a rule. Not a row, no published number used.

**Flow.** Periodic cube 2 pi, force sin(y) along x, viscosity .0533, as before; the smallest box in which the swirls lived. No walls.

## The exact balance
S = -2 <u_x u_y cos y>, the momentum carried; in a steady state S = 1 - nu A, so force alone nearly fixes it.
Parts: u = b(y,t) + r(y,z,t) + w: plane mean, rest of the mean over x (streaks, rolls), waves. dS/dt is the sum of

| Term | Restricted model |
|---|---|
| production by b's shear | kept |
| pressure answering b's shear | kept |
| r with r, r with w: carrying, and the pressure that answers | kept |
| w with w, into the mean over x: both | kept |
| **w with w, into waves: carrying; pressure** | **dropped** |
| viscosity | kept |

Carrying is -(p.grad)q - (q.grad)p; pressure is what makes it free of divergence.
**Summed over waves, the dropped carrying is exactly 2 <sin y w_x w_y^2>, transport across y.** Passing between sizes cancels in this sum; a cascade that drains the waves would show as *indirect*. (I had called it "handing on" and read sizes into it.) The split into kept and dropped is the restricted model's own; only waves on waves into waves is missing there, not all pressure of swirls on swirls.
The word rests on pressure as a whole. Its two parts, redistribution -2 <p cos y (d_y w_x + d_x w_y)> and transport by pressure, can cancel; they are recorded beside it, as description.
For each wave length along x and across (x, z) the shares are exact: cos y mixes waves in y only.

*Loss rate* G = production / S = 1/T of section 8. Two runs, full and restricted, give the gap G_full - G_restricted. As all terms add to zero, exactly:

    gap = (dropped pressure loss + dropped carrying loss)/S_full + (kept losses per S, full less restricted)

Divided by the gap: three shares, **pressure, carried across y, indirect**, adding to 1. The first two are terms of the full flow alone; the restricted run enters only through the gap.

## Words, first that fits (`programs/carry_read.py`)
All of them "in this box, at this viscosity, from two starts".
| If | Word | It says | What we would do |
|---|---|---|---|
| gap/G_restricted less its bar under .05 | no gap shown; or, if plus its bar it is also under .05, no gap of .05 | what the word says, no more | Section 8 loses its support on this flow; it stays an unjudged reading of channel numbers |
| pressure share less bar over .5, both other shares at most half of it in size | pressure | the whole pressure of waves on waves into waves takes from S an amount that is this share of the difference in rate. Not that its absence causes the difference | Offer version 2 a comparison: does its pair closure give this term on this same flow? And plan the test of cause: the restricted model with only this term given back from the full flow |
| the same for carried across y | carried across y | the same for transport by the waves across y; nothing about sizes | the same two steps for that term |
| the same for indirect | indirect | the difference is mostly in terms both models keep; why isn't shown | Compare those terms one by one; no step for a memory, none against it |
| anything else | mixed | this split singles out no term | no more runs on this flow for section 8 |

**Runs** (`programs/run_carry.sh`): 32^3, full and restricted, starts 3 and 4, to 1200, read from 200, once a unit. Net check: 48^3, one start each. The word comes from 32^3.
**Numerical error; any miss makes it "unconverged":** 48^3 gives the same word, each share within the larger of .1 and the two bars in squares. No bar on a share over .1 on 32^3 or .15 on 48^3. A run whose swirls die (production in the last 200 units under half its mean) is "not run". Terms of each model add up to within the larger of 1% of production and 2 bars of the sum. Blocks of 50 and 200 units give the same word.
Only the word and the shares get a net check, and .1 is looser than the project's 2%: **all numbers are screen-grade.** With the same truth on both nets the net line still fails in 3 to 10% of made-up draws (the judge's count).
**Bars:** two standard errors, one block of 100 units left out at a time, on the final quantities; so correlations within a block are in.

**Averaging time, from a pilot** (24^3, starts 11 and 12, not used in the verdict; it printed bars only, [log](logs/carry_pilot_bars.log.txt)): 2 x 1000 units give .05 on the pressure and indirect shares, .005 on handing on, the same for blocks of 50, 100 and 200. Those bars tell me one thing in advance: carrying across y is probably small. The marks and the bars were pushed in one commit, so nobody can check that the marks came first.
**Checks** ([log](logs/carry_checks.log.txt)): the terms add up to the solver's own rate of change to 1e-16, in both models; follow the change in time, falling with the step squared; production by a second route. Made-up runs with one right answer each give it ([log](logs/carry_cases.log.txt)); a true gap of zero can give either "no gap" word. The first log had one case that failed on the net line by its draw.
The runs were restarted after a few minutes to record the redistribution; the other terms are bit for bit the judged program's.
**Cost:** about 5 core hours by a timing on 4 to 12 units (48^3: 5 s a unit, 32^3: .75 s); stopped at 10. Two hours by the clock.

**Marks nothing forces:** .5, half, .05, .1, 1%, 100 and 200 units; S with its weight cos y (the part of the momentum that the force fixes; the weight decides how much transport counts); production by the plane mean at each moment, not by its time mean; dividing by S, which differs a little between the flows. None enters an equation.
**My guess:** pressure, share .5 to 1.

## What is printed
In a channel, dropping these terms "significantly damages the slow pressure" and with it the passing of energy from u to v and w ([part 1](https://arxiv.org/abs/2108.12395), read in part). That is about energy; I found no balance of the momentum carried for a restricted model, nor for this flow (two short searches).
In our own record: slow and rapid pressure appear in `../truth-library/`, `../remembering-loss/`, `../../judge/v2_rapid_pressure.md`; none splits the restricted model's missing part.

## What it can't say
- A cause. The terms both models keep respond to what is dropped; a term can be large in the full flow and still not be what a model needs.
- A time of memory: no fluid is followed. G is production over S.
- Whether production differs by <v v> or by the shear; anything on other parts of <u v>(y) or on the normal stresses.
- Passing between sizes, from the carrying share.
- Whether the restricted flow has other lasting states than those two starts find.
- Walls, higher speeds, other boxes, other flows. At this low speed viscosity takes a visible part, less in the flows of the benchmark.
- A demand on any rule.
