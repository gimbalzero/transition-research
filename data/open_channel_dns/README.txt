DNS DATABASE OF TURBULENT FLOWS — Turbulent open-channel flow
=============================================================
https://newton.dma.uniroma1.it/open_channel/

Incompressible DNS of plane open channel flow, Re_τ ≈ 180–6000

Authors: Sergio Pirozzoli

DESCRIPTION
-----------
Direct numerical simulation of pressure-driven flow in a plane open channel of
depth h: no-slip wall at y = 0 and flat, shear-free (free-slip) rigid surface
at y = h. Friction Reynolds numbers range from Re_τ ≈ 180 to Re_τ ≈ 6000
(cases A–F); four additional simulations at Re_τ ≈ 1000 (C-M, C-W, C-WW, C-FY)
test the sensitivity to the box width and to the wall-normal grid.

The incompressible Navier–Stokes equations are solved with a second-order
finite-difference (marker-and-cell) solver with third-order Runge–Kutta time
stepping, run on GPUs (CUDA Fortran/OpenACC). The bulk velocity is kept
constant. All boxes are 6πh long; the base span is 2πh.

For each case the dataset provides mean velocity and Reynolds-stress profiles
in wall units and a one-line file of global flow properties (Reynolds numbers,
friction coefficient, peak values and their locations).

REFERENCES — please cite when using these data
----------------------------------------------
[1] S. Pirozzoli (2023). Searching for the log law in open channel flow. J.
Fluid Mech. 971, A15.  https://doi.org/10.1017/jfm.2023.616

LICENSE
-------
All data on this site are released under the Creative Commons Attribution 4.0
International license (CC BY 4.0): you may share and adapt them for any
purpose, provided you cite the reference paper(s) given for each dataset.

CASES
-----
  Case (paper)  Re_τ = u_τh/ν  Re_b = u_b h/ν  N_x × N_y × N_z  L_x × L_y × L_z  Averaging time (h/u_τ)
  ------------  -------------  --------------  ---------------  ---------------  ----------------------
  A             180.38         2850            384×64×256       6πh×h×2πh        204.0                 
  B             540.58         10000           1280×114×864     6πh×h×2πh        81.1                  
  C             994.43         20000           2304×165×1536    6πh×h×2πh        223.8                 
  D             2002.2         43650           4608×265×3072    6πh×h×2πh        27.6                  
  E             3009.0         68600           6912×355×4608    6πh×h×2πh        44.0                  
  F             6010.1         148000          13312×591×9216   6πh×h×2πh        23.4                  
  C-M           994.62         20000           2304×165×2304    6πh×h×3πh        179.0                 
  C-W           994.65         20000           2304×165×3072    6πh×h×4πh        153.1                 
  C-WW          992.91         20000           2304×165×3849    6πh×h×5πh        55.4                  
  C-FY          994.77         20000           2304×265×1536    6πh×h×2πh        154.2                 

DATA FILES
----------
Tabular files are plain ASCII, one row per point, columns separated by blanks.
Lines that do not contain only numbers (headers, lines starting with '#' or
'*') are comments.

* Mean velocity and Reynolds-stress profiles
  Wall units: velocities scaled by u_τ, stresses by u_τ², distance by ν/u_τ.
  Averaged in x, z and time. Statistics are at cell centres (Reynolds stresses
  interpolated there). Revised 2026-11-10: three trailing passive-scalar
  columns (not computed, all zero or NaN) were removed; columns 1–6 are
  unchanged.
  Format: ASCII, 6 columns, no header; one row per wall-normal cell centre,
  ordered from the wall (first row) to the free surface (last row).
  Files:
    stat/RETAU180/reystress_center.dat               RETAU180                  7.7 kB
    stat/RETAU550/reystress_center.dat               RETAU550                 13.8 kB
    stat/RETAU1000/reystress_center.dat              RETAU1000                20.0 kB
    stat/RETAU2000/reystress_center.dat              RETAU2000                32.1 kB
    stat/RETAU3000/reystress_center.dat              RETAU3000                43.0 kB
    stat/RETAU6000/reystress_center.dat              RETAU6000                71.5 kB
    stat/RETAU1000_MED/reystress_center.dat          RETAU1000_MED            20.0 kB
    stat/RETAU1000_WIDE/reystress_center.dat         RETAU1000_WIDE           20.0 kB
    stat/RETAU1000_WWIDE/reystress_center.dat        RETAU1000_WWIDE          20.0 kB
    stat/RETAU1000_FINEY/reystress_center.dat        RETAU1000_FINEY          32.1 kB
  Columns:
      1  y⁺: distance from the no-slip wall in wall units (y⁺ = Re_τ at the
         free surface)
      2  U⁺: mean streamwise velocity in wall units
      3  ⟨u'u'⟩⁺: streamwise velocity variance in wall units
      4  ⟨v'v'⟩⁺: wall-normal velocity variance in wall units (vanishes at the
         free surface)
      5  ⟨w'w'⟩⁺: spanwise velocity variance in wall units
      6  −⟨u'v'⟩⁺: Reynolds shear stress in wall units, sign chosen positive
         (≈ 0.9 in the log layer)

