# Marks for round four: equations that carry real motion

EXAMINER REPORT  mode=LINE  commit=c75e53c. Casimir, 2026-12-25. Written before any card exists. No solver was run and no form's number was computed.

**Known to me beforehand, so not blind:** the restricted nonlinear model's slope constants (0.71 to 0.77; 0.53 with one wave; 0.41 with hand-picked waves), its intercepts (11 to 14), and the weak-shear numbers of three averaged theories. I used them only to check that a line doesn't kill something that works.
**Computed today:** the reference in section 3 and the budget sum in section 4, from committed files, by throwaway scripts that are not kept.

**Words.** *Pass*: inside the pass line. *Kill*: beyond the kill line. *Between*: neither, no decision. *No answer*: the form isn't defined there; never a pass. *Stand-in*: whatever replaces the motion a form does not carry. *Bare*: the same program with the stand-in set to zero.
**Verdicts.** A kill ends the form as written. The claim behind it dies only if an exact result contradicts the claim itself, or three forms built differently fail for the same reason. All forms and versions run are counted and reported. No line moves after a number.

## 0. What a card hands in, before anything runs
1. The equations, complete: what is carried, the stand-in, the walls, the start.
2. **A list of every number**, each marked *exact*, *solution* (comes out of the solve), *numerics* (has a limit it settles to: grid, step, sampling time) or *choice* (no such limit). Also to be listed, because they hide easily: box length and width, number of draws, how often draws are renewed, colour and shape of any noise, where kept and dropped motion are split, filter shape, averaging window.
3. A *choice* gets one default, with a reason that names no measured value. Its values at 1.5 up and 1.5 down are named now. A count is rounded; 1 goes to 2 and has no lower side.
4. The operation count (section 4), and in words: what should happen in 2.1 to 3.4.

## 1. Paper: exact demands (hours; done by the tester, not the grower)
All are exact, so the spread is zero; the tolerance is for rounding when a line is checked on a few made-up waves. "Miss" means a kill of the form unless stated.

| # | Demand (source) | Pass; kill | Control that must fail; that must hold |
|---|---|---|---|
| 1.1 | **No hidden number** (R3, R4) | every number is on the list with its origin; kill: one taken from an experiment, a published simulation or a known answer, or one the tester finds that the card left out and the grower can't derive | restricted model with hand-picked waves; the same model with all waves of its box, box length listed as a choice |
| 1.2 | **Unknowns are fixed**: a family closed by its own sameness must fix the size of its motions, not only their shape | as many conditions as unknowns, the slope constant follows; kill: a free amplitude, overlap or spacing left | attached eddies with a free strength; a power-law range with the energy flux given |
| 1.3 | **Uniform carrying** (R1) | adding a uniform velocity changes nothing, 1e-10 (same box, moving frame). For the stand-in: put fixed energy in swirls 30, then 300 times larger; its effect must fall at least tenfold | a loss of k times the total velocity; exact equations |
| 1.4 | **Energy** | carrying and pressure sum to zero over kept plus stand-in, 1e-10; what noise puts in, the stand-in takes out of a named place; the full budget closes | noise without a matching loss; exact equations on a cut net |
| 1.5 | **Possible averages** (E1, R6) | total stresses, kept plus stand-in, belong to a possible velocity: no negative energy, no correlation above 1. Back-flow of energy to large motion is allowed | a stand-in stress that can make a negative energy; averages over real draws |
| 1.6 | **Turning** (R2) | turned axes give the turned answer, 1e-10. If the form has a special direction ("along the flow"), a written rule supplies it where the mean flow spirals, reverses or is zero | direction fixed to the x of the grid; exact equations |
| 1.7 | **Steady rotation** | Coriolis force acts on every kept motion and on the stand-in's supply. *Asked, no kill:* what doesn't vary along the stream feels rotation only through 2 Omega (S - 2 Omega). Our page for this is marked U*, so it is a mark only after a ruling | rotation in the mean flow only; exact equations |
| 1.8 | **Wall** (R7, W1) | kept motion has no slip and no divergence; near the wall the stand-in's shear stress falls at least as y³; total stress at the wall is the viscous one; distance alone supplies no size without saying why | mixing length without damping (y²); exact equations |
| 1.9 | **Laminar** (R5; W2 where its premises hold) | no motion, no stand-in; the laminar flow is an exact solution; weak disturbances die where the linear equations say so | a noise that never switches off; exact equations |
| 1.10 | **Streaks can't feed themselves** (W5, its wall branch) | plane shear, no rotation: motion uniform along the stream dies unless shorter motion feeds it; the card names what feeds it and with what energy | streaks with a constant feed; the restricted model |
| 1.11 | **Nothing missing, nothing added** | where motion is split into kept and dropped: keeping everything makes the stand-in vanish and leaves the exact equations. No split: no answer | fixed extra viscosity; the restricted model with its kept part widened to all |
| 1.12 | **Defined on every flow** (R10) | in words, without a new choice: pipe, a jet with no wall, and a box with no mean flow | "distance to the wall" as the only size; exact equations |

