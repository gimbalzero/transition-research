# F-omega, outcome: no published model meets line 15a, and all of them meet 14a and 14b

**Screen-grade diagnosis of published models. No candidate.** 2026-12-23. **Judge on 2a2b27d: UPHELD WITH LIMITS** ([audit](../judge/f_omega_audit.md)); every number reproduced. Corrections are dated, old text is struck through, nothing was rerun. Design and predictions: [f_omega_plan.md](f_omega_plan.md) (65d21d00, before the runner existed). Runner committed at b10d7194, before the run. Output: `screens/f_omega_output.txt`.

## What may and may not be said (from the audit)
**May:**
- None of the six published or scored models meets line 15a as frozen. Five miss by 5 points or more at both Reynolds numbers against every source held, S-A narrowly.
- SSG/LRR-omega's mixing length at y+ 60 to 100 is 11 to 12% below kappa y (1 - y/h)^0.639 **with kappa 0.401. That is 16 to 17% below Lee & Moser.**
- It hardly changes between the two Reynolds numbers, so it doesn't have P2's fault.
- The model lacks the energy gain that simulations show there in channel, pipe, Couette flow and boundary layer.
- For version 2: the omega frame has not passed 15a. It enters only with this miss declared and an assumption to derive anew.

**May not:**
- that the omega frame is better than P2's, or cleared, because it holds line 14;
- that wrong energy transport is the cause, or that correcting it would meet the line;
- that no standard closure can give the excess (six models were tried; P2's set shows +8.9% over its own log layer at 5186);
- that 4 to 8% is a universal band, or independent of kappa;
- that the miss explains any friction error, or that meeting 15a would improve friction;
- that the simulations agree without exception.

## Answer
1. **SSG/LRR-omega misses 15a clearly:** -11.8% at Re_tau 1000 and -11.2% at 5186, where +4 to +8% is asked. *2026-12-23:* these are distances from the law with kappa 0.401. From the simulation it is 16 to 17%. The omega frame does not go into version 2 on the strength of this line.
2. **All six models miss 15a.** The line asks for something that no standard closure tried here gives: a mixing length *above* the log law at y+ 60 to 100. ~~As agreed, the line's data should now be checked.~~ *2026-12-23:* the judge checked them: they hold in all independent plane-channel codes, one group's newer data disagree (table below). S-A's miss is narrow.
3. **All six hold 14a and 14b,** the pipe-channel lines on which P2 failed. ~~That miss belongs to P2's elliptic-blending frame, not to published models in general.~~ *2026-12-23:* the miss belongs to **P2's constant set.** It is not shown to belong to the elliptic-blending frame: the published set holds 14a, and with one constant moved both lines hold. Since every standard model holds them, holding them is no distinction for the omega frame.
4. **The omega frame doesn't have P2's fault, it has another.** Its length hardly changes between the two Reynolds numbers (0.6 points; simulation 0.9 the other way; P2's fitted set 7.8). It is simply too short at both.
5. ~~**What is off first in the stress model: P/eps,** by level and by change.~~ *2026-12-23:* **largest in size, not shown to be the cause.** The split is an identity: a gradient that is too steep raises P/eps by itself. What stands is the fact that follows. It has production slightly above dissipation at y+ 60 to 100. In the simulation dissipation exceeds production by 5 to 13%: the region is fed with energy from elsewhere.

## The lines

| Line | Limit | SSG/LRR-omega | S-A | k-omega | SST | k-epsilon | version 1 | P2, fitted (committed) |
|---|---|---|---|---|---|---|---|---|
| **15a,** Re_tau 1000 / 5186 | 4 to 8% | **-11.8 / -11.2** | **-0.6 / +2.6** | **-16.4 / -15.2** | **-15.6 / -13.9** | **-11.5 / -5.3** | **-5.2 / -4.8** | -6.4 / +1.3 |
| 14a | 3 to 9% | 4.4 held | 4.8 held | 4.1 held | 3.3 held | 6.5 held | 4.6 held | 2.7 missed |
| 14b, y+ 5 and 40 | positive | 2.6, 6.0 held | 0.8, 6.1 held | 2.6, 5.5 held | 2.8, 2.0 held | 15.1, 2.9 held | 1.0, 8.4 held | 5.2, -0.2 missed |
| 15b, largest | 3% | -20 missed | -7 missed | -24 missed | -24 missed | -19 missed | -15 missed | -14 missed |
| 15c | positive | -10.5 missed | +2.1 held | -9.4 missed | -9.6 missed | -2.4 missed | -4.8 missed | +8.9 held |
| 16a | ±0.05 | held | held | held | held | held | held | held |
| 16b, 109 / 150 | 0.336 ± 0.08 / 0.199 ± 0.05 | 0.20 / 0.14 missed | 0.41 / 0.30 missed | 0.21 / 0.15 missed | **0.28 / 0.21 held** | 0.45 / 0.33 missed | 0.22 / 0.15 missed | 0.46 / 0.35 missed |
| 10, kappa | 0.37 to 0.42 | 0.395 held | 0.402 held* | 0.373 held | 0.380 held | 0.388 held | 0.399 held* | 0.374 held |
| F, worst | 1.5% | +5.0 missed | +1.8 missed | +2.5 missed | +4.2 missed | -10.5 missed | **-1.3 held** | +1.8 missed |

\* kappa alone: these carry no k or eps.
**The three lines that closed P2** (14a, 14b, 15a): every model here holds two and misses the third. By P2's own stop rule each of them would have been closed as well. *2026-12-23:* so 15a can't justify swapping P2's frame for the omega frame. P2's closure stands: at Re_tau 1000 it lies 9 points below the lowest channel source of any kind.

**Numerics.** Everything settled between 200 and 400 cells (15a moves by at most 0.10 points). A tenfold start changes nothing above 2e-10. The second codes give 15a within 0.04 points of the first for all five models. The total stress closes to 5e-4.

## The data behind 15a (added 2026-12-23, from the audit)
The judge's values of the same quantity from committed profiles, kappa 0.401:

| Source | 15a, % |
|---|---|
| plane channels above Re_tau 900: nine sets, four sources (Lee & Moser; Hoyas & Jimenez; Lozano-Duran & Jimenez; Bernardini et al.) | **5.7 to 7.9,** mean 6.6; below 900: 5.4 to 6.5 |
| Couette flow, three sources, Re_tau 500 to 2000 | 4.0 to 6.2 |
| boundary layers, two sources | 3.4 to 7.4 |
| pipe, El Khoury, Re_tau 550 and 999 | 2.1, 4.3 |
| **open channel, Pirozzoli 2023; pipe, Pirozzoli 2024** | **0.2 to 2.6** (-2.7 at Re_tau 496) |

- **The limit of 4 to 8% belongs to kappa 0.401 only and fits plain channels.** It was drawn around two values of one source; it moves by about 2.5 points per 0.01 in kappa. The lines printed for kappa 0.384 and 0.41 must not be read against it.
- *Why the last group is lower is not known.* The same group's older channel and Couette data agree with the others. With it included, the low edge of the band would be near +1.
- **S-A:** +2.6 at 5186 can't be told apart from that last group; -0.6 at 1000 is below every plane or open channel.
- **SSG/LRR-omega, k-omega and SST** lie 12 points or more below even that group, k-epsilon and version 1 at least 5.
- The band is sound for closing a frame that misses by many points at both Reynolds numbers, not for passing one or for close calls.

## Is a miss of 15a only a matter of kappa?
The line fixes kappa at 0.401. Taken apart: level of the model's own log layer (y+ 200 to 519), and the excess of y+ 60 to 100 over it.

| | own log layer | excess at 5186 | excess at 1000 |
|---|---|---|---|
| simulation | -3.1 | **+9.1** | **+10.0** |
| SSG/LRR-omega | -0.8 | -10.5 | -11.1 |
| S-A | +0.5 | +2.1 | -1.1 |
| k-omega | -6.4 | -9.4 | -10.7 |
| SST | -4.7 | -9.6 | -11.4 |
| k-epsilon | -2.9 | -2.4 | -8.8 |
| version 1 | 0.0 | -4.8 | -5.2 |

- **For SSG/LRR-omega and version 1 kappa plays almost no part** (under 1 point). For k-omega and SST it makes up 5 to 6 of the 14 to 16 points.
- **No choice of kappa would let any of them hold the simulation's pattern:** the simulation's length runs about 9 to 10% *above* its own log layer there; five of the six models run below theirs.
- S-A comes closest, and at 5186 only.

## The split for the models that carry k
Mean over y+ 60 to 100, in 100 Δln. Stress is fixed by momentum, so S decides 15a, and S = (P/eps) eps/(-uv).

| Change from Re_tau 5186 to 1000 | -uv | k | eps | P/eps | S |
|---|---|---|---|---|---|
| simulation | -6.9 | -28.8 | -5.7 | -1.2 | +0.1 |
| SSG/LRR-omega | -7.1 | -7.2 | -6.6 | +1.0 | +1.5 |
| k-omega | -7.1 | -7.9 | -6.5 | +1.6 | +2.2 |
| SST | -7.2 | -8.3 | -6.7 | +2.3 | +2.8 |
| k-epsilon | -7.3 | -7.8 | -2.2 | +2.4 | +7.4 |

| SSG/LRR-omega over simulation | -uv | k | eps | P/eps | S |
|---|---|---|---|---|---|
| Re_tau 1000 | -0.7 | -23.5 | +6.2 | **+11.8** | +18.7 |
| Re_tau 5186 | -0.5 | -45.2 | +7.0 | **+9.6** | +17.3 |

- **How to read this split** (2026-12-23): S = (P/eps) eps/(-uv) holds by definition, and P contains S. It gives an order of size, not of cause.
- **By change** the stress model is nearly right: its dissipation follows the falling stress, as the simulation's does. P/eps has the larger error (+2.2 against -0.9 for eps). *This is where the omega models differ from the two epsilon-based ones* (k-epsilon here; P2's in the audit, eps -1.0).
- **By level** the gradient is 17 to 19% too steep: about 10 to 12 from P/eps, 6 to 7 from too much dissipation. All four models show the same order.
- **k misses badly everywhere,** by 23 to 45, and hardly changes with Reynolds number where the simulation's does. *It doesn't enter the length directly.* Part of k at these heights is large, slow motion that carries little stress; that is a known reading, not tested here.

**The k budget at y+ 60, 80, 100**

| | dissipation over production, SSG/LRR-omega | simulation | energy brought in, over production: model | simulation |
|---|---|---|---|---|
| Re_tau 1000 | 0.98, 0.98, 0.98 | 1.13, 1.11, 1.07 | -0.02 | +0.13, +0.10, +0.07 |
| Re_tau 5186 | 0.99, 0.99, 0.99 | 1.12, 1.09, 1.05 | -0.01 | +0.12, +0.09, +0.05 |

~~**The assumption this names, to be derived anew (no repair proposed):**~~ *2026-12-23:* **an assumption that is wrong in the model, but only part of the gap:** *that turbulent and pressure transport of energy at y+ 60 to 100 is a small outward diffusion.* The peak of production below y+ 60 sends energy outward, and the simulation gains 5 to 13% of its production here. The model, with a gradient diffusion of k, loses 1 to 2%.
*Limits of that reading:* ~~it accounts for about 10 of the 17 to 19 points.~~ The rest, too much dissipation at given stress, is not explained. And the link from transport to length is an identity here, not a test: nothing was changed to see whether the length follows.

**The judge's test, added 2026-12-23.** It put the simulation's measured transport into SSG/LRR-omega's k budget over y+ 40 to 150 and changed nothing else:

| Added transport, times the simulation's | P/eps | 15a at Re_tau 5186 |
|---|---|---|
| 0 | 1.01 | -11.2% |
| 1.0 | 0.95 | -6.6% |
| 1.7 (gives the simulation's P/eps) | 0.91 | -3.4% |

- **The direction is right; the size is not.** The full simulated transport closes about 5 of the 17 points. With P/eps matched, about 9 remain.
- *Its limits:* one model, one Reynolds number, one grid. A source over the whole layer did not converge.
- **A counter-example was already committed:** P2's set has transport of the right sign (dissipation 4 to 8% above production) and still misses 15a at Re_tau 1000.

## Predictions against the outcome
| | Said | Came |
|---|---|---|
| every model misses 15a | 70% | yes |
| SSG/LRR-omega holds 15a | 8% | no |
| it misses by level at 5186, 3 to 8 points short of the line | likely | **15 points short** |
| and by change, 2 to 8 points | likely | **no:** 0.6 |
| 14a holds | 25 to 55% by model | **all six** |
| 14b holds | 40 to 80% | **all six** |
| 15c holds for the omega models | 50% | none |
| 16a holds for all | 70% | yes |

I had the stress model's fault wrong: I expected P2's.

## Rows
Published or already scored models only. Within 2% in viscosity of a benchmark row, across flow names:
- channel 1000.5: the **open-channel row at Re_b 20000** (0.1 to 0.3%), all six models;
- Couette at Re_tau 250: the **row at Re_c 4800** (SSG/LRR-omega -0.1%, SST -0.2%, k-omega +1.6%, version 1 -1.9%);
- in passing, during the friction searches or at 181: open channel 2850 and 148000, pipe 17000 and 44000.
*My design said that no Couette or pipe input lies within 2% of a row.* That was wrong: Re_c follows from the model's own answer, and the friction search tries Reynolds numbers up to 18% away. ~~**The same holds for P2's runs, whose lines and search ranges are identical.**~~ *2026-12-23:* for P2 this holds only for the three open-channel rows (19999.5, 2850, 148000). Its Couette flow at Re_tau 250 is 3.6% from the row, ~~and none of its pipe solves came within 2%~~ and (*corrected 2026-12-23,* [replay of the search](screens/p2_lines_search_points.md)) the upper end of its friction search for the pipe at 1000 lay 1.4 to 1.7% from pipe row 6. Nothing at that point was printed, compared or used.

## Not checked, and one slip
- **The run was made twice.** The first stopped with a print error after the tables (a variable name used twice); I had then seen all numbers but the last sections. Four lines of printing were changed. Everything printed before is byte for byte the same.
- ~~The simulation behind 15a is one source (Lee & Moser). A second one was not compared. That is the check asked for in answer 2.~~ *2026-12-23:* done by the judge; table above.
- **Friction: no claim.** The judge finds that in SSG/LRR-omega at Re_tau 5186 the steep gradient at y+ 60 to 100 wins back a deficit from below: the velocity error is -0.70 at y+ 30, -0.18 at 100 and -0.06 at 200. The miss is largely compensated there. k-omega has the worst 15a and a friction error of only -1.0% at 5186.
- The exponent 0.639 in 15a belongs to version 1's rule. It raises 15a by about 5 points at Re_tau 1000 and 1 at 5186, for models and simulation alike.
- SSG/LRR-omega's velocity gradient changes sign near y/h 0.85 to 0.89 (seen at Re_tau 7000). No line reads that region. Whether it matters for scored friction was not looked at.
