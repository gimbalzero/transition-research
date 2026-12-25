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

---
## Result

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_heat_flux_box.py`.

| | Mark | H0 conduction only | H4 the fluid's own memory |
|---|---|---|---|
| 1. Total flux at R_lambda 176 | 0.60 to 0.80 (measured 0.70) | 0.50 **FAILS** | **0.69 holds** |
| 2. Compensated spectrum at R_lambda 585, k eta 0.005 to 0.02 | 1.2 to 1.9 (read as 1.5) | 1.59 holds | 2.12 **FAILS** |
| 3. Similar state; grids | 10%; 2% | hold | hold |

**Neither form passes both**, so by the rule above neither stands as a heat rule.
- H4 has the temperature constant (0.76) and the total flux; its flux spectrum is 40% above the reading, 12% above the upper mark. H0 has the plateau and misses the other two (0.337, 0.50).
- The flux at R_lambda 585 is 0.72 (H4); the simulation's G4, whose spectrum gives mark 2, has 0.45 where its three other runs have 0.68 to 0.71, and was averaged over 2.3 turnovers. Mark 2 may lean on a poor average. That was known when it was set, so it doesn't lift the failure; a better source is being looked for.
- As the forms said, there is no plateau: the compensated spectrum rises from 1.7 to 2.9 between k eta 0.005 and 0.05.
- First version of check 3a failed through a wrong power of k in the comparison itself; corrected by dimensions, the results didn't move.

**May be said:** in round turbulence at Schmidt number 1, one memory for momentum and heat, nothing put in, gives the measured temperature constant and the measured total heat flux, and a flux spectrum in the middle sizes that is too high against one simulation. **Not said:** anything about walls, shear or Pr_t.

**Source found afterwards.** Watanabe & Gotoh 2007 print the constant: 1.50 +- 0.08 (spread over k eta 0.0085 to 0.023), R_lambda 585, so the reading was right and H4's miss stands. The same run was averaged over 1.2 turnovers only, and the authors say that the constant still rises with R_lambda, about as
R_lambda^0.22, and isn't universal yet. That fits the slow approach the forms predict; it doesn't show which form is right. Total flux elsewhere: 0.68 to 0.79 at R_lambda 28 to 84 and 0.54 at 185 (Overholt & Pope 1996, Pr 0.7, arithmetic by our source finder).
