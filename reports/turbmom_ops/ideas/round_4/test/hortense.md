EXAMINER REPORT  mode=EXAMINE  commit=12911e5222600fe50a1bdb35088867f2c2149556

# Round four, second set: sections 0, 1 and 4 of the marks (Hortense, 2026-12-25)
Paper, random waves and small matrices only. Nothing stepped in time, no flow solved (solves counted: 0), no slope, box or weak-shear number computed. Advocates have not replied. The cards' proofs are left to the judge.

## Verdicts
P pass, B between, K kill, - no answer. 1.7 carries no mark yet. Cost in core hours at Re_tau 180, range = factor 3.

| Form | 1.1 | 1.2 | 1.3 | 1.4 | 1.5 | 1.6 | 1.8 | 1.9 | 1.10 | 1.11 | 1.12 | Cost | Form |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Konrad L1 | B | P walls, **K** without | P | P | B | **K** | P | P | P | - | B | 2 to 56, see (a) | **DEAD** as written (1.6; 1.2 without walls) |
| Konrad L2 | B | B | P | B | B | **K** | - | - | P | - | - | 10 (3 to 29) | **DEAD** as written (1.6), same cause |
| Konrad L3 | - | - | P | P | B | **K** | P | B | P | - | B | not countable | parked by its author; same 1.6 fault |
| Ignatius 1A | B | B | **K** | P | P | P | P | P | P | B | - box | 1.5 (0.5 to 4.5), between | **DEAD** (1.3) |
| Ignatius 1C | B | B | **K** | P | P | P | P | P | P | P | - box | 2 to 35, between | **DEAD** (1.3) at any count N kept finite |
| Sibylla 1a | P | **K** | B | **K** | B | **K** | **K** | B | P | - | - box | 0.3 (0.1 to 1), pass, but unfinished | **DEAD** (1.2, 1.8 first) |
| Evander 1W | B | B | P | P | P | P | P | P | P | - | - box | **stop** as its equation 5 reads | **no kill; PARKED** |

**Ideas: all four PARKED, none dead.** No form serves every flow. Only 1W comes through section 1 without a kill, and it has the heaviest finding outside the marks: its largest swirls need a mean flow that is itself marginally stable, the closed condition.

