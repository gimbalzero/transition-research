DNS DATABASE OF TURBULENT FLOWS — Turbulent flow in curved channels
===================================================================
https://newton.dma.uniroma1.it/curved_channel/

DNS of longitudinally curved channels, Re_b = 5000–87 000, curvature ratio
r_c/H = 3–40.5: mean statistics and wall-pressure spectra

Authors: Gianluca Porpora, Giulio Soldati, Andrea Palumbo, Andrea Di Mascio,
Sergio Pirozzoli

DESCRIPTION
-----------
Direct numerical simulation of incompressible turbulent flow between two
concentric cylindrical walls (a channel curved in the streamwise direction),
driven at constant flow rate in the azimuthal direction. The inner (convex)
wall stabilises and the outer (concave) wall destabilises the turbulence, so
the mean velocity peak moves towards the convex wall as curvature increases.
The solver is the group's second-order finite-difference code in cylindrical
coordinates (GPU version); the domain spans L_θ,c/H = 2π along the channel
centreline and L_z = 4H in the spanwise direction, periodic in both.

25 cases: bulk Reynolds number Re_b = U_b H/ν = 5000, 10 000, 20 000, 40 000,
87 000 (H = channel height) × curvature ratio R = r_c/H = 3, 6, 10, 20, 40.5
(r_c = radius of the channel centreline; folders labelled R40 have R = 40.5).
Friction Reynolds numbers Re_τ = u_τ(H/2)/ν reach about 1800 at the convex and
2300 at the concave wall.

Available: mean-velocity, Reynolds-stress and pressure profiles across the
channel; friction and pressure-fluctuation intensity at both walls; the
frequency spectrum of wall-pressure fluctuations at the convex wall; summary
tables of integral quantities; the post-processing code; the gnuplot scripts
that reproduce the paper figures from these files. All quantities are in outer
units (H, U_b, ρ) unless stated; y = r − r_i is the distance from the convex
wall (y = 0) to the concave wall (y = 1).

REFERENCES — please cite when using these data
----------------------------------------------
[1] G. Porpora, G. Soldati, A. Palumbo, A. Di Mascio, S. Pirozzoli (2026).
Curvature effects on wall pressure fluctuations in moderate-Reynolds-number
channel flow. AIAA Journal, 1–18.  https://doi.org/10.2514/1.J067160

LICENSE
-------
All data on this site are released under the Creative Commons Attribution 4.0
International license (CC BY 4.0): you may share and adapt them for any
purpose, provided you cite the reference paper(s) given for each dataset.

CASES
-----
  R = r_c/H  Re_b   Re_τ convex  Re_τ concave  Re_θ  N_θ × N_r × N_z
  ---------  -----  -----------  ------------  ----  ---------------
  3          5000   128          191           175   449×129×769    
  3          10000  208          334           298   609×161×545    
  3          20000  384          600           586   1057×205×1025  
  3          40000  759          1114          1323  1921×303×1793  
  3          87000  1527         2245          3297  3841×489×3585  
  6          5000   123          183           182   385×129×385    
  6          10000  219          330           314   577×161×545    
  6          20000  442          608           707   961×205×1025   
  6          40000  841          1132          1486  1793×303×1793  
  6          87000  1662         2265          3226  3649×489×3585  
  10         5000   121          176           193   385×129×385    
  10         10000  235          327           362   545×161×545    
  10         20000  471          611           809   865×205×1025   
  10         40000  874          1128          1601  1665×303×1793  
  10         87000  1710         2261          3498  3457×489×3585  
  20         5000   123          175           227   385×129×385    
  20         10000  263          323           478   513×161×513    
  20         20000  492          600           1002  833×205×1025   
  20         40000  901          1111          1970  1601×303×1793  
  20         87000  1761         2224          3991  3265×489×3585  
  40.5       5000   141          170           241   385×129×385    
  40.5       10000  277          315           500   513×161×545    
  40.5       20000  507          584           1013  769×205×1025   
  40.5       40000  920          1085          2001  1537×303×1793  
  40.5       87000  1813         2173          4297  3073×489×3585  

DATA FILES
----------
Tabular files are plain ASCII, one row per point, columns separated by blanks.
Lines that do not contain only numbers (headers, lines starting with '#' or
'*') are comments.

