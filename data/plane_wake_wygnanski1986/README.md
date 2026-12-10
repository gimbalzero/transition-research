# Wygnanski, Champagne & Marasli 1986: small-deficit plane wakes behind different bodies

Source: I. Wygnanski, F. Champagne & B. Marasli, "On the large-scale structures in two-dimensional,
small-deficit, turbulent wakes", J. Fluid Mech. 168, 31-71 (1986), doi:10.1017/S0022112086000289.
The PDF was supplied by the owner and is kept in data/sources/ (gitignored, not redistributed).
`table2.csv` was transcribed from the text of table 2. The momentum-check column W0*Delta0 reproduces the
paper's values, which confirms the transcription.

Definitions (paper section 3, figure 1, eq. 4.1):
- u0 = centreline velocity deficit; L0 = half-width at half deficit (f(1) = exp(-0.637-0.056) = 0.50).
- u0/U_inf = W0 ((x-x0)/theta)^(-1/2); L0/theta = Delta0 ((x-x0)/theta)^(1/2).
- This repository's spreading parameter is S = (U_inf/u0) dL0/dx = Delta0/(2 W0). The paper itself names
  Delta0/(2 W0) as the quantity that "varies by 43% between the solid strip and the symmetric airfoil"
  (section 4.3).

Ranges, x/theta 100-2000, Re_theta 650-3200, u0/U_inf 0.03-0.15:

| Set | S = Delta0/(2 W0) |
|---|---|
| Circular cylinders, 4 cases, Re_theta 1360-5900 | 0.0805-0.0828 (mean 0.082) |
| Screens, 30/45/70% solidity | 0.077 / 0.080 / 0.090 |
| Solid strip | 0.072 |
| Flat plate | 0.087 |
| Symmetric airfoil (30% thick) | 0.103 |
| Flat plate, trailing-edge flap forced | 0.103-0.145 |

Paper's findings used here:
- The mean deficit shape is universal (eq. 4.1), but the spreading rate and the stress level are not: they
  depend on the generator through large coherent structures that persist in the far wake (sections 4.2-4.3).
  Shear-stress profiles scale as the momentum balance requires (eq. 4.8, figure 11).
- Centreline/peak u' ratio 0.76 (strip) to 0.9 (airfoil), correlated with the spreading rate.
- Fitted cylinder constants W0 = 1.75, Delta0 = 0.287.

Consequence for scoring: a closure with no memory of the generator predicts one value of S. The unforced
data span S = 0.072-0.103 (+-18% about 0.087). This range is consistent with Moser, Rogers & Ewing 1998
(DNS 0.060 unforced, 0.105 weakly forced; data/plane_wake_moser1998). A fair wake target is this range,
not one point.

Note (Result 70): the paper gives no per-generator v' or w'. Only u'^2 (g11, figs 7-9) is shown, for three
generators (solid strip, 70% screen, symmetric airfoil). So phi = v'^2/k cannot be formed per generator.