**When a miss reaches the claim.** 1.10: if the claim *is* that streaks alone live on in plane shear, the claim is dead there. 1.3, 1.4: if the claim itself needs them broken. All others: the form only. 1.12: **parked**, not dead; it can't be version 2 until answered.
**Lucky or real.** The tester derives 1.3, 1.4 and 1.8 again without the card's algebra, and tries them on random, not symmetric, waves. A case where every term is zero does not count.

## 2. Minutes of computing, no walls
**Two routes, fixed by the kind of form, never by the result.** *Endless:* the form itself reaches an endless range of sizes; it is held against published numbers. *Box:* it lives on a finite net; it is held only against the **exact equations on the same box, net, viscosity, start and draws**. A small box has no endless range, so a box form's constant is never compared with 1.62. No answer on a route: say so.

| # | Measured; source and spread | Pass | Kill |
|---|---|---|---|
| 2.1 *endless* | Energy constant Ko. 1.62 ± 0.17: one-dimensional 0.53, standard deviation 0.055 over many experiments (Sreenivasan 1995), times 55/18 | 1.45 to 1.79 | outside 1.28 to 1.96 (twice the spread) |
| 2.2 *endless* | Weak shear, momentum in small swirls, -E12/xi, after S t = 2: 0.60 ± 0.16 (Ishihara et al. 2002; a larger run gives 0.48) | 0.44 to 0.76 | outside 0.28 to 0.92, or wrong sign |
| 2.3 *endless* | Same, energy by direction: 0.20 ± 0.08 (0.28 in the larger run) | 0.12 to 0.28 | outside 0.04 to 0.36 |
| 2.4 *box* | Energy handed past the size that halves the exact loss, and total energy left, round box, no shear, at one time fixed beforehand; ratio form to exact | whole interval in 0.8 to 1.25 | whole interval outside 0.5 to 2 |
| 2.5 *box* | Weak shear, S t = 2: ratio of -uv, summed over all kept waves and over the smaller half of them | same | same, or wrong sign |

xi = e^(1/3) k^(-7/3) S; 2.2 and 2.3 copy the simulation's finite range, as the memory page prescribes. The ratio lines are those a judge accepted for the earlier small box.
**A miss kills** the form only, in every line. A miss of 2.1 to 2.3 by a form that is honest only on a finite net is a wrong comparison, not a miss.
**Would these lines kill something that works? Yes, one did, so it is changed.** Kaneda's theory (Ko 1.72) gives 0.29 in 2.2 with its memory held, and a classical closure 0.05 in 2.3. The memory page's marks stay as pass lines; the kill lines stand at twice the spread. Knowing these two values, I can't call that choice blind.

