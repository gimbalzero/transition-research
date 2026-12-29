# Version 3: the motion itself (Ealhswith)
**Status, 29 December 2026, 14:57 UTC.** *Question now:* does anything force one repeating motion as the answer, and does the box change the friction? *Judged:* nothing yet; Leoba has the rule (section 2) and the run plan (section 3). *Failed:* nothing by a line; on paper, the author's own word, no rule that picks one single motion is forced.
*Running:* the runs of section 3, unread until the gate has ruled. *Next:* act on the two reports, then read Q0, Q1, Q2 once.

## 1. What is known (half a page)
Quotes and numbers are from the papers' texts, opened today, unless "memory" is said.

| Source | What was done | What it means here |
|---|---|---|
| Kawahara & Kida 2001, through their review [Kawahara, Kida & van Veen 2006](https://npg.copernicus.org/articles/13/499/2006/) (the 2001 paper itself wasn't read) | small Couette box, 188 x 68 x 128 wall units. "We first perform direct numerical simulations", then search for a repeating motion with two symmetries imposed. Its mean flow and swirl strengths fit the full run of that box | the run came first and led to the motion; nobody predicted anything |
| [Kawahara, Uhlmann & van Veen 2012](https://arxiv.org/abs/1108.0975) | the same authors found a second, gentle motion in the same box; its profile is "closer to the laminar". It has "a single unstable multiplier" | two motions, one box, two answers |
| [Viswanath 2007](https://arxiv.org/abs/physics/0604062) | same kind of box (1.75 pi x 1.2 pi half gaps), Re 400. Six repeating motions, first guesses read off a turbulent run. Speed number over the full gap: 56.9 for the gentle one, 66.3, 66.9, 66.8, 68.4, 68.6 for the five that burst. He puts the 2001 grid's error at 5% or more | five bursting motions lie within 7% in friction. "Infinitely many" are expected |
| [Chandler & Kerswell 2013](https://arxiv.org/abs/1207.4682) (summary only), [Lucas & Kerswell 2015](https://arxiv.org/abs/1406.1820) | flat flow, some 50 motions, weighted by the theory of repeating motions: not better than equal weights | the one weighting that theory gives didn't pay off with the motions they had |
| [Page and others 2024](https://arxiv.org/abs/2212.11886) | weights that work, but learned from the run. No "rational theory to predict the required weights" | still open |
| [Azimi & Schneider 2020](https://arxiv.org/abs/1912.04850), [Eckhardt & Zammert 2018](https://arxiv.org/abs/1710.00741) | one motion followed to very high speed keeps its size in wall units; the box is prescribed in wall units | a single motion can live at the wall at any speed. It doesn't say which, or how they stack |

**Our own record:** charted three times since 12 December, never tried, always for the same reason: the choice of the solution "is the whole content" (`ideas/scout_2026-12-16_wall_offset.md`, charter 1; `ideas/cross_field_2026-12-16.md`, S1; `ideas/scout_2026-12-12c.md`, charter B).
Searched for: exact coherent, travelling wave, periodic orbit, invariant solution, edge state, upper and lower branch, minimal box, self-sustaining, Nagata, Waleffe, Kawahara.

## 2. Which solution counts?
| Rule somebody could write | What it does | Forced? |
|---|---|---|
| (a) the one that exists at the lowest speed | picks one state at that one speed only. Above it the family has two branches, and every box has its own family | no: existing isn't lasting, and branch and box are still picked |
| (b) the least unstable | laminar Couette flow is stable to small disturbances at every speed (Romanov 1973, memory): the rule picks laminar flow. With laminar flow barred by hand, the known candidate with one unstable direction is the gentle motion, nearly laminar | no, and wrong where it can be checked |
| (c) the greatest friction | a guess; bounds of this kind are closed in our record (I14) | no |
| (d) the one a full run comes near | the run chooses | no prediction at all |
| **(e) all of them, each counted by how slowly its neighbours leave it** | the long average of a chaotic flow, written as a sum over its repeating motions; weight 1/abs det(1 - M), M = growth of small departures over one period | **yes**, under the claim below |

**The rule: (e).** *Physical claim, which could be wrong:* the lasting turbulence is one connected chaotic set, close enough to uniformly unstable that its repeating motions carry its averages. Laminar flow isn't in that set, so it needs no ban by hand; if turbulence in a small box dies out in the end, (e) gives the average over runs still alive.
The longest period kept is a numerical limit: refine until the answer stops moving. No other choice is left, except the box.

**What (e) says about one single motion (argument, to be judged).** Take a wide flow of area A followed for a time T. Let motions whose neighbours leave at rate s per area and time number exp(A T h(s)). Their share is exp(A T (h(s) - s)). Turbulence that lasts has max(h - s) = 0.
One cycle repeated side by side is one motion: h = 0, share exp(-A T s). If it is unstable at all, s > 0 per area, because departures that vary slowly from tile to tile grow too. So its share vanishes as the flow gets wider or is followed longer.
**In a wide flow the averages are carried by variety, not by one cycle.** That doesn't prove one cycle's averages wrong. It says nothing forces them to be right.

**What is left for "one cycle".** Only that the choice doesn't matter: that all bursting motions, in all boxes that hold turbulence, give nearly the same mean flow. That can be tested without finding a single motion: a motion can't agree with every box if the boxes' own turbulence disagrees.

**What the equation would then be:** the fluid equations, and (e). Computed in full, it is as exact as a simulation and dearer.

## 3. Lines (pushed before the runs)
Plane Couette flow, Re 400 (half the speed difference times half the gap over viscosity); no benchmark row is near (lowest 3000), the guard is asked. Friction = mean wall stress, both walls. Bars: twice the standard error from blocks of 250 time units (half gap over wall speed); first 500 dropped. Length: at least 3000 kept.

**Known to me beforehand:** the published numbers in section 1, and that the 2001 run had speed number 34 over half the gap. My guess: Q1 no, Q2 it matters.

| | Question | How | Line | What follows |
|---|---|---|---|---|
| Q0 | Is the program right? | laminar flow kept; energy in = energy lost; friction of the published box on two nets | first two to 1e-6 and 1%; third within 2% | else mend it, no other line is read |
| Q1 | Does a repeating motion tell more than any random stretch of the run of the same length? | windows of 86 units (mean period of the five) in the published box, stress of one wall, as published; compare rms miss of the five motions with rms miss of random windows, both about the long mean | motions miss by **at most half** as much: yes. By 0.8 or more: no. Between: open | no: agreement of a motion found from a run is what its length gives, and is never quoted as support |
| Q2 | Does the box matter? | (Lx, Lz) in pi half gaps: (1.75, 1.2) (1.75, 0.9) (1.75, 1.8) (1.75, 2.4) (3.5, 1.2) (3.5, 2.4), one net spacing | two boxes in which turbulence lasts differ in friction by **more than 5%**, bars taken off: it matters. All within 5%, bars added: it doesn't. Else open | matters: "one cycle in a given box" stops until a law gives the box. Doesn't: build the solver and find motions by (e) |

Why 5%: the benchmark allows 1% on Couette friction. Five times that is generous: a box that moves the answer by more can't be left to choice. A box where turbulence dies is reported as "died" with its time and left out of Q2.
Limits of Q2, whatever comes out: one speed, small boxes, friction only; it says nothing on other speeds.
Cost: about 10 to 15 core hours by the first timing.
**Order of things (added 29 December, 14:52 UTC, no run finished or read):** the runs were started at 14:49 UTC, before a judge had seen this plan, as the page of standing and limits allows below 15 core hours. The rule since then is a gate first. So nothing is read, the reader isn't run, and no number from the series is printed until the gate has ruled; if it asks for other lines, they are changed unseen.
The reader (`programs/read_runs.py`) was committed at 14:49 UTC, before any run had finished.
