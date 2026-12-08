DNS DATABASE OF TURBULENT FLOWS — Supersonic turbulent plane channel flow
=========================================================================
https://newton.dma.uniroma1.it/supchan/

DNS of isothermal-wall channel flow at M_b = 1.5 and 3, Re_τ up to ≈ 1000

Authors: Davide Modesti, Sergio Pirozzoli

DESCRIPTION
-----------
Direct numerical simulations of compressible turbulent flow in a plane channel
with isothermal cold walls, at bulk Mach number M_b = 1.5 (bulk Reynolds
number Re_b = 6000, 15334, 34000; Re_τ ≈ 215, 500, 1010) and M_b = 3 (Re_b =
9760, Re_τ ≈ 450). Box 6πh × 2h × 2πh, finite-difference energy-preserving
solver, simulations run in a convective frame with zero bulk velocity; the
first grid node is staggered half a cell from the wall.

For each case: wall-normal profiles of mean velocity (plain, van Driest and
Trettel–Larsson transformed), Reynolds stresses, mean and r.m.s. thermodynamic
quantities, r.m.s. vorticity and velocity–temperature correlation, plus
spanwise spectra of the three velocity components at four wall distances in
the outer layer.

REFERENCES — please cite when using these data
----------------------------------------------
[1] D. Modesti, S. Pirozzoli (2016). Reynolds and Mach number effects in
compressible turbulent channel flow. Int. J. Heat Fluid Flow 59, 33–49.
https://doi.org/10.1016/j.ijheatfluidflow.2016.01.007

LICENSE
-------
All data on this site are released under the Creative Commons Attribution 4.0
International license (CC BY 4.0): you may share and adapt them for any
purpose, provided you cite the reference paper(s) given for each dataset.

CASES
-----
  M_b  Re_b   Re_τ    Re_τ (semi-local)  C_f       B_q      M_τ    N_x × N_y × N_z  L_x × L_y × L_z
  ---  -----  ------  -----------------  --------  -------  -----  ---------------  ---------------
  1.5  6000   215.6   141                0.00608   -0.0476  0.079  512×128×256      6πh×2h×2πh     
  1.5  15334  499.6   333                0.004986  -0.0423  0.072  1024×256×512     6πh×2h×2πh     
  1.5  34000  1011.0  677                0.004178  -0.0382  0.065  2048×512×1024    6πh×2h×2πh     
  3    9760   448.5   142                0.009821  -0.136   0.11   1024×256×512     6πh×2h×2πh     

DATA FILES
----------
Tabular files are plain ASCII, one row per point, columns separated by blanks.
Lines that do not contain only numbers (headers, lines starting with '#' or
'*') are comments.