* Global flow properties
  Written by the post-processor statistics_OC.f. Peak values and positions
  come from a parabolic fit around the discrete maximum. Positions are y⁺ from
  the wall. The passive-scalar entries of the original output (not computed)
  are removed. For Re_τ ≈ 2000 (stat/RETAU2000/flowprop.dat), entries 5–7 and
  15–20 are computed from reystress_center.dat with the same formulas; entries
  8–14 and 21–25 are not available and are written as “-”.
  Format: ASCII: one '#' comment line, then one line of 25 free-format
  numbers.
  Files:
    stat/RETAU180/flowprop.dat                       RETAU180                   518 B
    stat/RETAU550/flowprop.dat                       RETAU550                   518 B
    stat/RETAU1000/flowprop.dat                      RETAU1000                  518 B
    stat/RETAU2000/flowprop.dat                      RETAU2000                  649 B
    stat/RETAU3000/flowprop.dat                      RETAU3000                  518 B
    stat/RETAU6000/flowprop.dat                      RETAU6000                  518 B
    stat/RETAU1000_MED/flowprop.dat                  RETAU1000_MED              518 B
    stat/RETAU1000_WIDE/flowprop.dat                 RETAU1000_WIDE             518 B
    stat/RETAU1000_WWIDE/flowprop.dat                RETAU1000_WWIDE            518 B
    stat/RETAU1000_FINEY/flowprop.dat                RETAU1000_FINEY            518 B
  Columns:
      1  Re_b: bulk Reynolds number u_b h/ν (h = channel depth). Note that the
         file gives u_b h/ν, whereas the paper states 2u_b h/ν
      2  Re_τ: friction Reynolds number u_τ h/ν
      3  C_f: friction coefficient 2τ_w/(ρu_b²) = 2(Re_τ/Re_b)²
      4  u_τ/u_b: friction velocity in units of the bulk velocity, as computed
         by the solver (differs from Re_τ/Re_b by up to ≈1%)
      5  U_FS⁺: mean velocity at the free surface, wall units
      6  ⟨u'u'⟩⁺_pk: inner peak of the streamwise velocity variance
      7  y⁺_pk: position of the ⟨u'u'⟩⁺ peak
      8  P_k,pk⁺: peak of turbulent kinetic energy production
      9  y⁺: position of the production peak
     10  ε_pk⁺: local peak of the TKE dissipation away from the wall
     11  y⁺: position of the dissipation peak
     12  d2u2dy2: ½ d²⟨u'u'⟩⁺/dy⁺² at the wall (wall dissipation of ⟨u'u'⟩)
     13  ε_w⁺: wall value of the TKE dissipation, ½ d²⟨u'_iu'_i⟩⁺/dy⁺²
     14  η_w⁺: Kolmogorov length at the wall in wall units, (ε_w⁺)^(-1/4)
     15  ⟨v'v'⟩⁺_pk: peak of the wall-normal velocity variance
     16  y⁺: position of the ⟨v'v'⟩⁺ peak
     17  ⟨w'w'⟩⁺_pk: peak of the spanwise velocity variance
     18  y⁺: position of the ⟨w'w'⟩⁺ peak
     19  −⟨u'v'⟩⁺_pk: peak of the Reynolds shear stress
     20  y⁺: position of the shear-stress peak
     21  ⟨p'p'⟩⁺_w: wall pressure variance in wall units (pressure scaled by
         ρu_τ²)
     22  ⟨p'p'⟩⁺_pk: peak pressure variance
     23  y⁺: position of the pressure-variance peak
     24  P_w: mean wall pressure extrapolated to the wall, code units
         (reference value, ≈ 0)
     25  cfact: friction increment due to wall actuation; not applicable to
         this flow (≈ 0) and not to be used. Not listed in stat/readme.txt

OTHER FILES
-----------
  stat/readme.txt
      Original short description of the columns, superseded by the column
      descriptions on this page (it lists 33 of the 34 flowprop entries).

CONTACT
-------
  sergio.pirozzoli@uniroma1.it

(README generated 2026-11-28)
