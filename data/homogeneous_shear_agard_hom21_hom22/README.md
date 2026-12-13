# Uniformly sheared turbulence: length scales, dissipation and growth (AGARD AR-345 cases HOM21 and HOM22)

Files are from the AGARD AR-345 database (Jimenez, J. et al. 1998, A selection of test cases for the validation of
large-eddy simulations of turbulent flows, AGARD-AR-345), chapter 3, downloaded 2026-12-13 from
https://torroja.dmt.upm.es/turbdata/agard/chapter3/HOM21/ and .../HOM22/HOM22KT/, unchanged. Report (data sheets,
pdf pages 96-99): https://torroja.dmt.upm.es/turbdata/agard/docs/AGARD-AR-345.pdf.

**HOM21**: Tavoularis, S. & Corrsin, S. (1981), Experiments in nearly homogeneous turbulent shear flow with a uniform
mean temperature gradient. Part 1, J. Fluid Mech. 104, 311-347, doi:10.1017/S0022112081002930 (paper not opened).
Data sheet: test-section height h = 305 mm, centreline speed Uc = 12.4 m/s, mean shear 46.8 1/s.
- `HOM21D.DAT` (fig. 18) streamwise integral scale L11,1 [mm] against x1/h; `HOM21E.DAT` (fig. 19) Taylor microscale;
  `HOM21F.DAT` (fig. 23) dissipation rate [m^2/s^3].
- `HOM21BA.DAT`, `HOM21BB.DAT` (fig. 8) correlation of u1 for separations along x1, and along x2 and x3.
- `HOM21CA/CB/CC.DAT` (fig. 9) correlations of u1, u2, u3 for separation along x1.
- The stresses (`HOM21A.DAT`, fig. 5) are in `data/homogeneous_shear_tavoularis_corrsin1981`.

**HOM22**: Tavoularis, S. & Karnik, U. (1989), Further experiments on the evolution of turbulent stresses and scales
in uniformly sheared turbulence, J. Fluid Mech. 204, 457-478 (paper not opened). Uc = 13 m/s.
- `HOM22KTA.DAT` to `HOM22KTD.DAT`: one file per shear rate; columns total strain Tau = S t, q^2 [m^2/s^2], the
  stress fractions K11, K22, K33, -K12 and L11,1 [mm] (KTD has no L11,1).

Used by: `reports/turbmom_ops/first_principles/lineA_size_transfer/fpA3_compare.py` (sandbox line A, LOOPA3, blind:
opened only after the prediction table was committed at d335850). No conversion is applied to the files.
