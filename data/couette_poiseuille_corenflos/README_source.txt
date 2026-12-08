Plane Couette-Poiseuille channel experiment of K. Corenflos, S. Rida, J. C. Monnier, P. Dupont, K. Dang Tran &
M. Stanislas (Lille), hot-wire (single and X-wire) measurements in air, three wall speeds plus the pure Poiseuille inflow.

Source (downloaded 2026-12-08):
  ERCOFTAC Classic Collection case 036, "Couette Flow with Plane Fixed Wall",
  http://cfd.mace.manchester.ac.uk/ercoftac/doku.php?id=cases:case036
  archive: http://cfd.mace.manchester.ac.uk/ercoftac/lib/exe/fetch.php?media=cdata:case036:pscw-allfiles.zip
  (readme.txt, typpoi5.dat, typint5.dat, typcou4.dat, typcou5.dat, poispur1.dat used; etab*.dat (U and u' at all
  five stations) and spe*.dat (spectra) not copied). Wiki content licence: CC BY-NC-SA 4.0.
References:
  Corenflos, K. (1993) Etude experimentale d'ecoulements de Couette-Poiseuille turbulents a faible nombre de Reynolds.
  PhD thesis, Universite des Sciences et Technologies de Lille.
  Corenflos, Rida, Monnier, Dupont, Dang Tran & Stanislas (1993) Experimental and numerical study of a plane
  Couette-Poiseuille flow as a test case for turbulence modelling. Proc. 5th Int. Symp. Refined Flow Modelling and
  Turbulence Measurements, Paris.

Geometry: gap h = 29.7 mm (FULL height, = 2 delta), L = 1.38 m. LOWER wall MOVING at Uw (belt), UPPER wall FIXED.
The flow develops from Poiseuille flow upstream (station 1, x = -0.235 m) over the moving belt (x = 0 at its start);
stations 4 (x = 1.165 m) and 5 (x = 1.265 m) are taken as developed.
Case parameters and both friction velocities: corenflos_cases.dat (from the case page). u_tau_f was obtained from the
uv profile close to the fixed wall (source page); how u_tau_m was obtained is not stated on the page.

Files corenflos_<srcname>.dat (cleaned copies of the source profile files):
  y/h        distance from the MOVING wall / full gap h (y/h = 1 is the fixed wall)
  U/Uq, V/Uq, W/Uq            mean velocities / bulk velocity Uq (= Re_q nu / h)
  u'/u_tau, v'/u_tau, w'/u_tau  rms / u_tau_f (fixed wall)
  uv/u_tau^2, uw/u_tau^2      <u'v'>, <u'w'> / u_tau_f^2, sign as in the source (positive near the fixed upper wall)
  The only change from the source is that exact zeros, which the source uses as "not measured" placeholders (single-
  wire rows carry only U and u'; X-wire rows carry V, W, v', w', uv, uw), were replaced by nan.
Caveats:
  - In typpoi5 (y/h = 0.04, 0.03) and typcou4 (y/h = 0.04, 0.03) the two rows nearest the moving wall have large
    values (0.46-2.5) in the W/Uq column and nan for u'; these look like u' (in some normalisation) shifted into the
    wrong column. Treat W/Uq there as unreliable.
  - Low Reynolds number (Re_q ~ 5000, i.e. Re_tau,f ~ 140 on the fixed wall), hot-wire near-wall data; the X-wire
    cannot get closer than y/h ~ 0.034 to either wall.
  - Zero of uv (approximate zero-stress plane), read here from the uv columns: Poiseuille-type y/h = 0.195 from the
    moving wall; intermediate type: uv stays positive down to the last X-wire point (y/h = 0.043), i.e. the zero-stress
    plane is at or below that, consistent with u_tau_m being small; Couette-type: no sign change (uv of one sign
    across the gap). Velocity maximum: y/h = 0.25 (Poiseuille-type), at the moving wall for the other two.
