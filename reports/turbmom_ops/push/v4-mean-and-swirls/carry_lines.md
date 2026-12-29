# What ends the momentum that swirls carry? Lines for one reading of the exact flow (Solvor, 29 December 2026, asked by Ada)
**Written before the runs. Decides section 8 of [page.md](page.md).** It names a mechanism; no number from it enters a rule. Not a row, no published number used.

**Flow.** Periodic cube 2 pi, force sin(y) along x, viscosity .0533, as before; the smallest box in which the swirls lived. No walls.

## The exact balance
S = -2 <u_x u_y cos y>, the momentum carried; in a steady state S = 1 - nu A, so force alone nearly fixes it.
Parts: u = b(y,t) + r(y,z,t) + w: plane mean, rest of the mean over x (streaks, rolls), waves. dS/dt is the sum of

| Term | Restricted model |
|---|---|
| production by b's shear | kept |
| pressure answering b's shear | kept |
| r with r, r with w: handing on, and the pressure that answers | kept |
| w with w, into the mean over x: both | kept |
| **w with w, into waves: handing on; pressure** | **dropped** |
| viscosity | kept |

Handing on is -(p.grad)q - (q.grad)p; pressure is what makes it free of divergence. The split into kept and dropped is the restricted model's own; only waves on waves into waves is missing there, not all pressure of swirls on swirls.
Pressure is kept whole, not cut into "strain" and "transport", because that cut isn't unique.
For each wave length along x and across (x, z) the shares are exact: cos y mixes waves in y only.

*Loss rate* G = production / S = 1/T of section 8. Two runs, full and restricted, give the gap G_full - G_restricted. As all terms add to zero, exactly:

    gap = (dropped pressure loss + dropped handing-on loss)/S_full + (kept losses per S, full less restricted)

Divided by the gap: three shares, **pressure, handing on, indirect**, adding to 1.

## Verdict, first that fits (`programs/carry_read.py`)
| If | Word | What we would do |
|---|---|---|
| gap not positive, or gap over G_restricted less its bar under .05 | no missing loss | Section 8 is withdrawn. Ada is told that a memory for momentum isn't what this model lacks here |
| pressure share less bar over .5, no other share larger than half of it | pressure | The memory in version 2.2 has to deliver this very term; it goes to Ada as an exact demand with its sizes. Version 4 has no closed way to it (it needs averages of three): I propose to join version 2 on it |
| the same for handing on | handing on | The lead goes to version 5 (size by size), and version 4 works on what passes along x |
| the same for indirect | indirect | What is dropped doesn't end the momentum itself; it changes which swirls live. Version 4 goes back to energy, not memory |
| anything else | mixed | No mechanism is named; no more runs on this flow |

**Runs** (`programs/run_carry.sh`): 32^3, full and restricted, starts 3 and 4, to 1200, read from 200, once a unit. Net check: 48^3, one start each. The word comes from 32^3.
**Numerical error; any miss makes it "unconverged":** 48^3 gives the same word, each share within the larger of .1 and the two bars in squares. No bar on a share over .1. Terms of each model add up to within the larger of 1% of production and 2 bars of the sum. Blocks of 50 and 200 units give the same word.
**Bars:** two standard errors, one block of 100 units left out at a time, on the final quantities; so correlations within a block are in.

**Averaging time, from a pilot** (24^3, starts 11 and 12, not used in the verdict; it printed bars only, [log](logs/carry_pilot_bars.log.txt)): 2 x 1000 units give .05 on the pressure and indirect shares, .005 on handing on, the same for blocks of 50, 100 and 200. Those bars tell me one thing in advance: handing on is probably small.
**Checks** ([log](logs/carry_checks.log.txt)): the terms add up to the solver's own rate of change to 1e-16, in both models; follow the change in time, falling with the step squared; production by a second route. Made-up runs give each word right ([log](logs/carry_cases.log.txt)).
**Cost:** about 5 core hours by a timing on 4 to 12 units (48^3: 5 s a unit, 32^3: .75 s); stopped at 10. Two hours by the clock.

**Marks nothing forces:** .5, half, .05, .1, 1%, 100 and 200 units; and the choice of S (the part of the momentum that the force fixes). None enters an equation.
**My guess:** pressure, share .5 to 1.

## What is printed
In a channel, dropping these terms "significantly damages the slow pressure" and with it the passing of energy from u to v and w ([part 1](https://arxiv.org/abs/2108.12395), read in part). That is about energy; I found no balance of the momentum carried for a restricted model, nor for this flow (two short searches).
In our own record: slow and rapid pressure appear in `../truth-library/`, `../remembering-loss/`, `../../judge/v2_rapid_pressure.md`; none splits the restricted model's missing part.

## What it can't say
Anything about walls, higher speeds, other boxes or other flows. A share is a reading of two steady states, not a cause: a dropped term can be large in the full flow and still not be what a model needs. Low speed: viscosity takes a visible part here, less in the flows of the benchmark.
