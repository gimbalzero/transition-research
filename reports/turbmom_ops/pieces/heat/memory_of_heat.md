# How long does a swirl keep its temperature? Test in round low-speed turbulence

Gideon, 2026-12-25. **Pushed before the program is written.** Results go below the line; marks stay. Screen-grade.

**Why here.** In round turbulence at low speed temperature is a passive load. The velocity side is then fixed by the form for momentum, so the heat constants test the memory rule alone. No benchmark row is touched.

## Targets (three-dimensional spectra; E_theta integrates to <theta²>/2, chi is its loss)
| Constant | Definition | Measured |
|---|---|---|
| K_theta | E_theta = K chi eps^(-1/3) k^(-5/3) | 0.68 (DNS, Gotoh & Watanabe, "Scalar flux in a uniform mean scalar gradient", R_lambda 586); 0.6 to 0.9 over the experiments and simulations quoted by Ariki & Yoshida, arXiv 1909.05482 |
| C_F | heat-flux spectrum under a uniform mean gradient G: E_F = C G eps^(1/3) k^(-7/3) | 1.51, read off the line in the inset of the DNS paper's fig. 3 |

## Four claims about the memory of a temperature
Velocity as in the 7th form (Kaneda's memory g, Ko 1.72), or for H1 as in the 5th form (one rate, Ko 2.03).
| | Claim | Memory of temperature |
|---|---|---|
| **H0** | A particle changes its temperature only by conduction, so nothing else ends the grip. The 7th form's words, taken literally | 1, apart from conduction |
| **H1** | A pattern loses its grip when carrying changes its **size**; the same for heat and momentum (5th form) | the velocity's own rate |
| **H2** | Pressure ends the grip of velocity; temperature feels no pressure, so change of size ends its grip. Built here from the 5th form's size and the 7th form's curve | d ln g_theta/ds = -(integral 0 to s of) k² <ln²(q/k) sin²> E(p) g(p,r) |
| **H4** | Grip belongs to the **fluid**, not to what it carries: when the fluid's velocity has changed, all it carries is released | the velocity's own curve g |

**Known beforehand:** H0 gives 0.337 (Kaneda; confirmed by Ariki & Yoshida, who blame its endless memory). So **H0 fails, by a factor of two, before we start**; it is here to test the program. H1, H2, H4 and every C_F are not known to me. Ariki & Yoshida's repair (memory of the scalar's
second derivatives, 0.75 to 1.23 by choice of which) is published and not used.

## Heat flux
The three-swirl correlation <u u theta> is kept with the exact motion under the mean gradient (as in the 8th form): theta gains -G u_y while the correlation lasts. All three members feed it. The flux tensor in round turbulence has one unknown function, so its balance gives C_F with no choice left.

## Marks, fixed now
0. Program: Ko 1.72 and 2.03 within 2%, K_theta of H0 0.337 within 2%; transfer at the similar state zero. Else nothing is concluded.
1. **K_theta between 0.6 and 0.9.**
2. **C_F between 1.35 and 1.65** (10%: half for the reading of the figure and the plateau, half for Ko's own miss).
3. Two grids within 1%.

A form that misses 1 or 2 is out as it stands; no factor is put on it. If more than one passes, the choice between them is not made by which is nearest.
**Limits said beforehand.** Two numbers can't prove a form. Round turbulence says nothing about walls or shear. Targets seen beforehand, so a pass is agreement, not a blind prediction.
