# Intermittency and interface statistics of free shear flows (Result 75)

Sources (PDFs in `data/sources/`, gitignored; all openly available):
- Bisset, D. K., Hunt, J. C. R. & Rogers, M. M. 2002 The turbulent/non-turbulent interface bounding a far wake.
  J. Fluid Mech. 451, 383-410 (NASA NTRS 20010089652, preprint). DNS of Moser, Rogers & Ewing (1998), the same
  wake as `data/plane_wake_moser1998`. Interface = outer envelope of a vorticity-magnitude threshold surface.
- Westerweel, J., Fukushima, C., Pedersen, J. M. & Hunt, J. C. R. 2009 Momentum and scalar transport at the
  turbulent/non-turbulent interface of a jet. J. Fluid Mech. 631, 199-230 (TU Delft repository copy). Round jet,
  Re 2000, PIV + LIF; interface = outer envelope of a scalar threshold.
- Pope, S. B. 2000 Turbulent Flows, ch. 5 public figure set (pope.mae.cornell.edu): fig. 5.43 (mixing layer,
  intermittency and conditional means from Wygnanski & Fiedler 1970 J. Fluid Mech. 41, 327) and fig. 5.40 (plane wake
  intermittency from LaRue & Libby 1974 Phys. Fluids 17, 1956; 1976).

Files:
- `interface_stats.csv`: mean interface position and its standard deviation over the MEAN-VELOCITY half-width.
  Bisset et al. use b = FULL width between the half-deficit points (as Moser et al. 1998; see
  `data/plane_wake_moser1998/README.md`), so their 0.79 b and 0.21 b are 1.58 and 0.42 half-widths. Both papers find
  the interface-position pdf close to Gaussian, so gamma(y) = P(y_I > y) = 0.5 erfc((y - mu)/(sqrt(2) sigma)).
- `gamma_ml_wf1970.csv`: Pope fig. 5.43 vector paths (exact): curves gamma, <U>, <U>_T, <U>_N against Pope's
  plotted coordinate xi. xi is NOT (y - y_bar)/(y_0.9 - y_0.1) here: the <U> curve in the same figure gives
  U = 0.1, 0.5, 0.9 at xi = -0.91, 0.14, 0.97, and an erf fit gives centre 0.103, delta_omega = 1.88 xi units. R75
  rescales gamma with this <U> curve (same figure), so the plotted scale cancels.
  gamma = 0.5 at xi = -0.52 and +1.24; gamma_max 0.97-0.98 (frame-top calibration).
- `gamma_pw_larue_libby.csv`: Pope fig. 5.40 vector paths: gamma and the mean scalar against y/y_phi (y_phi =
  SCALAR half-width, wider than the velocity half-width; the ratio is not given). gamma = 0.5 at y/y_phi = 1.28.
  Used only as a consistency check (gamma = 0.5 at >= 1.28 velocity half-widths).
- `make_gamma.py`: regenerates both gamma CSVs from the Pope figure PDF (`python3 -I make_gamma.py <pdf>`).

Calibration uncertainty of the Pope figures: tick positions read from the vector file; the y scale uses the 0.5
tick and the frame top (1.0); the alternative (1.0 at the <U> asymptote) moves gamma levels by < 0.01 and the
gamma = 0.5 crossings by < 0.005 xi.

Missing (not obtained; listed for the owner):
- Plane jet: Gutmark & Wygnanski 1976 JFM 73, 465 (intermittency and conditional data); Bradbury 1965 JFM 23, 31.
- Round wake: no intermittency or interface statistics found in open sources (candidates: Uberoi & Freymuth 1970
  Phys. Fluids 13; Gourlay et al. 2001 DNS; Redford, Castro & Coleman 2012 JFM 710 DNS).
- Conditional (turbulent-zone) stresses for the jets and wake as tables: Wygnanski & Fiedler 1969 JFM 38, 577;
  Antonia, Prabhu & Stephenson 1975; Antonia & Browne; Taveira & da Silva 2013/2014 (plane jet DNS).
