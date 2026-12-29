EXAMINER REPORT  mode=EXAMINE  commit=f21b322
Ragna. All four breaks are confirmed, and so is point 3. Own programs from the cards' equations; the growers' programs were not opened. No wall-flow or scored solve (count 0). About 10 core-minutes.

| point | line | what I got | margin | verdict |
|---|---|---|---|---|
| 1 R, t^3 term | exact energies are even in t | analytic t^3 per wave (.77,-1.92,-3.68,-3.22,8.05); noise-free renewal solve, h=.004: (.76,-1.89,-3.63,-3.18,7.95) | nonzero; 2 ways agree to 2% | confirmed |
| 1 R, strong third (5,1,1,6,6) | max energy error > .3 | 22 of 27 nets, median .86 (pairs, same k: median 1.19). Net (1,2,2): 1.10, 1.12 (two steps/sizes), cohort way 1.02; pairs 1.27 | about 3x line | confirmed |
| 2 G, negative energy | < -.1 | seven-wave net, start (5,1,1,0,0,0,0): -4.15 to -4.21 at h=.04/.02, N=4000/12000; start (5,1,1,1,1,1,1): -.65, -.65, -.96. Exact stays positive; 15 of 16 random seven-wave nets go below -.1 | 6x or more | confirmed |
| 3 lone trio moves energy | > .5 of 5 units; mean rate -> 0 | moved 1.63-1.77 when the loud wave has the largest coupling (quadrature of the exact period, no steps; time integration agrees to .02); only .09-.28 when it has not; mean rate falls as 1/T | 3x | confirmed (not for every trio) |
| 4 F1, velocity carried | E'' off > 20%; impulse makes energy from equal | first shell, form/exact: 1.50 (9 waves), 1.46 (13, k^-4). Impulse, equal energies: total E'' +72 (9), +184 (13), exact 0. Wick sum and two-step field sampling (N=8000/32000) agree | 30 points over line | confirmed |
| 5 F3, frozen swirls | cloud >= 2x paths, late | variance ratio at t=80: 3.6, 3.5, 2.8 (three spectra); at 320: 7.2, 4.6, 3.5. Two steps/mode numbers/sizes | variance: 1.4x line or more | confirmed, see remark |

**Separately.** Identity (k^2-W^2)E = sum C S: by hand it holds (k^2 E = sum C_a^2 E_b E_c; subtract W^2 E and collect). Seven-wave net, 400k samples: agrees wave by wave to .02. Shared wave with private partners: swings and does not decay, as said. W=1.049; cos Wt = .50,-.50,-.49,-.51,-.48,1.00 at t=1,2,4,8,16,24; 64 partners .49,-.51,-.48,-.48,-.35,.48; 256 partners .48,-.52,-.48,-.52,-.43,.85. The late loss shrinks with more partners. Only for W^2>0.

**Verdicts.** R, G, F1, F3: FORM DEAD on these lines. Ideas A and B: PARKED, not CORE DEAD (no exact result contradicts either core; no three differently built forms failed for one reason; F1 and F3 share "the carrier is independent", which is two). By check.md's rule (1, 2, 4, 5 confirmed) no form lives.
Worth another look if: A, someone derives what ends the third partners' memory and it keeps energies positive; B, a carrier rule keeps what is carried and the carrier dependent without being a pair closure.

**Broken only by how written?**
- R, the t^3 half: yes. It comes from the constant restart rate; a rate that grows with age (the card's own k^2 x age) removes it. That does not save R: the same variant is above .3 on 23 of 27 nets.
- G: no. Nothing on the card says what would stop B growing when W^2<0.
- F1: no. The writings disagree with each other, and the ratio is not one number (13 waves, shell 2 loud: .93 to 1.25; k^-4: 1.46), so no rewording or common factor mends it.
- F3: no. Independence is the claim.

**Cautions on the lines** (not changed; the caller should know).
- Point 1's two halves also hit a published closure in use: eddy-damped quasi-normal has the same t^3 term, and my pairs comparator is above .3 on 23 of 27 nets. So R's death says "no better than what exists by this line", not that it is worse than pairs (it is usually better here).
- Point 5: from memory, not run, direct-interaction-type closures also miss trapping in frozen 2-D fields; this line may fail them too.
- Point 5 reading: "3 to 4 times" and my 2.8-3.6 are ratios of mean square spread. In rms distance they are 1.7-1.9 at t=80 and 1.84-2.7 at t=320; the broad spectrum (1.86) stays under 2 there. "Twice as far" is met on the card's quantity, not on every case in distance.

**What was unclear, and assumed.**
- A gives no couplings or wiring. I used (1,-.6,-.4) in all 27 placements for two trios, and random couplings on the seven-lines-of-seven-points net. My error sizes are therefore not the card's.
- G: one copy of each trio with its own B on each member (complex Gaussian, drawn once), W^2 from the current ledger. On the 27 two-trio nets G never went below +.47: negative energies need the seven-wave net.
- F1(a): "dye then projected" has two readings. du/dt=-P(v.grad u) gives the card's behaviour (zero at equal energies) and is what the table uses. Carrying an unprojected dye and projecting afterwards destroys energy at equipartition (total -45), also a fail. (b) and (c) are the same law identically.
- F3: spectrum not given; used one ring (k=1), a narrow band, and k^3 exp(-k^2), each with unit velocity variance per component.

**Known answers passed first.** Lone trio: R (both ways) and G equal the exact ensemble within .04; equal energies stay put; carrier = carried gives Navier-Stokes to 1e-15; cloud and paths agree at short time.

**Not checked.** The other figures on both cards (pairs/G tables, many-weak-trio energies, F4, the seed laws, the literature claims); whether G's runaways (ledger to -1e8 and worse on most seven-wave nets) converge in step, only that the sign break comes before; novelty; losses or stirring; anything in shear, walls or rotation.
