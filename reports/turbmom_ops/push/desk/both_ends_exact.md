# Exact values for E4 and E5 of the round on both ends (the desk, Yrsa, 30 December 2026, 09:56 UTC; before any rival has pushed an equation)
Asked for by `push/both-ends/brief.md` (e9d3a257), section 4. No rival's page or branch was opened. **All eight cells stand,** trio 3 with U1 among them; so E5 is read.

## What the number is
Settled, weak exchange, first order beyond pairs, no mean flow, every wave's second moments held, white stirring. Loss of a wave k²; averages <u_i(k) u_j(-k)> = U(k) P_ij(k), P_ij = delta_ij - k_i k_j/k². Trio of waves x, y, y - x, coupled by the fluid's own equation.
- U1(k) = k² exp(-k²), U2(k) = exp(-2k). Trios (x; y): **1** (1,0,0; 1,1,1), **2** (1,0,0; 0,1,0), **3** (1,0,0; 0,0,3), **4** (2,1,0; 0,2,1).
- P = the energy the trio hands to its three waves at leading order (pairs), a list of three numbers that add to zero. X = the first correction to that list.
- One more partner: the waves q and -q with |q| = s get the energy U, every other wave keeps its own from U1 or U2. **w(s) = half the change of X per unit of U, averaged over all directions of q, read along P: w = (dX.P)/(P.P)/2.** X is linear in U here (checked).
- *Small partner (s large):* by hand each leg gets the loss k² U/(5 s²), so -5 s² w goes to 1. *Large partner (s small):* w goes as s²; the coefficient is the limit of w/s².

## E5, much larger partner: w/s²
| Trio, spectrum | s = .1 | .03 | .01 | .003 | **limit s to 0** | 2% of it |
|---|---|---|---|---|---|---|
| 1, U1 | -.20377 | -.20699 | -.20728 | -.20731 | **-.20731** | .0041 |
| 1, U2 | -.24020 | -.24423 | -.24458 | -.24462 | **-.24463** | .0049 |
| 2, U1 | -.28084 | -.29635 | -.29774 | -.29790 | **-.29792** | .0060 |
| 2, U2 | -.51921 | -.53040 | -.53139 | -.53150 | **-.53151** | .0106 |
| 3, U1 | +.32444 | +.32802 | +.32833 | +.32837 | **+.32837** | .0066 |
| 3, U2 | +.01288 | +.01269 | +.01267 | +.01267 | **+.01267** | .00025 |
| 4, U1 | -.07795 | -.07718 | -.07711 | -.07710 | **-.07710** | .0015 |
| 4, U2 | -.05213 | -.05209 | -.05209 | -.05209 | **-.05209** | .0010 |

## E4, much smaller partner: -5 s² w
| Trio, spectrum | s = 10 | 30 | 100 |
|---|---|---|---|
| 1, U1 | 1.01237 | 1.00153 | 1.00014 |
| 1, U2 | 1.00964 | 1.00121 | 1.00011 |
| 2, U1 | 1.02862 | 1.00335 | 1.00030 |
| 2, U2 | 1.00855 | 1.00103 | 1.00009 |
| 3, U1 | 1.00231 | 1.00134 | 1.00013 |
| 3, U2 | 1.01285 | 1.00245 | 1.00023 |
| 4, U1 | .99542 | 1.00010 | 1.00002 |
| 4, U2 | 1.00481 | 1.00134 | 1.00013 |

At s = 10 the band is 2% of these numbers, at s = 100 it is 2% of 1.

## How a form will be read (fixed now)
- Same definition of w, same trios, spectra and loss, by the form's own equation at the same order. Directions by the quadrature below; two resolutions of everything the form's program has.
- **E5:** w/s² at s = **.1 and .03** (first text: .03 and .01; changed 30 December 2026, 10:12 UTC on the known cases, before any form, [why](both_ends_door.md)), taken to s = 0 with the error going as s², against the limit above. Within 2% in every cell: met. A cell where the *form's* number moves by more than 2% between resolutions is refined, and if that doesn't end within the hours, it reads "not settled", not "missed".
- *The power first:* a form whose w doesn't go as s² fails E5 with that said (pairs: w goes to a constant).
- **E4:** s = 10 and 100, as in the table. All eight cells. Misses are given with size and sign.
- A form that gives w only for each leg is read along P as well; the three legs are in the log.

## How the numbers were made, and how sure they are
1. *Method.* The stationary moment equations solved in algebra: trio at first order, connected foursome, trio at next order. No time step. Program: `ragnborg_ladder.py.txt`, written by the judge of version 9's page (Ragnborg) as a check of that page; driver `both_ends.py.txt`, log beside it.
2. *Directions.* Gauss points in the cosine times even points in the angle: 6 x 12, 8 x 16, 12 x 24, and 12 x 24 on another axis. They agree to six decimals, at s = 10 in trios 3 and 4 to 3e-5. So every cell stands far inside 2%.
3. *A second code.* Version 9's own program (lines and loop, with a time grid) at s = .3 and .1, on 240 directions shared by both codes, time grid taken to zero from 600, 1200 and 2400 steps: agrees in all eight cells within 4e-5 (`codecheck.log.txt`). On those random directions the values themselves are off by up to a factor of two in trio 3; that is the directions, not the code.
4. *Earlier numbers:* the judge's table in `weight.md` (-.21, -.25, -.30, -.53, +.33, +.01, -.08, -.05) is this one, rounded.
**Since then (30 December 2026, 10:12 UTC)** the second code, mended, agrees at s = .1, .03 and 10 in all eight cells within .3%, on Gauss directions ([door](both_ends_door.md)). Not checked by it: s = 30 and 100, where the values rest on one code and on the hand value.
**Screen-grade by project rules;** test points, no result about a flow. The trios, spectra, sizes, loss k² and the reading along P are choices of the round, forced by nothing.

**The four known cases came out as they must:** [both_ends_door.md](both_ends_door.md).