* Wall-normal profiles of mean flow, turbulence statistics and vorticity
  Wall units: u_τ = (τ_w/ρ_w)^½, δ_v = ν_w/u_τ; semi-local units (*): u_τ* =
  (τ_w/ρ̄)^½, δ_v* = ν̄/u_τ*. Re_b = 2ρ_b u_b h/μ_w, M_b = u_b/c_w, C_f =
  friction coefficient, B_q = q_w/(ρ_w c_p u_τ T_w). Total stress:
  (μ̄/μ_w)dU⁺/dy⁺ + (ρ̄/ρ_w)·uv⁺ = 1 − y/h within 0.01; uv⁺ is positive
  (−⟨u″v″⟩) and not density-scaled. Columns 1–18 are identical to
  rhoenergyfoam/stat/*.dat; column 19 was added in the 2020 update.
  Format: ASCII columns. 19-line header including a blank line (title with
  Mach number, C_f, Re_τ, Re_bulk, B_q, column labels; note "B_q = - 4.75E-02"
  has a space after the minus sign); then 19 numeric columns, one row per grid
  point from the wall (y/h = 0, wall values) to the last point before the
  centreline (y/h ≈ 0.99): 65, 129, 257, 129 rows.
  Files:
    stat/CH15A.dat                                   CH15A                    25.6 kB
    stat/CH15B.dat                                   CH15B                    50.0 kB
    stat/CH15C.dat                                   CH15C                    98.8 kB
    stat/CH3.dat                                     CH3                      50.0 kB
  Columns:
      1  y/h: wall distance / channel half-height h (wall at 0, centreline at
         1)
      2  y⁺: wall distance in wall units, y u_τ/ν_w
      3  y_H⁺: semi-local (Huang) wall distance, y (ρ̄τ_w)^½/μ̄ = y⁺
         (ρ̄/ρ_w)^½/(μ̄/μ_w)
      4  u⁺: mean streamwise velocity / u_τ
      5  u_D⁺: van Driest-transformed mean velocity, ∫(ρ̄/ρ_w)^½ du⁺
      6  u_T⁺: Trettel–Larsson-transformed mean velocity
      7  u_rms⁺: r.m.s. streamwise velocity fluctuation / u_τ (not density-
         scaled)
      8  v_rms⁺: r.m.s. wall-normal velocity fluctuation / u_τ
      9  w_rms⁺: r.m.s. spanwise velocity fluctuation / u_τ
     10  uv⁺: Reynolds shear stress −⟨u″v″⟩/u_τ² (positive sign convention;
         not density-scaled)
     11  (ρ̄/ρ_w)^½: square root of mean density over wall density
     12  T̄/T_w: mean temperature / wall temperature
     13  μ̄/μ_w: mean viscosity / wall viscosity
     14  p_rms⁺: r.m.s. pressure fluctuation / τ_w
     15  T_rms⁺: r.m.s. temperature fluctuation / friction temperature T_τ =
         −B_q T_w
     16  ω_x,rms*: r.m.s. streamwise vorticity in semi-local units, ω′
         δ_v*/u_τ*
     17  ω_y,rms* (as labelled): r.m.s. vorticity in semi-local units,
         labelled wall-normal (ω_y) in the file header; its profile (maximum ≈
         0.37 at the wall) is that of the spanwise component ω_z (see column
         18)
     18  ω_z,rms* (as labelled): r.m.s. vorticity in semi-local units,
         labelled spanwise (ω_z) in the file header; its profile (zero at the
         wall, growing linearly) is that of the wall-normal component ω_y (see
         column 17).
     19  uT⁺: velocity–temperature correlation in wall units (header label
         "uT+")

* Spanwise spectra of velocity fluctuations (tar archives)
  Format: Each spectra_<case>.tar unpacks to a directory SPECTRA/ (same name
  for all four cases — extract each archive in its own folder) with four ASCII
  files speczn_02.dat, speczn_04.dat, speczn_06.dat, speczn_07.dat for η = y/h
  = 0.2, 0.4, 0.6, 0.7. Each file: 4 header lines starting with * (title with
  η and case, column labels "k l_12 l_12* E(u) E(v) E(w)"), then 6 columns and
  N_z/2 rows (128, 256, 512, 256 rows for CH15A, CH15B, CH15C, CH3).
  Files:
    stat/spectra_CH15A.tar                           CH15A                    14.9 kB
    stat/spectra_CH15B.tar                           CH15B                    28.8 kB
    stat/spectra_CH15C.tar                           CH15C                    56.0 kB
    stat/spectra_CH3.tar                             CH3                      29.0 kB
  Columns:
      1  k: spanwise wavenumber index; with L_z = 2πh, k_z h = k and λ_z/h =
         2π/k (k = 0 is the mean mode)
      2  ℓ12/h: length scale ℓ12 ∼ (u_τ h/(dū/dy))^½ of eq. (26) of the paper,
         in units of h (constant in each file)
      3  ℓ12*/h: compressible length scale ℓ12* ∼ (u_τ* h/(dũ/dy))^½ of eq.
         (27), u_τ* = (τ_w/ρ̄)^½, in units of h (constant in each file)
      4  Ê_u: normalised spanwise spectrum of streamwise velocity,
         E_u(k_z)/⟨u″²⟩; the discrete values sum to 1 over k
      5  Ê_v: normalised spanwise spectrum of wall-normal velocity
      6  Ê_w: normalised spanwise spectrum of spanwise velocity

OTHER FILES
-----------
  paper/paper.pdf
      Author preprint of Modesti & Pirozzoli, Int. J. Heat Fluid Flow 59
      (2016) 33–49 (PDF, 0.6 MB).
  stat/references.txt
      Reference for the statistics (plain text).

CONTACT
-------
  sergio.pirozzoli@uniroma1.it

(README generated 2026-11-28)

Repository note: CH*.dat stored as supchan_CH*.dat, P*.dat (suppipe README) as suppipe_P*.dat; downloaded 2026-12, CC BY 4.0.
