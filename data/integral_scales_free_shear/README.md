# Integral (large-eddy) length scales in self-similar free shear flows (Result 72)

## Files
- `cafiero_obligado2019_fig2a.csv`: G. Cafiero & M. Obligado, "Length scales and eddy viscosities in turbulent
  free shear flows", arXiv:1811.02444 (2019), fig. 2a. The data are the centreline longitudinal integral scale L
  over the "characteristic flow width" delta, against x/L_ref. L comes from the autocorrelation of u with Taylor's
  hypothesis, and agrees with pi E(0)/(2 u'^2). There are three flows:
  - a planar jet (Re_G 2e4, slot 15 mm, x/L_ref 14-50);
  - two axisymmetric wakes, of square and fractal plates (Re_G 4e4, L_ref 64 mm, x/L_ref 10-50, in the
    non-equilibrium near field, not the x^(1/3) regime).

  The values were read by eye from the vector figure, rendered at 200 dpi, with an error of about +-0.02. **delta is
  not defined in the paper.** It refers to Dairay et al. 2015 (wake) and Cafiero & Vassilicos (jet). R72 assumes
  the jet's delta is the mean half-width. The PDF is not redistributed.
- `delville_shl04/`: J. Delville, H. Garem & J.-P. Bonnet, plane mixing layer, CEAT Poitiers, as distributed
  unmodified in the AGARD AR-345 database (1998), case SHL04 (https://torroja.dmt.upm.es/turbdata/agard/chapter6/SHL04/,
  doc `doc/dbmlceat.txt`). The flow is a mixing layer with velocity ratio about 0.54-0.6 and tripped boundary layers;
  the data are X-wire measurements at X = 200 and 800 mm. The directory holds:
  - `XXXXm.ml3` (U, V) and `XXXXa.ml3` (u^2, v^2, uv) at 41 points;
  - `sXXXXmlu.NNN` / `sXXXXmlv.NNN`: frequency spectra of u and v at point NNN (1024 frequencies). The columns are
    f [Hz], y [mm] and S(f). The normalisation is not unit-integral ("normalised by the energy"), so R72 renormalises
    each spectrum by its own integral.
    In the files, bins below 50 Hz are padded copies of the 54.9 Hz value, so they are dropped. Resolution is 24.4 Hz.
  Only the spectra at the two centre points used by R72 are committed (max u'^2 and U = (U1+U2)/2), at each
  station and for each component.

## Already elsewhere
- Round wake, disk (Johansson & George): centreline spectrum in `data/round_wake_johansson2003/spectrum_centreline.csv`.
  Renormalised: Lambda_u,x = 0.873 delta* = 0.635 r_1/2 (R64).
- Round wake LES (Liu & Sarkar 2026, arXiv:2607.10028, eq. 4.5, fig. 8b): the cross-stream integral scale of u on
  the axis is L12 ≈ L_k/6, where L_k is the k half-width (stated in the text; x/D 30-140, self-similar).

## Not available (see R72.md inventory)
- Plane wake: no open integral-scale data.
- Wygnanski & Fiedler 1970 two-point correlations: AGARD SHL00 has them as unlabelled tables (c01..c128). Decoding
  them needs the JFM paper.
- uv correlation scales: none found for any flow.