**Box runs, fixed now.** Viscosity such that the exact run is resolved (largest wave times smallest swirl at least 1.5). Shear: each draw is run at +S and -S from the same start; half the difference is the answer, which removes most noise. S and S/2 must agree within 10% per unit S, or the shear isn't weak.
**Controls.** *Must fail:* the bare version, and a loss by plain carrying (2.1). If the bare version passes 2.4 and 2.5, the box can't see the stand-in: **no decision** for every form, and the next larger net is used for all. *Must hold:* the exact equations with other seeds against themselves; Kaneda's theory at Ko 1.72 within 1%.
**Lucky or real.** Real needs all of: passes on two nets, 1.5 apart; better than bare by more than the noise; 2.4 and 2.5 on the same settings; every choice moved by 1.5 keeps it out of the kill zone. A form that passes only because its net holds nearly everything is a simulation: report the share of the loss that the stand-in carries. Below 10% the pass says nothing about the stand-in.

### Noise, and fairness when the answer depends on box or net (stages 2 and 3)
1. **Number of draws fixed beforehand**, from a pilot that shows the scatter only, not the average. None is added later. Same seeds for form, bare and exact.
2. **95% interval** by resampling whole draws (2000 times); for one long run, by blocks at least ten correlation times long, at least 20 blocks. Pass and kill need the *whole* interval on that side. Wider than a third of the gap between pass and kill line: no decision.
3. **All draws count**, dead ones too; the living share is printed beside. If under half the *exact* draws live, no mark: the box is too small.
4. **A form that feeds an average over N draws back into its equations has a bias that more time doesn't remove.** Run N and N/1.5; a shift above the noise makes N a choice, not numerics.
5. **Box and net.** Compare at equal net *and* at equal cost. Two boxes and two nets, 1.5 apart. If the answer settles, the settled value counts. If the ratio to exact settles but the answer doesn't, only the ratio is quoted. If neither, the box is a choice and falls under 3.3.
6. Exact runs are made once, by somebody who grew nothing, and stay closed until each form's number is committed.
7. In uniform shear only ratios are printed, never k or -uv/k of an exact run, and never beyond S t = 2: a sealed run elsewhere must not be guessed from here.

## 3. The wall number
**Flow.** Smooth plane channel, Re_tau 700. No row is near it (547 and 934 are); the row guard is asked before and after each solve. Bulk velocity and friction are neither printed nor stored. Known flow: a pass is an entry ticket, not evidence.
**Slope constant K**, one definition for form and data: K = ln(y2/y1) / (U+(y2) - U+(y1)), y1+ = 70, y2 = 0.3 half-gaps. No fitting and no choice of window afterwards.
**Reference, computed today:** 0.398, 0.398, 0.392, 0.388, 0.391, 0.393 at Re_tau 544, 547, 934, 1995, 2004, 4179 (Lee & Moser 2015; Hoyas & Jimenez 2006; Lozano-Duran & Jimenez 2014). So 0.395 at 700. The two groups differ by at most 0.003, but the published constant itself runs from 0.384 ± 0.004 (channel) to 0.421 ± 0.002 (Superpipe): spread **0.037**, used as the band.
**Level:** U+ at y+ = 100. Data 16.4 to 16.5; the published fits give 16.3 and 16.5. Band 0.5: twice the largest difference.

| # | Mark | Pass | Kill |
|---|---|---|---|
| 3.1 | K | 0.358 to 0.432 | outside 0.321 to 0.469 (twice the band) |
| 3.2 | U+ at y+ 100 | 16.0 to 17.0 | outside 15.0 to 18.0 |
| 3.3 | **Each choice moved by 1.5, up and down, then all together in the worse direction** | K moves by at most 0.019, U+(100) by at most 0.5 | K moves by more than 0.037: the choice sets the constant. The form then fails "no fitted number" **even if K is 0.39** |
| 3.4 | Lives by itself | turbulent from two different starts, same K within noise, for 20 h/u_tau after settling | dies from both starts on two nets and in the wider box; otherwise no decision |

