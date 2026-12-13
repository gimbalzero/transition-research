# Homogeneous turbulence under strain, rotation and shear: seven cases of the AGARD AR-345 database (chapter 3)

Files are unchanged copies from the database of Jimenez, J. (ed.) et al. (1998), *A selection of test cases for the
validation of large-eddy simulations of turbulent flows*, AGARD Advisory Report 345, chapter 3 (homogeneous flows),
https://torroja.dmt.upm.es/turbdata/agard/chapter3/ (downloaded 2026-12-13). The case descriptions are the data
sheets of the report (https://torroja.dmt.upm.es/turbdata/agard/docs/AGARD-AR-345.pdf; not committed).

| Directory | Flow | Source | Contents |
|---|---|---|---|
| `HOM05/hom05a.dat` | Grid turbulence, transverse plane strain `dU2/dx3 = dU3/dx2 = D = 15.8 /s` | Leuchter & Benoit (1991), Eighth Symp. Turbulent Shear Flows, Munich; Leuchter (1993), ONERA report 15/1145AY | `x`, `Dt`, `U`, `u^2`, `v^2`, `w^2`, `vw`, `eps`, three length scales; 13 stations |
| `HOM12/hom12[a-d].dat` | Axisymmetric contraction without and with solid-body rotation | Leuchter & Dupeuble (1993), Ninth Symp. Turbulent Shear Flows, Kyoto; Leuchter (1993) | `x`, `D`, `Omega`, `U`, `u^2`, `v^2`, `q^2`, `eps` |
| `HOM14/hom14a.dat` | Solid-body rotation plus plane strain, `Omega = 2 D` (elliptical flow) | Leuchter, Benoit & Cambon (1992), Fourth European Turbulence Conf., Delft | as HOM05; 22 stations over one period |
| `HOM20/hom20a.dat` | Transverse shear `dU3/dx2 = 34 /s` from rotation plus plane strain | Moulin, Leuchter & Geffroy (1989), Seventh Symp. Turbulent Shear Flows, Stanford; Leuchter et al. (1990), Third European Turbulence Conf. | as HOM05; 13 stations |
| `HOM24/velocity.dat`, `length.dat` | DNS of homogeneous shear from isotropic turbulence | Sarkar, S. (1995), J. Fluid Mech. 282, 163-186 | `St`, `K`, `eps`, `b11`, `b22`, `b12`, `SK/eps`, `Re_lambda`; integral scales |
| `HOM25/moonlee.dat` | DNS of homogeneous shear at high shear rate | Lee, M. J., Kim, J. & Moin, P. (1990), J. Fluid Mech. 216, 561-583 | one-point statistics and budgets at `St = 0, 2, ..., 16` |
| `HOM26/hom26[ab].dat` | Developed uniform shear flow through a two-dimensional contraction | Sreenivasan, K. R. (1985), J. Fluid Mech. 154, 187-213 | `x1/h`, `Uc/Uco`, `S/So`, three normal stresses and `-u1u2` over `Uco^2` (x 10^4) |

Notes for users of the files:
- HOM05, HOM14, HOM20: laboratory axes, `x1` along the duct; `eps` is not measured but evaluated from the energy
  balance (formula in each header).
- HOM26: the report warns of inconsistencies in the published shear-stress plots of the paper.
- Units are in the headers. Nothing has been converted.

Used by: `reports/turbmom_ops/first_principles/lineC_blind_battery/` (blind tests LOOPC2 to LOOPC7; screen-grade).
