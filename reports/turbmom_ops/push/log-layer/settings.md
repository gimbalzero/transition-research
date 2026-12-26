# What is fixed before the first solve of form 1c (conditions C5 to C8; Honorine, 26 December)
Written before any solve of 1c. **Not complete:** the lines marked OPEN are filled in, and this page committed again, before the first solve. Program: `src/turbmom/loglayer.py`, `loglayer_rounds.py`.

## State r* and the starts
- r* = the state of `made_up.md` T3 with the T2s fields, strength s = 1 (`checks/k7.py`, `state`). It is full rank, positive, slips at the wall, and solves nothing.
- Starts at every B: **3 r\*** and **0.3 r\***. Both have one shape; if they meet, that is "same state from two starts of one shape", no more.

## Equation and rounds
- Viscosity y/B, U = ln y, velocities in V; kappa² = I + 1/B is formed after a state is settled.
- One round: h, A, G with the cap, gain and loss are formed from R; then R is renewed from E1 with F, S and G held and R implicit everywhere, plus (R - R_old)/dt. dt = 1 (in 1/(k V)), whole step taken. If I swings without falling for ten rounds, dt is halved, once, and that is written down.
- On the way h is repeated twice a round from the last round's h. **Settled counts only after h has been repeated, for that very R, until it changes by less than 2e-3.**

## Settled (C8), as programmed in `Rounds.measure`
Cells: each direction of the net times 14 bands of ky (edges 0, then 13 even in ln from 0.05 to 50, then endless).
- |residual of E1| summed over cells < 0.5% of production; production = 2 I.
- In every cell carrying over 1% of the stress: |residual| < 1% of that cell's own gross gain.
- I changes by under 0.5% over the last five rounds. At most 60 rounds.

## Negative averages (C6)
- **No step holds R up.** E1 is solved as it stands; a negative R stays in R, in the partners' averages and in the loss.
- In the cap: motions of R below `border` times its largest eigenvalue, negative ones included, are taken out of the memory at age 0 and stay out. On the rest the cap acts as written (G R G^H <= R). `border` = 1e-6; changed to 1e-5 once. It is numerics.
- Printed for each direction: lowest eigenvalue over the largest; the lowest energy of a test motion at each height over the local energy. "Settled, not possible" only under C6's own conditions.

## Slow partners
One factor q(x) = x²/(x² + c²) on each height of each partner's R, and on R of the wave itself in the loss, c = 3 y0, so that a trio is dropped as a whole (K5: 0.4% of the transfer left over; with the partners alone, 57%). The same factor on R in h. Halved once together with y0.

## Ages (C7) and c'(0)
- Leftover = trace(G R G^H) / trace(R) at the last age, by direction. Above 1e-3: last age 1.5, then 2.25 times longer. From the ruling on memory: every settled state again with 2 and 4 times the last age and with half the age step.
- **c'(0)**, by direction, for u and w (`Rounds.slow_shear`): with phi = 1/(1 + (y/a)^4) and u_b = ln(y/a)/(1 + (y/6a)^4),

      c'(0) = Re < phi, int dtau S(tau) u_b >       (= stress over b, averaged where phi falls; ky = a much below 1 and above the cut)

  read at a = 0.1 and 0.2, with and without 1/B added. Tested on a viscosity e y alone: 0.0489 to 0.0494 for e = 0.05. Negative counts only if it is so at both resolutions by more than their difference.

## Nets and ages for B = 100
OPEN until the timing and K2a, K3, K4 on these very nets are in. Provisional, given to Eudoxie (K4) at 12:13 UTC:

| | d | step | y0 | y1 | directions | dp | far | fine | ages |
|---|---|---|---|---|---|---|---|---|---|
| coarse | 0.14 | 0.7 | 0.01 | 60 | 7 | 0.1 | 0.09 | 0.75 | first y0, step 0.3, to 12; clock first 0.05, to 12/y0 |
| fine | 0.1 | 0.5 | 0.01 | 60 | 10 | 0.07 | 0.065 | 0.75 | step 0.21, else the same |

plow = lowest row, crowd 1. y1 was 40 until 12:35: K4 missed there (loss at ky 16.9 off by 1.4 to 1.5%), because the taper of what memories answer near the top of the net reaches the waves that take the loss; with 60 gain, loss and h hold to 0.21% (`checks/k4_eudoxie/result.md`, on made-up fields, before any solve). A net that misses K2a, K3, K4 or K5 is not used. Second resolution: heights, directions and ages each 1.4 times finer. Then once with the directions near k_x = 0 at least twice as fine.

## Every solve is listed here, stopped ones too
1. **26 December, 16:53 to 17:03 UTC, by mistake:** closure *without* the cap (not form 1c), no push, B = 5, rough net (0.24/1.2, y0 = 0.01, top 20, 3 directions), cut 0.03, nine rounds from the made state of K2b set 30% off, started from `k2b.py` as it was before 39ae74f. Broke the plan's rule; cause and mending in `notes.md`, 17:11. Log `checks/k2b_return_off_wrong_push.log`. Nothing may be concluded from it.
   **Decided by the coordinator, 17:12:** it stays listed as a breach, the part of its log without a push is quoted nowhere (the known state of K2b was made in the first part, push on, which is sound), it isn't repeated, and no setting for a later solve without a push may be argued from it. Honorine saw its end, so somebody else sets those (starts, nets, B, ages, rounds); what is fixed above for them was committed before (39ae74f and earlier).

Form 1c, with the cap: none.
