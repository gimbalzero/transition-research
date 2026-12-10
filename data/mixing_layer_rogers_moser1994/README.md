# Rogers & Moser 1994: direct simulation of a self-similar turbulent mixing layer

Source: M. M. Rogers & R. D. Moser, "Direct simulation of a self-similar turbulent mixing layer",
Phys. Fluids 6(2), 903-923 (1994), doi:10.1063/1.868325. The PDF was supplied by the owner and is kept in
data/sources/ (gitignored). The numbers below are quoted from the text (pages 905-914).

Temporal DNS, initialised from two realisations of a turbulent boundary layer (Re_theta about 300).
Growth rates are r = (1/DeltaU) d delta_m/dt (momentum thickness). The spatial equivalent is
r = (U_c/DeltaU) d delta_m/dx. The vorticity-thickness rate is r_omega = (delta_omega/delta_m) r, with
delta_omega/delta_m = 4.8 for this flow.

| Case | r (momentum thickness) | r_omega = 4.8 r |
|---|---|---|
| TBL (unforced) | 0.014 | 0.067 |
| FTBL (weak 2-D forcing) | about 0.014 (similar to TBL) | about 0.067 |
| GTBL (strong 2-D forcing; not truly self-similar) | 0.017 | 0.082 |
| Bell & Mehta 1990 (experiment) | 0.016 | 0.077 |
| "Unforced" experiments (Dimotakis' range, converted) | 0.014-0.022 | 0.067-0.106 |
| Experiments quoted in the introduction (r_omega) | | 0.081 (Liepmann & Laufer) - 0.098 (Wygnanski & Fiedler) |

Other quantities: peak v'^2/DeltaU^2 is 0.01-0.02 across experiments. The mean momentum equation ties the
centreline -uv/DeltaU^2 to r. The growth rate depends on the initial disturbances through the
spanwise-coherent rollers, as it does in the plane wake (Moser, Rogers & Ewing 1998; Wygnanski et al. 1986).

Convention note: this repository's mixing-layer row uses S on [0.06, 0.11]. Compare a prediction with the
r_omega column only after converting with the same thickness definition. delta_omega/delta_m = 4.8 is this
DNS's value; an error-function profile gives about 4.44 (paper, section III).

`fig14_normal_stresses.csv` (added in Result 70): u'^2, v'^2, w'^2 / dU^2 against xi from fig. 14 a-c for TBL,
FTBL, GTBL and the Bell & Mehta symbols (BM, mean of the scatter). Digitised by eye on a calibrated grid at 200 dpi,
reading error about +-0.0007; the xi origin is uncertain by about +-0.3 (irrelevant for profile integrals). GTBL's
v'^2 has not decayed at xi = +-5 (0.0035-0.0045).