* Mean profiles across the channel (stats_out.dat)
  Time-, azimuth- and span-averaged. Outer units: lengths by H, velocities by
  U_b, pressure by ρU_b². Written by code/newstats2.f. The mean velocity
  satisfies no-slip at both walls, V = 0, and the gap average of U is ≈ 1
  (bulk velocity); the position and value of the velocity peak are those in
  columns 11–12 of the summary. Columns 10–14 in the first and last rows hold
  boundary values: the wall shear rate Re_b u_τ,i² (columns 10, 11, convex
  wall), U²/r = 0 (column 13), dP/dr = 0 at the concave wall (column 12), or
  finite differences of the published columns (column 12, first row; column
  14, three-point difference with (rU)² = 0 at the wall).
  Format: ASCII, 17 columns; one '#' comment line, then one row per radial
  cell, from the convex wall (first row) to the concave wall (last row).
  Files:
    cases/R3_Re5000/stats_out.dat                    R=3, Re_b=5000           44.0 kB
    cases/R3_Re10000/stats_out.dat                   R=3, Re_b=10000          54.9 kB
    cases/R3_Re20000/stats_out.dat                   R=3, Re_b=20000          69.9 kB
    cases/R3_Re40000/stats_out.dat                   R=3, Re_b=40000         103.3 kB
    cases/R3_Re87000/stats_out.dat                   R=3, Re_b=87000         166.7 kB
    cases/R6_Re5000/stats_out.dat                    R=6, Re_b=5000           44.0 kB
    cases/R6_Re10000/stats_out.dat                   R=6, Re_b=10000          54.9 kB
    cases/R6_Re20000/stats_out.dat                   R=6, Re_b=20000          69.9 kB
    cases/R6_Re40000/stats_out.dat                   R=6, Re_b=40000         103.3 kB
    cases/R6_Re87000/stats_out.dat                   R=6, Re_b=87000         166.7 kB
    cases/R10_Re5000/stats_out.dat                   R=10, Re_b=5000          44.0 kB
    cases/R10_Re10000/stats_out.dat                  R=10, Re_b=10000         54.9 kB
    cases/R10_Re20000/stats_out.dat                  R=10, Re_b=20000         69.9 kB
    cases/R10_Re40000/stats_out.dat                  R=10, Re_b=40000        103.3 kB
    cases/R10_Re87000/stats_out.dat                  R=10, Re_b=87000        166.7 kB
    cases/R20_Re5000/stats_out.dat                   R=20, Re_b=5000          44.0 kB
    cases/R20_Re10000/stats_out.dat                  R=20, Re_b=10000         54.9 kB
    cases/R20_Re20000/stats_out.dat                  R=20, Re_b=20000         69.9 kB
    cases/R20_Re40000/stats_out.dat                  R=20, Re_b=40000        103.3 kB
    cases/R20_Re87000/stats_out.dat                  R=20, Re_b=87000        166.7 kB
    cases/R40_Re5000/stats_out.dat                   R=40.5, Re_b=5000        44.0 kB
    cases/R40_Re10000/stats_out.dat                  R=40.5, Re_b=10000       54.9 kB
    cases/R40_Re20000/stats_out.dat                  R=40.5, Re_b=20000       69.9 kB
    cases/R40_Re40000/stats_out.dat                  R=40.5, Re_b=40000      103.3 kB
    cases/R40_Re87000/stats_out.dat                  R=40.5, Re_b=87000      166.7 kB
  Columns:
      1  y (face): y/H at the radial cell faces, y = r − r_i (0 = convex wall,
         1 = concave wall)
      2  y: y/H at the cell centres (use this as abscissa for columns 3–17)
      3  U: mean azimuthal (streamwise) velocity / U_b
      4  V: mean radial velocity / U_b (zero)
      5  W: mean axial (spanwise) velocity / U_b (zero)
      6  u'_rms: r.m.s. azimuthal velocity fluctuation / U_b
      7  v'_rms: r.m.s. radial velocity fluctuation / U_b
      8  w'_rms: r.m.s. spanwise velocity fluctuation / U_b
      9  −⟨u'v'⟩: Reynolds shear stress / U_b² (positive near the convex wall,
         negative near the concave wall)
     10  dU/dr − U/r: mean shear rate corrected for curvature (H/U_b units)
     11  dU/dr: radial derivative of U
     12  dP/dr: radial gradient of the mean pressure
     13  U²/r: centripetal term
     14  d(rU)²/dr: derivative of (rU)², used in the stability (Rayleigh)
         discriminant
     15  ⟨u³⟩: third moment of the azimuthal velocity including the mean, ⟨u³⟩
         = U³ + 3U⟨u'²⟩ + ⟨u'³⟩, / U_b³
     16  P: mean pressure / ρU_b² (arbitrary reference)
     17  p'_rms: r.m.s. pressure fluctuation / ρU_b²