## Decisive numbers (scripts s1 to s5 and logs beside this page)
| Test | Line | Found | Second way |
|---|---|---|---|
| 1C, 1.3: effect of a long carrier on a wave fed by a shorter one, 30 to 300 times longer | falls 10 times | N = 2, 3, 4, 6, 9: **1.00, 0.96, 0.76, 0.13, -0.26** | by hand: the last side-beat is carried but not fed, so it fades at a rate with no length in it |
| same, control: all beats of the carrier kept | falls 10 times | 20.8, same on two nets | exact equations must hold; they do |
| 1A, 1.3 | same | 1.00 (the N = 2 case above is 1A's own star of beats) | card's own 1.00 |
| 1A and 1C energy, my code, 3-D waves | 1e-10 | rounding; 1C 6e-17 | by hand, triad by triad |
| 1W energy, my own tower, step size depending on the label | 0 with many sizes | 0.6, 0.3, 0.15, 0.08 % at 5, 10, 20, 40 sizes | integration by parts |
| L1 energy, with heights | 1e-10 | 7e-16 | by hand |
| L1, equation 3 in a channel: speed difference between two walls at rest, centre speed 1 | 0 | **2** | integral of the size of U' instead of U' |
| 1W, his own test: strength against draws | settles | 16 draws: dies in 6 of 8 sets, else 0.04 and 1.70. 64: dies, 0.00, 0.41, 0.74. **200: 0.38 and 0.99** | rare draws decide, by argument |
| 1W, his hand example at "one leaves one": average of d ln E/dt | 0 if swirls last | **-2g: every single swirl dies** | eigenvalue and direct sum agree |

## Konrad, L1: line by line
- **1.1 between.** Everything is listed. Two items have no number or limit: which symmetric families are searched, and that copies fill the plan with no gaps (not listed; open to a reply).
- **1.2** Between walls, conditions match unknowns. Without walls the spacing in height is left free: a kill by the line's wording, conceded on the card. That a turning point exists at each size, and that its size has a least value at a finite shape, are assumptions, not results.
- **1.3 pass.** Larger swirls act by strain only: their share falls 100 times. **1.4 pass**, each size pays the smaller ones by name.
- **1.5 between.** For the mean stress each pattern gives at most its own real stress, so that part is possible. For one pattern alone, the smaller sizes' scalar viscosity can ask for negative energy. e_n = -uv/S_n may also turn negative; nothing forbids it, and then the next viscosity may be below nu.
- **1.6 kill as written.** Equation 3 gives only the size of the shear, never its sign or direction. Where the mean reverses (channel centre, jet) the pattern sits in a flow that keeps rising; with one size the form isn't the exact steady equation there. In a twisted mean no rule says where the "S_n-flow" points; rule 7 turns the pattern, not the shear. *Broken assumption:* (d). *Worth another look if* the shear enters with sign and direction, by derivation.
- **1.8 pass**, no slip and y³. **1.9 pass**: laminar flow obeys 1 to 4; but rule 8 forbids it as soon as any pattern can live, though it is stable there. **1.10 pass**: patterns vary along the stream; the mean pays. **1.11** no dial.
- **1.12 between.** Box with a mean gradient of zero: the largest size has nothing to live in; stirring isn't written into 1 to 8. Jet: spacing missing. Twisted mean: see 1.6.

**L2.** It is made for a long constant-stress layer only: no viscous layer, no laminar limit, no jet, box or channel centre. That adding shares works at a "least ratio" is an existence assumption used as a condition. Strain of larger neighbours is not written in its one-line statement, so energy can't be confirmed.
**L3.** "Escape rate zero" may have no solution: in one small tile turbulence always dies in the end (from memory: lifetimes finite, only very long). Then a threshold lifetime hides in it, a number. Without the cut rule for the sum, no answer.
**The other candidates** (1a, 1b, 3a, 3b, 4a, 4b): parked by the card, each for a named missing piece (cut rule, number kept, size condition). I agree; not marked.
**Core: PARKED.** Three forms share one fault (1.6), but they are one construction with one equation 3, so I don't count three.

## Ignatius
- **1.1 between.** 1A: "beats of beats dropped" is a choice; moving it leads to 1C. 1C: N has no reason given for any default. Tested wave lengths may be numerics. The number of lasting waves comes from the solve but is unknown.
- **1.2 between.** Counting is right. But existence with all waves fading on the mean and all strengths positive is open. The page says "one demand gives the size of all this"; what it gives is a set of equations that may have only the laminar answer.
- **1.3 kill, both forms.** *Broken assumption in 1C:* a cut by the count of steps keeps the wave and drops the feeding of its last side-beat. The card's check held because it fed every beat like the wave itself; the form doesn't. With N without limit it holds, and is then the full equations. *Worth another look if* the long carrier's beats are kept or summed whole by derivation, not by raising N (its 1D points there, unwritten).
- **1.4, 1.5 pass**: all stresses are sums over real motion, all exchanges have both ends. **1.6 pass**: every direction is tested. **1.8, 1.9 pass.**
- **1.10 pass**: a streak lives only as a beat of shorter waves, or not at all. Conserving cross-flow energy triad by triad keeps this exact.
- **1.11.** 1C: keeping all gives the full equations, for motion made of lines. 1A: between. Taking all waves in doesn't make it exact, since three lasting waves in one triad are not locked to each other.
- **1.12 no answer in a box:** decay isn't described, and a stirred box has no term for the stirring. Jet: a local parallel flow is a further assumption. Twisted mean: answered.
- **Existence dressed as a result:** "the averages obey the steady equation exactly" holds only with shapes, beats and U-dependence frozen. The shapes depend on U, and U is one of the partners that wander.
- **Core: PARKED.** By its own R3 it needs motion made of lines; real spectra aren't. Two failures, one construction.

## Sibylla, 1a
- **1.1 pass** (missing numbers are declared, none is filled in). **1.2 kill, conceded.** I solved items 1 to 3 for g from 0.3 to 10: the stress is right for every g, and the slope depends on the growth speed only, which waits for g.
- **1.3 between.** A larger loop acts on a small one only through the average U, so its effect is zero by leaving it out. The marks don't count a case where every term is zero.
- **1.4 kill.** The mean flow's work per step of size enters, and no term receives it; joining is neutral by the card's own count. **1.5 between:** counts are positive, but the stress of item 3 is never compared with what the loops' own velocities can carry.
- **1.6 kill as written:** no grid axis, but loops where the mean twists are "not written". **1.8 kill, conceded:** images stop flow through the wall, not along it (my check: slip about 1.0 G for a leg at height 0.3). **1.9 between:** no loops is laminar; whether weak loops die hangs on the missing wall layer. **1.10 pass:** loops are finite along the stream. **1.11** no split.
- **1.12 no answer** in a box; jet needs g; 2-D corners parked.
- "Plus loops only" collides with its own F1, which wants as much going down as up.
- *Broken assumption:* sameness of shape fixes ratios, never strength. *Worth another look if* g follows from the outline equation and the wall layer is solved. 1b keeps an open hole (height runs away for opposite signs) and a meeting chance of 1; 1c is withdrawn by its author; cores 2 and 3 lack a lifetime and a table.
- **Core: PARKED.**

## Evander, 1W
- **1.1 between.** Two choices are honest (border 1, factor 2), without worked-out 1.5 moves. "Running maximum" when clocks cross is a third, called an assumption. The number of paths is numerics, but far from settled at 200.
- **1.2 between.** One condition per strength. See the first finding below for what they imply.
- **1.3 pass.** The uniform part is a phase; the shear, the clock and the drag all fall at least 10 times away from walls. **1.4 pass** as sizes get thin. **1.5 pass** for pair averages. **1.6 pass:** the label is a vector, so twisted and reversed means are answered. **1.8, 1.9 pass.** **1.10 pass:** cross-flow energy of long streaks is only swapped, then viscosity takes it.
- **1.12 no answer** in a box, conceded; 1G is another equation, and not solvable yet. In 2-D sections there is no plane.
- **Finding 1 (exact, follows from its equations 2, 3 and 5).** Take the largest size that lives. Nothing larger lives, so its label is the mean flow and there is no redraw. Equation 3 is then (L[U]+C)R + R(L+C)^H = 0. With every mode fading, the only answer is R = 0 (checked on random matrices).
  So **any turbulent answer needs a mean flow that is exactly neutral to small waves**, with the smaller ones' drag. "Changing shear" can't start the ladder. Known mean flows are stable with and without eddy viscosity (`stability.md`: Reynolds & Tiederman; Kashyap et al.). Escape: C, being non-local, might feed the largest size; not shown.
  *Broken assumption:* A3, no push from small to large. *Worth another look if* the largest size gets a source by derivation.
- **Finding 2.** In its hand example the average energy stays level while each swirl dies (rate -2g) and the average of the *square* of energy grows without end. Then a few ever rarer swirls hold everything. That contradicts A2 (many like swirls, bell-shaped step). For the full form this is a warning, not shown.
- **Core: PARKED.** What it lacks: something that keeps the largest swirls alive, a box, and a solve that can be paid.

## (a) Cost on one count
On this count the full equations take 14 to 31 core hours (Severin). Mine are operation counts at 1e9 per second, nothing was timed.
| Form | Core hours | Range | Growth p | Line | Rating |
|---|---|---|---|---|---|
| L1, 1 wave along the stream / 2 / 4 | 2 / 10 / 56 | 0.7 to 6 / 3 to 29 / 19 to 169 | 0 to 0.3 | 30 to about 18 | **pass robust / pass, not robust / stop undecided** (iterative solve may help) |
| L2, 2 waves | 10 | 3 to 29 | 0 | 30 | pass, just survives |
| 1A | 1.5 | 0.5 to 4.5 | 1 to 1.5 | 2.4 to 0.15 | between |
| 1C, 10 waves, N = 2 / N = 3; 30 waves, N = 2 | 2.3 / 35; 23 | 0.8 to 7 / 12 to 105; 8 to 69 | 1 to 1.5 | same | between; stop undecided |
| Sibylla 1a | 0.3 | 0.1 to 1 | about 0 | 30 | pass robust, for an unfinished form |
| 1W, card's single paths | 10 | 3 to 30 | 0.6 | about 10 | on the line |
| 1W, 16 redraws under each label / with all smaller ones, 5 sizes | 160 / 5700 | 54 to 490 / 1900 up | 0.6 / more | same | **stop robust** |

*Why 1W is dearer than its card:* equation 5 needs an average over sister shears under the same larger label, at every level. Single paths don't supply it. With 4 per label it costs 7, but then the answer is chance (table above). A cheaper way to solve the same equation isn't excluded.
**Survives a factor of 3:** L1 with one wave and Sibylla's pass; 1W as written is too dear; steady forms have small p, which none of the first set had. **Doesn't survive:** L1 with 4 waves, 1C at N = 3 or 30 waves. L1 must show that its answer settles with waves kept, so its true cost is that of 2 and 4 waves, not 1.

## (b) Are the three neutrality conditions the same? No
Write one motion as dE/dt = E g(U, E, size). Plain energy balance is E g = 0.
| | Condition | Beyond the energy balance |
|---|---|---|
| **Ignatius** | the average of d ln E/dt is zero for present waves, g <= 0 for absent ones | for a steady wave, g = 0 *is* the balance divided by E. New: mixtures drop out; the test on absent waves chooses which exist, and fixes their size, since g just touches zero there |
| **Evander** | growth of the *average* energy is zero, same test for absent ones | same frame, other average. New: strength is set by the variety of larger shears. The two agree only if E doesn't wander; in his example they differ by 2g |
| **Konrad** | g = 0 already holds (steady); in addition the change of g with *strength* is zero | one more equation per size, which fixes the size. It says nothing on whether other waves could grow on the pattern |

So Ignatius and Evander share a type (zero growth per strength); Konrad's is a derivative of it. Fold and touching are different: one is zero slope in strength, the other in wave length.
**Laminar flow** still solves Ignatius' and Evander's conditions while it is stable; both exclude mixtures or ask for a branch, neither says why the turbulent one is visited. Konrad's rule 8 does exclude it, but by decree, and too early: folds lie well below the speed at which turbulence lasts (from memory, card agrees).
**Against marginal stability of the mean (D78, D83).** There the operator has the mean flow alone, or a frozen eddy viscosity, and small waves are neutral. Closed because the neutral mean is nearly laminar (modal), or far off (energy); real means are stable.
- *Konrad:* reason doesn't reach it. Finite patterns live on stable flows. D78's other worry, no gap in size between eddies and what they damp, hits assumption (a) in full.
- *Ignatius:* reaches one branch. A lone wave whose beats are weak needs the neutral mean, so the nearly laminar answer is among its solutions where such waves exist. A second answer, all waves fading on the mean, isn't excluded and isn't shown.
- *Evander:* **hits**, at the largest living size (finding 1). D78 judged a scalar viscosity, his drag is non-local, so the judged number doesn't carry over; the kind of condition does.

## (c) Konrad's first check
**1. As worded, the core kill can hardly ever fire.** "Greatest over all states" runs to infinity at low R, where plain laminar friction is 1/R; it must say "other than laminar". If repeating states count, the greatest value is at least that of the tile's own turbulence, since that is an average over the same set of motions (believed to be reached by repeating states; not a theorem here). A lack would mean that turbulence in the tile falls short as well.
**2. On paper: no.** Published ceilings on friction (`stability.md`) lie roughly ten times above turbulence. A ceiling that high can't show "too small". An energy argument gives a least R, again the harmless side.
**3. From published solutions: a hint, not a verdict.** Single published states give a floor under the maximum: one good state would *save* the core at once. The *fold* check (which tests L1, not the core) has a near relative in Sekimoto & Jimenez (arXiv 1609.06040, abstract read only): folds in unbounded shear. But its viscosity changes with the local strain, L1's doesn't.
   Plane Couette folds have walls. Neither has v_n(y) and S_n(y) of the ladder, and a tile without walls again needs the missing spacing.
**4. If a solve is needed:** steady patterns of one tile, followed round the fold. With 2 waves: 24 000 unknowns, about 4 core hours (1 to 12); with 4 waves about 23 (8 to 68), for one shape and family. By direct Newton steps it's a steady flow solve, **not a simulation**; the usual codes step in time inside, and finding a start by watching turbulence decay would be one. Published states as a start avoid that.
   It's far above a one-minute paper check, so it is the coordinator's decision. Its outcome turns into a slope constant by one formula on the card: it isn't blind.

## (d) What they supply for each other, what collides
**Supplies (names only, no new form):**
- Evander's ladder lacks a largest motion that lives on the mean alone. Konrad's pattern is such a motion, at finite strength.
- Konrad's assumption (d) throws away the direction and variety of larger shears. That is just what Evander's label carries.
- Sibylla lacks who receives the mean flow's work; Konrad's accounts name the receiver at each size. Their counts agree: patterns that fill the plan at every size also fall as size^-3.
- Ignatius' average of ln E is the exact test that Evander's "one leaves one" should also meet, and shows where it doesn't.
- Konrad's Result A and Ignatius' R1 are the same statement. F2 is a free check on any mirror-symmetric pattern of Konrad's.
**Contradictions:**
- *Who makes whom.* Sibylla: small make large. Evander: small live only on large. Konrad: large are born on the mean, small only damp them. These are rival claims, though impulse going up and energy going down can both be true.
- *How many motions.* Konrad's Result B (a finite set is never the turbulent average) speaks against Ignatius' few lasting waves, and against L1's one pattern per size unless the smaller ones may be a viscosity.
- *What lasts.* Ignatius needs motions that keep their identity; in Evander's example none does.
- *What carries the lost piece.* **1A sees no phase signs at all:** redrawing the sign of every triad changed no wave's gain (0 in 3 trials), as each triad enters squared. Its beats are locked, but its equation for strengths knows only what squares know. 1C with rings does feel them.
**Nobody supplies:** the strength of a loop, the spacing in height without walls, a box.
**Mathilde's tests, extra only.** Weight: L1 (if the push of small on large carries the weight twice), 1A, 1C and 1W follow the exact rescaling, by hand; Sibylla's loops don't split mean from motion, no answer. Sign: 1A blind; L1 feels signs inside a pattern, not between sizes; 1W not settled.

## Limits of this test
- **Would the lines kill something that works?** The exact equations pass my 1.3 control. 1.6 is read as strictly as for Leontine's ladder; L1's kill there is a missing rule, the mildest in the table.
- Open to one reply each: L1's sign and direction, the plan filling, Evander's sister averages, a default for N.
- By reading or hand only: y³, rotation, 1.10, 1C at walls, weight test. The 1C test used one feeder, one carrier direction, one speed, the absent-wave side of rule 5. Finding 1 assumes the count of sizes starts at the largest that lives.
- Not checked: existence of any solution, the cards' proofs, F1 and F2, papers beyond one abstract, anything marked from memory. I knew D78's numbers and the direction Konrad expects.
- My draws test compares strengths after 30 passes (settled in the card's own runs, not checked for each of mine). It ran about three minutes instead of one, and an early version of s1 used four cores for 45 s; two early versions of s1 were stopped or replaced (a bug in the choice of the wave), their numbers are not used.