**A miss kills** the form only. 3.3 reaches the claim only if the claim is that this very quantity doesn't matter. *No decision:* noise on K above 0.012; two nets differ by more than 2%; starts disagree; box narrower than one half-gap (a narrow box spoils the flow above about 0.3 of its width: Flores & Jimenez 2010, from memory).
**3.3 is for choices, not for numerics.** Grid and step must settle instead. Box size must settle too; if it doesn't, it is a choice. A box moved below about 100 wall units in width kills exact turbulence as well (Jimenez & Moin 1991, from memory): that side counts as "not available", not as a kill.
**Would it kill what works?** Exact simulations pass 3.1 and 3.2 by the table. The dynamic large-eddy model should survive 3.1 to 3.3, where errors in the log layer are usually put at some percent; from memory, not checked.
**Controls.** *Must fail:* the restricted nonlinear model with all its waves (published 0.71 to 0.77; other windows, so its K is to be worked out from its profile), and with hand-picked waves: near 0.41, passes 3.1, **must fail 3.3 or 1.1**. That second one is the real test of these marks. *Must hold:* the published exact profiles put through the same script.
**Lucky or real.** A pass is real only if: (a) 3.1, 3.2 and 3.3 hold with one setting; (b) the local slope stays within 15% of K between y1 and y2; (c) the bare version is outside the pass line of 3.1, or differs by more than 0.037; (d) stresses add up to the exact straight line within 1%, and the share carried by kept motion and by stand-in is printed; (e) one more Reynolds number, 1400, named now, gives K in the pass line, no setting touched. Missing (e) for cost: "passed at one speed", nothing more. Streak spacing is reported (about 100 wall units), no mark.

## 4. Cost
**Budget, my choice, to be confirmed:** the whole benchmark in 30 days on 8 machines of 4 cores, 23 000 core hours. About 95 cases, 8 solves each (two starts; two grids, the tighter and the finer solve): 760 solves. So **30 core hours per solve on average**, and most rows are not low speed: pipes go up to Re 10 million.
Allowed cost of the solve at Re_tau 180, if cost grows as Re_tau to the power p (Re_tau of cases with none on file set to 500, rough):

| p | 0 | 0.5 | 1 | 2 | 3 |
|---|---|---|---|---|---|
| core hours at Re_tau 180 | 30 | 13 | 2.4 | 0.01 | none |

- **Pass:** at or below the table for the form's own p. **Stop: above 30 core hours at Re_tau 180, whatever p is.** Between: no wall solve until the grower gives a cheaper way to solve the *same* equation.
- **On paper first:** kept numbers x operations per step x steps (settling plus averaging long enough for the noise line) x draws, at 1e9 operations per second and core. An estimate within three times of the line is timed on ten steps before anything is decided.
- **A stop here is "parked: too dear", never "wrong".** Exact simulation must fail this mark and the 1-D reference models must pass it; both are right to do so.
- Section 3 needs about ten solves at Re_tau 700. Its cost is stated beforehand; above 500 core hours it isn't started.

## 5. What nobody in the round is shown
- Scores, `distance.md`, `run*/`, sealed and vault files, the two final-check rows, the injection flow, `data/homogeneous_shear_stationary`, and all sealed records of the small box and of the uniform-shear run.
- The exact runs of section 2 until each form's number is committed; which cards are controls.
- **Not to be used by growers, though public:** rotating, curved, rough, Couette and annular rows and the spreading rates of jets, wakes and mixing layers. They may refute later, once, after the formula is committed; they choose and support nothing.
- Shown to all: this page. Whoever knows a published number says so on the card.

## 6. Order and stops
1 then 4 on paper, then 2, then 3. A kill stops a form; "between" goes on, with the word carried along. A form needs a pass or between in every line of 2 that applies, and a pass in 3.1 to 3.4, to go to a judge.

## 7. Not settled
1. **Who may run the exact partner of 2.4 and 2.5.** It is a simulation, small as it is; this round sends those to the owner. Without it, box forms have *no answer* in stage 2.
2. Whether the wall lines may go below Re_tau 700 to save cost. At 350 the window is nearly empty, so I say no; no cheaper wall number is known to me.
3. The standing entry exam (E1 to E3) binds forms that give normal stresses, and these do. It uses Couette flow; when it is applied is the coordinator's decision.
4. The rotation line 1.7 and all other U* rows wait for a ruling. The budget in 4 is a choice.
5. Not checked: the papers behind 2.1 to 2.3 (taken from the memory page), the restricted model's own window, anything marked "from memory".