* Wall-pressure frequency spectra at the convex wall (psd_inner.dat)
  One-sided spectrum in outer units: ∫E dω = p'_rms² at the convex wall (to
  within 1 %). Inner scaling as in the paper: ω⁺ = ων/u_τ², Φ⁺ = E/(ν u_τ²)
  i.e. column1×column3/column4² and column2/(column3×column4²). Scaled spectra
  used in figure 16 of the paper are in check_figures/derived/.
  Format: ASCII, one header line with the column names, then 9 columns;
  columns 3–9 are constant and repeat the scaling parameters of the case.
  Files:
    cases/R3_Re5000/psd_inner.dat                    R=3, Re_b=5000           87.8 kB
    cases/R3_Re10000/psd_inner.dat                   R=3, Re_b=10000         146.3 kB
    cases/R3_Re20000/psd_inner.dat                   R=3, Re_b=20000         146.3 kB
    cases/R3_Re40000/psd_inner.dat                   R=3, Re_b=40000         146.3 kB
    cases/R3_Re87000/psd_inner.dat                   R=3, Re_b=87000         263.3 kB
    cases/R6_Re5000/psd_inner.dat                    R=6, Re_b=5000           87.8 kB
    cases/R6_Re10000/psd_inner.dat                   R=6, Re_b=10000         146.3 kB
    cases/R6_Re20000/psd_inner.dat                   R=6, Re_b=20000         146.3 kB
    cases/R6_Re40000/psd_inner.dat                   R=6, Re_b=40000         146.3 kB
    cases/R6_Re87000/psd_inner.dat                   R=6, Re_b=87000         248.7 kB
    cases/R10_Re5000/psd_inner.dat                   R=10, Re_b=5000          87.8 kB
    cases/R10_Re10000/psd_inner.dat                  R=10, Re_b=10000        146.3 kB
    cases/R10_Re20000/psd_inner.dat                  R=10, Re_b=20000        146.3 kB
    cases/R10_Re40000/psd_inner.dat                  R=10, Re_b=40000        146.3 kB
    cases/R10_Re87000/psd_inner.dat                  R=10, Re_b=87000        248.7 kB
    cases/R20_Re5000/psd_inner.dat                   R=20, Re_b=5000          87.8 kB
    cases/R20_Re10000/psd_inner.dat                  R=20, Re_b=10000        146.3 kB
    cases/R20_Re20000/psd_inner.dat                  R=20, Re_b=20000        146.3 kB
    cases/R20_Re40000/psd_inner.dat                  R=20, Re_b=40000        146.3 kB
    cases/R20_Re87000/psd_inner.dat                  R=20, Re_b=87000        248.7 kB
    cases/R40_Re5000/psd_inner.dat                   R=40.5, Re_b=5000        87.8 kB
    cases/R40_Re10000/psd_inner.dat                  R=40.5, Re_b=10000      146.3 kB
    cases/R40_Re20000/psd_inner.dat                  R=40.5, Re_b=20000      146.3 kB
    cases/R40_Re40000/psd_inner.dat                  R=40.5, Re_b=40000      146.3 kB
    cases/R40_Re87000/psd_inner.dat                  R=40.5, Re_b=87000      248.7 kB
  Columns:
      1  ω: angular frequency, units U_b/H
      2  E_pp(ω): one-sided wall-pressure spectrum, units (ρU_b²)² H/U_b
      3  ν: kinematic viscosity = 1/Re_b (outer units)
      4  u_τ,i: friction velocity of the convex wall / U_b
      5  U_max: peak mean velocity / U_b
      6  δ: distance of the velocity peak from the convex wall / H
      7  δ*: displacement thickness / H
      8  θ: momentum thickness / H
      9  Re_θ: U_max θ/ν

