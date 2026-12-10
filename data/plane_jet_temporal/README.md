# Temporal plane jets (DNS): mean velocity, shear stress and kinetic energy profiles (Result 79)

Copyrighted PDFs are not redistributed (kept outside the repo). Values were read from figures; see each CSV header.

## vrh2014_fig4.csv, vrh2014_fig4_overlays.csv
M. van Reeuwijk & M. Holzner, "The turbulence boundary of a temporal jet", J. Fluid Mech. 739, 254-275 (2014);
preprint arXiv:1304.0476v3 (open; the source used). DNS of a temporal plane jet, Re = 2 q0/nu = 5000,
Re_lambda about 100, statistics over t/t* = 150-300 in four averaging windows.
- Fig. 4 panels: (a) b^2 [b0^2] against t/t*; (b) U/u_c; (c) u'v'/u_c^2; (e) e^1/2/u_c, with e the TKE
  (Re_lambda = (2e/3)^1/2 lambda/nu in the text, so e = u_i u_i/2). y/b with b the half-width at U = u_c/2.
- Method: page rendered at 400 dpi; axis frames found from pixel runs and calibrated on the axis ends (0-3 in y/b;
  0-1.5, 0-0.06, 0-0.5, 0-50 on the value axes, checked against the tick labels). Black pixels of low saturation
  (DNS curves) taken per column; the value is the median over the four time-window curves, then a running median over
  +-0.03 in y/b. The coloured overlay symbols are excluded. Reading error about +-0.005 (U), +-0.0008 (uv), +-0.005
  (e^1/2). Panel (b) is noisy where symbols cover the curve; Result 79 uses a one-parameter fit
  f = exp(-(ln2 - c) eta^2 - c eta^4) (c = 0.146), with the PCHIP of the points as a sensitivity check.
- Overlays (fig. 4 b, e): marker centres of Gutmark & Wygnanski 1976 (spatial), Ramaprian & Chandrasekhara 1985
  (spatial) and da Silva & Pereira 2008 (temporal DNS). Check: the G&W e^1/2 symbols match this repository's SHL31
  sqrt(k) within 2-4% for y/b <= 1.8 (SHL31 ends at y/b 1.8). So the e normalisation is k = (u'^2+v'^2+w'^2)/2.
- Flux normalisation caveat: the text says U0 is chosen so that int u dy = q0, and defines Re = 2 q0/nu and
  t* = b0^2/q0. Converting the b^2(t) slope into S = (1/u_c) db/dt needs int u dy, and the two readings differ by 2x
  (S = 0.094 or 0.187). The momentum balance with the digitised uv gives S = 0.0715.

## cimarelli2021_fig4.csv, cimarelli2021_fig2.csv
A. Cimarelli, J.-P. Mollicone, M. van Reeuwijk & E. De Angelis, "Spatially evolving cascades in temporal planar
jets", J. Fluid Mech. 910, A19 (2021), doi:10.1017/jfm.2020.1002; author copy from the Università di Bologna
repository (cris.unibo.it). DNS, Re = U0 H/nu = 1000, Re_lambda about 50, three realisations.
- Fig. 4 (t = 120, Kolmogorov units of the centreline): U*, rms u, v, w (a) and the turbulent momentum flux
  phi13^turb = <u'w'> (b). Calibrated on the tick marks at 500 dpi; vertical pixel scans every 5 z*. The rms
  curves overlap. They were separated by line style by eye (u dashed, v dash-dot, w dotted), with an error of about
  +-0.1, which is larger for z* 95-120 where the curves cross.
  - Check: the flux slope at z = 0 reproduces the plotted 10 dU/dt (-1.8 vs -1.75).
  - Check: the S from fig. 2 matches the momentum balance within 3% (Result 79 log).
- Fig. 2 (outer units): 1/U_cl^2 and h_1/2^2 against t, by eye (+-0.3, +-0.7).
