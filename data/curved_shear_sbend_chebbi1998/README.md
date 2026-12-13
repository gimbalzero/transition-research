# Uniformly sheared turbulence through an S-bend (Chebbi, Holloway & Tavoularis 1998; AGARD case HOM28)

Chebbi, B., Holloway, A. G. L. & Tavoularis, S. (1998), The response of sheared turbulence to changes in curvature,
J. Fluid Mech. 358, 223-244. Files are from the AGARD AR-345 database (Jimenez et al. 1998, A selection of test cases
for the validation of large-eddy simulations of turbulent flows), chapter 3, case HOM28:
https://torroja.dmt.upm.es/turbdata/agard/chapter3/HOM28/ (downloaded 2026-12-13, unchanged).

- `HOM28A.DAT`: curvature parameter `S = (Uc/Rc)/(dU/dn)` against `s/h` for the negative-entrance (NE) and
  positive-entrance (PE) configurations (the paper's Fig. 4).
- `HOM28B.DAT`: normal stresses and shear stress over a fixed reference energy against `s/h`, negative entrance (the
  paper's Fig. 6).

The paper itself has not been obtained; the tunnel's strain per unit `s/h` is not in these files.

Used by: `reports/turbmom_ops/first_principles/fp16_sbend_predict.py` and `fp17_sbend_compare.py` (owner sandbox, blind
test LOOP12).
