DNS DATABASE OF TURBULENT FLOWS — Supersonic turbulent pipe flow
================================================================
https://newton.dma.uniroma1.it/suppipe/

Compressible DNS in an isothermal pipe, M_b = 1.5 and 3, Re_τ up to ≈ 1000

Authors: Davide Modesti, Sergio Pirozzoli

DESCRIPTION
-----------
Direct numerical simulation of fully developed compressible turbulent flow in
a circular pipe with isothermal (cold, relative to the recovery temperature)
wall, at bulk Mach number M_b = u_b/c_w = 1.5 (three Reynolds numbers, Re_τ ≈
230, 520, 1030) and M_b = 3 (Re_τ ≈ 510). The flow is driven at constant mass
flow rate; the gas is perfect with Sutherland viscosity and Pr = 0.71.

The compressible Navier–Stokes equations, in cylindrical coordinates and with
an entropy equation in place of total energy, are solved with a fourth-order,
kinetic-energy-preserving co-located finite-difference solver with semi-
implicit time stepping. The domain length is L_x = 6πR, with periodicity in
the axial and azimuthal directions.

The data are radial profiles of mean flow properties and Reynolds stresses,
averaged in time, axial and azimuthal directions, including van Driest and
Trettel–Larsson transformed velocities and the semi-local wall distance.

REFERENCES — please cite when using these data
----------------------------------------------
[1] D. Modesti, S. Pirozzoli (2019). Direct numerical simulation of supersonic
pipe flow at moderate Reynolds number. Int. J. Heat Fluid Flow 76, 100–112.
https://doi.org/10.1016/j.ijheatfluidflow.2019.02.001

LICENSE
-------
All data on this site are released under the Creative Commons Attribution 4.0
International license (CC BY 4.0): you may share and adapt them for any
purpose, provided you cite the reference paper(s) given for each dataset.

CASES
-----
  M_b  Re_b = 2u_bR/ν_w  Re_τ  Re_τT  N_x × N_r × N_θ  L_x  averaging time ΔT u_τ/R
  ---  ----------------  ----  -----  ---------------  ---  -----------------------
  1.5  6000              229   143    512×128×320      6πR  17.8                   
  1.5  14600             522   334    1024×128×640     6πR  19.0                   
  1.5  31500             1036  667    2048×256×1280    6πR  9.6                    
  3.0  10300             511   147    1024×128×640     6πR  15.7                   

DATA FILES
----------
Tabular files are plain ASCII, one row per point, columns separated by blanks.
Lines that do not contain only numbers (headers, lines starting with '#' or
'*') are comments.

* Mean-flow and Reynolds-stress radial profiles
  Averages in time, axial and azimuthal directions. Header values: C_f =
  8.73e-3, 7.38e-3, 6.21e-3 and B_q = −0.0508, −0.0466, −0.0430 for P15A,
  P15B, P15C. The normal and shear stresses (columns 7–10) are labelled '+' in
  the header but do not satisfy the mean-momentum balance in plain wall units:
  (μ̄/μ_w) du⁺/dy⁺ + (ρ̄/ρ_w)·(col. 10) exceeds 1 − y/R by a factor of ≈ 1.4
  (M_b = 1.5) and ≈ 2.6 (M_b = 3). The balance closes, to within ≈ 2 %, if the
  stresses are multiplied by ρ_b/ρ_w, the ratio of bulk to wall density (≈
  0.72 at M_b = 1.5 and ≈ 0.39 at M_b = 3, from column 11). This factor must
  be taken into account when columns 7–10 are used quantitatively.
  Format: ASCII, 13 whitespace-separated columns, one row per radial grid
  point from the wall (y/R ≈ 0) to the cell next to the axis. Each file starts
  with a one-line # note; P15A/B/C then have a 17-line text header (friction
  coefficient C_f, Re_τ, Re_b, heat-flux coefficient B_q, column labels);
  P3.dat has no text header. Rows: 63 (P15A), 127 (P15B, P3), 255 (P15C); the
  row of the innermost cell (next to the axis) is omitted.
  Files:
    stat/P15A.dat                                    P15A                     17.3 kB
    stat/P15B.dat                                    P15B                     34.0 kB
    stat/P15C.dat                                    P15C                     67.4 kB
    stat/P3.dat                                      P3                       33.2 kB
  Columns:
      1  y/R: wall distance y = R − r normalised by the pipe radius R (header
         label 'y/h', h = R)
      2  y⁺: wall distance in wall units, y u_τ/ν_w; y⁺ = (y/R)·Re_τ
      3  y_H⁺: semi-local (Huang) wall distance y* = y⁺ (ρ̄/ρ_w)^{1/2}
         (μ_w/μ̄); equal, to within ≈ 2 %, to the Trettel–Larsson transformed
         coordinate y_T⁺
      4  u⁺: mean (Favre) streamwise velocity in wall units, ũ/u_τ, u_τ =
         (τ_w/ρ_w)^{1/2}
      5  u_D⁺: van Driest transformed velocity, ∫(ρ̄/ρ_w)^{1/2} du⁺
      6  u_T⁺: Trettel–Larsson transformed velocity
      7  u2⁺: streamwise normal Reynolds stress (variance); normalisation: see
         the comment above
      8  v2⁺: radial (wall-normal) normal Reynolds stress (variance);
         normalisation: see the comment above
      9  w2⁺: azimuthal normal Reynolds stress (variance); normalisation: see
         the comment above
     10  uv⁺: Reynolds shear stress, positive in the file (i.e. −u''v'' with v
         pointing away from the wall); normalisation: see the comment above
     11  ρ̄/ρ_w: mean density over mean wall density
     12  T̄/T_w: mean temperature over wall temperature; (ρ̄/ρ_w)(T̄/T_w) ≈ 1
         (uniform mean pressure)
     13  μ̄/μ_w: mean dynamic viscosity over wall viscosity (Sutherland law)

OTHER FILES
-----------
  paper/paper.pdf
      Preprint of the reference paper (Int. J. Heat Fluid Flow 2019), PDF, 3.0
      MB.

CONTACT
-------
  sergio.pirozzoli@uniroma1.it

(README generated 2026-11-28)
