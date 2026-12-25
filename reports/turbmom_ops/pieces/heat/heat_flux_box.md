# Heat flux in a finite range of sizes (Gideon, 2026-12-25)

**Pushed before the program is written.** Screen-grade. Written after the [first test](memory_of_heat.md): C_F of the endless range can't be compared with a simulation, by the forms' own account. This is a new test, made after a miss; the old mark stays failed.

**The flow.** Round steady turbulence stirred at wave numbers 1 to 2, nothing larger than k = 1, a uniform mean temperature gradient G, Schmidt number 1: runs G1 (R_lambda 174) and G4 (586) of Gotoh & Watanabe, Table 1.
**The computation.** Energy spectrum and velocity memory from Kaneda's equations as in `turbmom_v2_lra_box.py`, stirred evenly over 1 to 2, viscosity set to the R_lambda. Then the balance of the heat-flux spectrum is linear and solved once per form: H0 (conduction only) and H4 (the fluid's own memory).
H1 and H2 are not run: H1 belongs to the 5th form, whose Ko misses; H2 missed mark 1.

## Targets and marks, fixed now
| | Measured | Mark |
|---|---|---|
| 1. Total flux q/(G u' L), L = (3 pi/4E) int E/k | 0.70, 0.71, 0.68 (G1 to G3); 0.45 in G4, averaged over 2.3 turnovers only | **0.60 to 0.80 at R_lambda 174** |
| 2. Compensated flux spectrum at R_lambda 586, mean over k eta 0.005 to 0.02 | 1.5 | **1.2 to 1.9** |
| 3. Program: sum of the transfer as in the first test in the limit of a long range (within 10% at the fitted slope), two grids within 2% | | needed |

- A form that misses 1 or 2 is out as a heat rule in round turbulence.
- 15% in mark 1 is for the simulation's scatter and because its lowest shells hold few waves; the program has a continuum. 25% in mark 2 is for the reading and the short average of G4.
- **Said beforehand:** the total flux sits in the largest swirls, which are stirred by hand, so a pass says little about the memory at small sizes. Expected: H4 above H0, both nearer the simulation than their endless-range values.