* Integral quantities of all 25 cases (summary_all.csv)
  Format: CSV with a header line; one row per case. The same data split by
  curvature are in summary/R<R>.dat, and the boundary-layer thicknesses in
  summary/BL_R<R>.dat.
  Files:
    summary/summary_all.csv                          all                       4.8 kB
  Columns:
      1  R: curvature ratio r_c/H (40 means 40.5)
      2  Re_b: Re_b = U_b H/ν (bulk Reynolds number, H = channel height)
      3  Re_τ,i: Re_τ,i = u_τ,i (H/2)/ν at the convex (inner) wall
      4  Re_τ,o: Re_τ,o at the concave (outer) wall
      5  p'_i: p'_rms at the convex wall, outer units (ρU_b²)
      6  p'_o: p'_rms at the concave wall, outer units
      7  u_τ,i: u_τ,i/U_b, convex wall
      8  u_τ,o: u_τ,o/U_b, concave wall
      9  u_τ: global u_τ/U_b (from the mean pressure gradient)
     10  uv_max,i: max of −⟨u'v'⟩/U_b² on the convex-wall side
     11  uv_max,o: max of ⟨u'v'⟩/U_b² on the concave-wall side
     12  U_max: U_max/U_b, peak mean velocity
     13  δ: δ/H, distance of the velocity peak from the convex wall
     14  δ*: δ*/H, displacement thickness of the convex-wall layer (0 ≤ y ≤ δ)
     15  θ: θ/H, momentum thickness of the convex-wall layer
     16  Re_θ: Re_θ = U_max θ/ν

* Integral quantities per curvature ratio (R*.dat, BL_R*.dat)
  Format: ASCII with one '#' header line naming the columns. R*.dat: the 15
  columns of summary_all.csv without R. BL_R*.dat: Re_b, δ*/H, θ/H, Re_θ.
  Files:
    summary/R3.dat                                   R=3                       1.1 kB
    summary/R6.dat                                   R=6                       1.1 kB
    summary/R10.dat                                  R=10                      1.1 kB
    summary/R20.dat                                  R=20                      1.1 kB
    summary/R40.dat                                  R=40.5                    1.1 kB
    summary/BL_R3.dat                                R=3                        207 B
    summary/BL_R6.dat                                R=6                        207 B
    summary/BL_R10.dat                               R=10                       207 B
    summary/BL_R20.dat                               R=20                       208 B
    summary/BL_R40.dat                               R=40.5                     208 B

OTHER FILES
-----------
  cases/<case>/cf.dat
      Text file per case (keyword = value): Re_τ, C_f = 2(u_τ/U_b)² and u_τ at
      the convex (1) and concave (2) walls, grid resolution in wall units at
      each wall, p'_rms at both walls, zero-crossings of ⟨u'v'⟩ and its
      extrema.
  cases/<case>/prms.dat
      Three lines per case: (1) p'_rms/ρU_b² at the convex and concave walls;
      (2) p'_rms/ρu_τ² and u_τ/U_b at the convex wall; (3) the same at the
      concave wall.
  cases/<case>/bou.in
      Input file of the DNS solver for the case (grid N_θ N_r N_z, domain,
      Reynolds number, time step).
  code/newstats2.f
      Fortran post-processing code that writes stats_out.dat, cf.dat and
      prms.dat.
  check_figures/
      gnuplot scripts reproducing the paper figures from these files, with the
      resulting PNGs; derived/ holds the scaled spectra used in figure 16.
  README.md
      Description of the package by the authors.
  SHA256SUMS
      SHA-256 checksums of all files of the package (check with sha256sum -c
      SHA256SUMS).
  paper/Porpora_et_al_AIAAJ_2026.pdf
      Accepted manuscript of the reference paper (the version of record is at
      doi:10.2514/1.J067160).

CONTACT
-------
  sergio.pirozzoli@uniroma1.it

(README generated 2026-11-28)

-------------------------------------------------------------------
Repository note: downloaded 2026-12 from newton.dma.uniroma1.it/curved_channel.
Citation: G. Porpora, G. Soldati, A. Palumbo, A. Di Mascio, S. Pirozzoli (2026),
AIAA Journal, doi:10.2514/1.J067160. Licence CC BY 4.0. Used by
validation/turbmom_curved_channel*.py.

soldati2025_table1.dat: turbulent cases of Table 1 of "Reynolds number effects on turbulent flow in curved
channels", J. Fluid Mech. 1007, A28 (2025), doi 10.1017/jfm.2025.52 (open access), transcribed by hand.

Moser & Moin (1987), NASA TM-85974 (ntrs.nasa.gov/citations/19850003008, public use): curved channel with
r_c/delta = 79 (delta = half gap), Re_tau (global) = 168, Re_tau convex/concave = 155/180, Re_c = U_c delta/nu = 2990
(Re_b on the gap ~ 5200).
