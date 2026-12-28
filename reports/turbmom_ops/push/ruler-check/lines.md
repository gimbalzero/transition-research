# Lines: how much do solved steady states move when the limit's ruler changes? (Wunhild, examiner; written before any solved state was computed with another ruler)
**Status:** lines only. Read at 270bd6d.

## Known beforehand
- An auditor's own program (`judge/push_solved_averages_audit.md`): N1, 5 motions, nu .005, solved anew with the R-measure: R moves by .21, survivor of (1,0) .027 (energy ruler .069), growth +.19. **So in one held cell I expect "shows".** Open to me: a second hand on that, other nets, R^1/2 and F, and above all cells where the memory ends by itself.
- The energy ruler can hold a motion that L lets die, the R-measure can't (same audit).
- By hand: the limit acts from age 0 only where F + X has a negative direction. Without exchange, with positive stirring, no ruler acts and all agree. So the choice enters only through the exchange, and through h later on.
- What I ran before writing this: the cap maps on random matrices, and the controls below **on made-up states or made-up problems only** (`logs/capcheck.log.txt`, `logs/ctrl_madeup.log.txt`).

## Equations
Closure as in push/held-trios (linear motion + h, true wall pressure, main flow held, total stirring .3):

    dG/da = (L - h - Q Lam) G,  G(0) = 1,  Lam >= 0,  Lam (R - G R G^H) = 0,   0 = L R + R L^H + X[G,R] + F,   X = Y + Y^H

h's rate and Y as there. **Rulers:** Q = 1, R^1/2, R, and Q = F_all = F + Y_gain + Y_gain^H (stirring plus the exchange's gain integrated to the last age: the pushes a swirl gets from strangers in the steady state). A factor on Q changes nothing.
*Is F_all clean?* In a steady state with a settled exchange: yes, as a fixed point (Q comes from the last march; at the end the two must agree to 1e-3). It must be positive: checked each round; where it isn't, F is left out of that cell and that is said. Were an exchanging trio held, it would carry a last age; no such cell is used.

## Cap map and why it is right
After each linear step W = G R^1/2: nearest X with X X^H <= R in |Q^-1/2 (X - W)|. With X' = Q^-1/2 X it is the energy cap for R' = Q^-1/2 R Q^-1/2 (routine of push/solved-averages); for Q = R it is clipping the singular values, exact. Second routine, my own: X = (1 + Q Lam)^-1 W, Lam >= 0 by ascent of the dual.
Shown on 40 random complex 6x6 cases a ruler: |R^-1/2 X| <= 1 to 4e-15; none of 400 allowed rivals nearer; the X of a wrong ruler *is* beaten (by 5% or more of the distance); the two routines agree to 1e-6; as the step falls tenfold the removed rate becomes Q times a Hermitian, non-negative matrix.

## Programs
Reused as they are: `mine.py`, `solved.py`, `age.py`, `true_pressure.py`, `two_h.py` of push/held-trios (march, exchange, iteration, tables). Mine: `rulers_solve.py` (rulers, both cap routines), the drivers. So this is a second hand on rulers, not on the closure's coefficients.

## Cells
| | net, motions, nu | with the energy ruler (known) |
|---|---|---|
| E1 E2 | N1 4 .002; N2 4 .002 | memory ends |
| E3 E4 | N1 4 .005; N2 4 .005 | ends (E3 only just) |
| E5 E6 | N1 5 .002; N2 5 .002 | ends |
| H1 H2 | N1 5 .005; N2 5 .005 | (1,0) held |
| H3 | N1 6 .002 | (1,0) held |
| H4 | S2 4 .005 | (1,0), (2,0), (3,0) held, exchanging nothing |

Order: H1, E1, E3, E2, E5, H2, E4, H3, E6, H4. What time doesn't allow is listed as not run. Each at a base step (<= .125 and <= 1/16 of the shortest lifetime) and half of it, every state solved anew.
**State found:** residual <= 1e-4 at its last age T, <= 1e-3 for the same R marched to 4T; every R > 0; energy sum over trios <= 1e-10. T = 8 longest lifetimes (16 if a wave is held). Otherwise "no state", no reading.

## Read
Between any two of the rulers, |A - B| / |A of the energy ruler|, all waves and worst wave: **dX** (exchange), **dR** (averages). Also energy by wave, survivors at 4T, waves held (survivor > .01 at 4T and at least half of that at 2T), growth of L - h.
**R held:** the energy ruler's state, marched with each ruler: dXh. Reported, with the same numbers as lines, as a separate question.

## Lines
Per cell, largest over the pairs of rulers:
- **THE CHOICE SHOWS:** dX > .05 or dR > .05 (all waves), or either > .10 in the worst wave; at both steps.
- **DOESN'T SHOW:** dX and dR <= .02, and <= .05 in the worst wave; at both steps.
- **NO DECISION:** the rest; also if the change between the steps in the deciding number is more than a third of its distance from the line it has to clear.

*Reason:* 5% is about the spread of good measurements of such quantities, so beyond it the free choice could decide something; 2% is this project's own limit for a converged number. Between, a small net can't say. These are the numbers of push/held-trios, question B, taken over and not chosen by me after a look.

**For the claim "solved states don't depend on the ruler":**
- *Contradicted* if one cell SHOWS, confirmed there with the second cap routine, and a cell on another net or with another number of motions SHOWS too.
- *Holds on these nets* only if every solved cell reads DOESN'T SHOW, with two nets, two viscosities and two numbers of motions among them.
- Otherwise no decision. **Said apart for the E cells and the H cells**, since one is expected and the other isn't.
- *The end of memory depends on the ruler* if the set of held waves differs between rulers at both steps.

**Would it kill a model that works?** A closure whose limit rarely acts passes. One where the limit is a real and rightly chosen part of the physics would read "shows": that is no fault, only a statement that the choice matters and needs a reason. "Shows" is not "wrong", "doesn't show" is not "right", and no spread here is an error bar.

## Controls
- **C1, must read "shows"** (made-up, demonstrated before it was written here): state II, N1, nu .002, 3 motions, averages held, T = 12, energy ruler against R. It read dX = .165, worst wave .184 at step .125, and .158, .179 at half of it. It is run again with the final programs and must read SHOWS.
- **C2, must read "doesn't show":** H1 and E1 solved with the energy ruler from another start (II instead of I).
- **C3, the solved path must be able to move:** H1 with ruler R has to give the auditor's .21 within .15 to .27, and a survivor of (1,0) of .027 within .02 to .035.
- *One wrong: stop, void.*
- **Weakness, said now:** C1 tests rulers, march and reading with averages held, not the solving. I tried two made-up *solved* problems for that and neither has a solution I could find: a stirring built so that state II is steady (it comes out indefinite), and an extra growth in L (blows up or empties). C3 is the stand-in; it isn't made up and its answer is known from another program.

## Can't be said with this
Which ruler is right; anything on a real flow, finer nets, more motions, a mean flow that answers; whether R^a with other a, or rulers outside the quadratic family, stay inside the range seen.
**Printed:** relative changes, survivors, growths, residuals, yes/no. No bulk velocity, friction, mean profile, stress-to-energy ratio.
**My guess, for the record:** H cells .1 to .5. E cells .02 to .1, falling with viscosity, since the limit still works at early ages when the partners are alive.
