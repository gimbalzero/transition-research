# EB-RSM against a published rotating-channel solution of the same model

Committed before any of these cases was solved. Verification of the solver (and of my reading of the model), not of the
model against a flow.

**Source.** Manceau (2015), Figure 8 (HAL author version, p. 15): u_tau on each wall over the non-rotating u_tau0, the
"reference model", spanwise-rotating channel at Re_b = U_b h/nu = 2500 and 7000, Ro = 2 Omega h/U_b. Not B1D rows (the
rows are at Re_b 30000 and 31600). **Reading:** from the vector paths of the two solid black curves (the copyrighted
figure and the PDF are not committed, so this step cannot be replayed from the repository); axis ticks give 0.1 in the
ratio and 0.5 in Ro; the reading is good to about 0.005.

| Re_b | Ro | anticyclonic (unstable) wall | cyclonic (stable) wall |
|---|---|---|---|
| 2500 | 1/6 | 1.172 | 0.690 |
| 2500 | 0.5 | 1.212 | 0.724 |
| 2500 | 1.5 | 0.850 | 0.653 |
| 7000 | 1/6 | 1.097 | 0.595 |
| 7000 | 0.5 | 1.078 | 0.573 |
| 7000 | 1.5 | 0.603 | 0.457 |

**Pass line:** every one of the 12 ratios within 0.02 of the value read, with the model's own u_tau0 at Ro = 0. A point
without a converged solve is a miss. A miss is reported; no constant or setting is changed to close it.
