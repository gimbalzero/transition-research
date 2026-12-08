DNS DATABASE OF TURBULENT FLOWS — Turbulent pipe flow rotating about its axis
=============================================================================
https://newton.dma.uniroma1.it/rotating_pipe/

DNS of drag reduction by axial wall rotation up to Re_τ ≈ 3000, rotation
number N = 0–4

Authors: Maochao Xiao, Alessandro Ceci, Paolo Orlandi, Sergio Pirozzoli

DESCRIPTION
-----------
Direct numerical simulation of fully developed incompressible turbulent flow
in a circular pipe of radius R rotating about its axis with angular velocity
Ω, at constant flow rate, with the second-order finite-difference cylindrical-
coordinate solver of the group (Orlandi & Fatica 1997; Pirozzoli et al. 2021)
run in the frame rotating with the pipe (Coriolis force added, centrifugal
force absorbed in a reduced pressure), periodic in z, L_z = 15R (two runs with
30R).

Five bulk Reynolds numbers Re_b = 2u_bR/ν = 5300, 17000, 44000, 82500, 133000
(non-rotating Re_τ0 ≈ 180, 495, 1137, 1979, 3020) and rotation numbers N =
ΩR/u_b = 0, 0.25, 0.5, 1, 2, 4 (the solver input and the folder names use A =
N/2, i.e. ΩR in units of 2u_b). Wall rotation reduces drag by up to about 70 %
(Xiao et al. 2024, JFM 996 A24).

Available: one-point statistics in wall and outer units for 35 runs (30 of the
paper table plus grid/length sensitivity runs and alternative averaging
windows), velocity-defect and diagnostic-function profiles, global flow
properties, drag-reduction tables, the model friction law of the paper,
instantaneous axial-velocity planes (cross-sections and near-wall shells) for
five cases, an animation and the APS Gallery of Fluid Motion video.

REFERENCES — please cite when using these data
----------------------------------------------
[1] M. Xiao, A. Ceci, P. Orlandi, S. Pirozzoli (2024). Direct numerical
simulation of drag reduction in rotating pipe flow up to Re_τ ≈ 3000. J. Fluid
Mech. 996, A24.  https://doi.org/10.1017/jfm.2024.811

LICENSE
-------
All data on this site are released under the Creative Commons Attribution 4.0
International license (CC BY 4.0): you may share and adapt them for any
purpose, provided you cite the reference paper(s) given for each dataset.

CASES
-----
  Re_τ0 (nominal, N = 0)  N = ΩR/u_b  Re_b = 2Ru_b/ν  Re_τ = u_τR/ν  λ × 10³  DR (%)  N_θ × N_r × N_z  L_z  averaging time T u_τ/R  In Table 1 of the paper                                                                                                              
  ----------------------  ----------  --------------  -------------  -------  ------  ---------------  ---  ----------------------  -------------------------------------------------------------------------------------------------------------------------------------
  180.1                   0           5301            180.1          36.941   1.41    256×55×256       15R  74.758                  yes                                                                                                                                  
  180.1                   0.25        5301            174.69         34.748   7.26    256×55×256       15R  72.511                  yes                                                                                                                                  
  180.1                   0.5         5301            168.42         32.3     13.8    256×55×256       15R  69.911                  yes                                                                                                                                  
  180.1                   1           5301            170.07         32.937   12.09   256×55×256       15R  70.597                  yes                                                                                                                                  
  180.1                   2           5301            168.68         32.402   13.52   256×55×256       15R  70.02                   yes                                                                                                                                  
  180.1                   4           5301            169.48         32.708   12.71   256×55×256       15R  70.349                  yes                                                                                                                                  
  495.29                  0           17001           495.29         27.16    0.15    768×96×768       15R  34.991                  yes                                                                                                                                  
  495.29                  0.25        17002           481.12         25.624   5.8     768×96×768       15R  42.508                  yes                                                                                                                                  
  495.29                  0.5         17002           452.65         22.681   16.62   768×96×768       15R  26.68                   yes                                                                                                                                  
  495.29                  1           17002           411.53         18.747   31.08   768×96×768       15R  24.256                  yes                                                                                                                                  
  495.29                  1           17001           413.88         18.965   30.28   768×96×1536      30R  10.834                  no — pipe length 30R, not in Table 1                                                                                                 
  495.29                  2           17002           396.91         17.439   35.89   768×96×768       15R  23.394                  yes                                                                                                                                  
  495.29                  4           17002           376.59         15.7     42.28   768×96×768       15R  22.197                  yes                                                                                                                                  
  1136.59                 0           44001           1132.22        21.188   0.77    1792×164×1792    15R  50.4                    no — same run as case C of the pipe dataset (2024 release); Table 1 row N=0 refers to a different run (1792x270x1792, Re_tau=1136.59)
  1136.59                 0.25        44001           1087.91        19.562   8.38    1792×164×1792    15R  24.775                  yes                                                                                                                                  
  1136.59                 0.5         44001           1013.63        16.982   20.47   1792×164×1792    15R  34.44                   yes                                                                                                                                  
  1136.59                 1           44001           892.25         13.158   38.37   1792×164×1792    15R  24.354                  yes                                                                                                                                  
  1136.59                 2           44001           808.56         10.806   49.39   1792×164×1792    15R  13.507                  yes                                                                                                                                  
  1136.59                 4           44001           755.78         9.441    55.78   1792×164×1792    15R  29.905                  yes — averaging window of Table 1                                                                                                    
  1136.59                 4           44001           749.94         9.296    56.46   1792×164×1792    15R  51.149                  no — same flow, later averaging window (2024 continuation)                                                                           
  1136.59                 4           44001           767.7          9.741    54.38   1792×164×3584    30R  25.509                  yes (*) — pipe length 30R, Table 1 row *                                                                                             
  1136.59                 4           44002           766.89         9.72     54.48   1792×164×3584    30R  52.306                  no — pipe length 30R, later averaging window (2024 continuation)                                                                     
  1136.59                 4           44001           742.94         9.123    57.27   1792×328×1792    15R  50.672                  yes (**) — radial grid doubled, Table 1 row **                                                                                       
  1979.32                 0           82499           1979.32        18.42    0.0     3072×399×3072    15R  18.62                   yes                                                                                                                                  
  1979.32                 0.25        82501           1861.11        16.285   11.59   3072×243×3072    15R  24.454                  yes                                                                                                                                  
  1979.32                 0.5         82501           1723.57        13.967   24.18   3072×243×3072    15R  23.67                   yes                                                                                                                                  
  1979.32                 1           82501           1498.29        10.554   42.7    3072×243×3072    15R  28.331                  yes                                                                                                                                  
  1979.32                 2           82501           1316.86        8.153    55.74   3072×243×3072    15R  11.03                   yes                                                                                                                                  
  1979.32                 4           82501           1221.82        7.019    61.9    3072×243×3072    15R  9.39                    yes                                                                                                                                  
  3020.16                 0           133001          3020.16        16.501   0.74    4608×327×4608    15R  6.971                   yes                                                                                                                                  
  3020.16                 0.25        133001          2820.43        14.39    13.44   4608×327×4608    15R  7.125                   yes                                                                                                                                  
  3020.16                 0.5         133001          2586.3         12.1     27.21   4608×327×4608    15R  13.515                  yes                                                                                                                                  
  3020.16                 1           133001          2275.2         9.364    43.67   4608×327×4608    15R  5.97                    yes                                                                                                                                  
  3020.16                 2           133001          1882.89        6.413    61.42   4608×327×4608    15R  6.47                    yes                                                                                                                                  
  3020.16                 4           133001          1699.39        5.224    68.57   4608×327×4608    15R  5.66                    yes                                                                                                                                  

DATA FILES
----------
Tabular files are plain ASCII, one row per point, columns separated by blanks.
Lines that do not contain only numbers (headers, lines starting with '#' or
'*') are comments.

* Summary of all cases (Re_b, Re_τ, N, grid, friction factor, drag reduction, averaging time)
  One row per case in the order listed in the header (= order of the cases
  table). λ and Re_τ from the flowprop.dat of each case; λ and DR of Table 1
  of the paper listed for comparison ('-' = case not in Table 1); DR = 1 −
  λ/λ_0, with the non-rotating reference λ_0 of col 17.
  Format: ASCII columns; header lines start with #
  Files:
    summary/summary_all_cases.dat                    all                       6.8 kB
  Columns:
      1  index: case index (see Row order)
      2  Re_tau0: Re_tau0 nominal (non-rotating, paper)
      3  N: N = Omega R/u_b
      4  A: A = N/2 (code parameter)
      5  N_theta: N_theta
      6  N_r: N_r
      7  N_z: N_z
      8  L_z/R: L_z/R
      9  Re_b: Re_b (file)
     10  Re_tau: Re_tau (file)
     11  N+: N+ = Omega R/u_tau0 = N Re_b/(2 Re_tau0)
     12  λ×10³ (file): lambda x 10^3 (file)
     13  λ×10³ (paper): lambda x 10^3 (paper Table 1, '-' = not in table)
     14  DR % (file): DR % = 100(1 - lambda/lambda_0) with lambda_0 of col 17
     15  DR % (paper): DR % (paper Table 1, '-' = not in table)
     16  averaging time T u_τ/R: averaging time T u_tau/R (from cf.dat)
     17  lambda_0: lambda_0 x 10^3 used for DR (from DR.dat)
     18  U_b+: U_b+ = u_b/u_tau
     19  U_CL+: U_CL+

* One-point statistics in wall units (stats_inn): mean axial and azimuthal velocity, r.m.s., Reynolds shear stress, pressure, vorticity
  Averaged in time, θ and z; wall units of each case (u_τ, ν). Rows from the
  wall to the third radial node from the axis (the axis row and the next row
  are not included). Mean azimuthal velocity in the frame rotating with the
  pipe: U_θ⁺ = 0 at the wall (no slip, to within 5×10⁻⁴); absolute azimuthal
  velocity V_θ⁺ = col 3 + N·U_b⁺·(r/R) with U_b⁺ = Re_b/(2Re_τ) and r/R = 1 −
  col2/Re_τ. U_z⁺/y⁺ = 1.000 ± 0.001 at the first cell (all cases); col 9 −
  col 10 = 1 − y/R within 1 % (3.8 % for Retau3000_N4), since rotation adds no
  term to the mean axial momentum balance. P is the reduced pressure in the
  rotating frame and col 3 is relative to the rotating wall: the mean radial
  balance dP/dr = (V_θ² − Ω²r²)/r + ⟨u_θ'²⟩/r − (1/r)d(r⟨u_r'²⟩)/dr reproduces
  P_axis − P_wall within 1 %.
  Format: ASCII columns; header lines start with #
  Files:
    stat/Retau180_N0/stats_inn_Retau180_N0.dat       Retau180_N0              21.3 kB
    stat/Retau180_N0.25/stats_inn_Retau180_N0.25.dat Retau180_N0.25           21.4 kB
    stat/Retau180_N0.5/stats_inn_Retau180_N0.5.dat   Retau180_N0.5            21.4 kB
    stat/Retau180_N1/stats_inn_Retau180_N1.dat       Retau180_N1              21.4 kB
    stat/Retau180_N2/stats_inn_Retau180_N2.dat       Retau180_N2              21.4 kB
    stat/Retau180_N4/stats_inn_Retau180_N4.dat       Retau180_N4              21.4 kB
    stat/Retau500_N0/stats_inn_Retau500_N0.dat       Retau500_N0              36.4 kB
    stat/Retau500_N0.25/stats_inn_Retau500_N0.25.dat Retau500_N0.25           36.4 kB
    stat/Retau500_N0.5/stats_inn_Retau500_N0.5.dat   Retau500_N0.5            36.3 kB
    stat/Retau500_N1/stats_inn_Retau500_N1.dat       Retau500_N1              36.3 kB
    stat/Retau500_N1_L30/stats_inn_Retau500_N1_L30.dat Retau500_N1_L30          36.4 kB
    stat/Retau500_N2/stats_inn_Retau500_N2.dat       Retau500_N2              36.3 kB
    stat/Retau500_N4/stats_inn_Retau500_N4.dat       Retau500_N4              36.3 kB
    stat/Retau1140_N0/stats_inn_Retau1140_N0.dat     Retau1140_N0             61.2 kB
    stat/Retau1140_N0.25/stats_inn_Retau1140_N0.25.dat Retau1140_N0.25          61.1 kB
    stat/Retau1140_N0.5/stats_inn_Retau1140_N0.5.dat Retau1140_N0.5           61.0 kB
    stat/Retau1140_N1/stats_inn_Retau1140_N1.dat     Retau1140_N1             61.0 kB
    stat/Retau1140_N2/stats_inn_Retau1140_N2.dat     Retau1140_N2             61.0 kB
    stat/Retau1140_N4/stats_inn_Retau1140_N4.dat     Retau1140_N4             61.1 kB
    stat/Retau1140_N4_2024/stats_inn_Retau1140_N4_2024.dat Retau1140_N4_2024        61.1 kB
    stat/Retau1140_N4_L30/stats_inn_Retau1140_N4_L30.dat Retau1140_N4_L30         61.0 kB
    stat/Retau1140_N4_L30_2024/stats_inn_Retau1140_N4_L30_2024.dat Retau1140_N4_L30_2024    61.1 kB
    stat/Retau1140_N4_FY/stats_inn_Retau1140_N4_FY.dat Retau1140_N4_FY         120.3 kB
    stat/Retau2000_N0/stats_inn_Retau2000_N0.dat     Retau2000_N0            146.2 kB
    stat/Retau2000_N0.25/stats_inn_Retau2000_N0.25.dat Retau2000_N0.25          89.5 kB
    stat/Retau2000_N0.5/stats_inn_Retau2000_N0.5.dat Retau2000_N0.5           89.5 kB
    stat/Retau2000_N1/stats_inn_Retau2000_N1.dat     Retau2000_N1             89.5 kB
    stat/Retau2000_N2/stats_inn_Retau2000_N2.dat     Retau2000_N2             89.5 kB
    stat/Retau2000_N4/stats_inn_Retau2000_N4.dat     Retau2000_N4             89.5 kB
    stat/Retau3000_N0/stats_inn_Retau3000_N0.dat     Retau3000_N0            120.2 kB
    stat/Retau3000_N0.25/stats_inn_Retau3000_N0.25.dat Retau3000_N0.25         120.0 kB
    stat/Retau3000_N0.5/stats_inn_Retau3000_N0.5.dat Retau3000_N0.5          119.9 kB
    stat/Retau3000_N1/stats_inn_Retau3000_N1.dat     Retau3000_N1            119.9 kB
    stat/Retau3000_N2/stats_inn_Retau3000_N2.dat     Retau3000_N2            119.9 kB
    stat/Retau3000_N4/stats_inn_Retau3000_N4.dat     Retau3000_N4            120.0 kB
  Columns:
      1  y⁺ (cell faces): y+ at radial-velocity nodes (cell faces),
         (R-r)u_tau/nu
      2  y⁺ (cell centres): y+ at cell centres
      3  U_theta+: U_theta+ mean azimuthal velocity in the rotating frame (0
         at the wall; absolute V_theta+ = col3 + N*U_b+*(r/R), U_b+ = Re_b/(2
         Re_tau))
      4  U_r+: U_r+ mean radial velocity (~0)
      5  U_z+: U_z+ mean axial velocity
      6  u_theta,rms+: u_theta,rms+
      7  u_r,rms+: u_r,rms+
      8  u_z,rms+: u_z,rms+
      9  <u_z u_r>+: <u_z u_r>+ Reynolds shear stress, u_r positive towards
         the wall (col9 - col10 = 1 - y/R)
     10  dU_z+/dr+: dU_z+/dr+ (= -dU_z+/dy+)
     11  <p^2>: <p^2> raw mean-square reduced pressure, code units
     12  P+: P+ mean reduced pressure minus its wall value, /(rho u_tau^2)
     13  p_rms+: p_rms+ reduced-pressure r.m.s.
     14  P_k+: P_k+ TKE production = <u_z u_r>+ dU_z+/dy+ (at the cell faces)
     15  <omega_theta>: <omega_theta> mean vorticity, code units
     16  <omega_r>: <omega_r>
     17  <omega_z>: <omega_z>
     18  <omega_theta^2>: <omega_theta^2> mean-square vorticity, code units
     19  <omega_r^2>: <omega_r^2>
     20  <omega_z^2>: <omega_z^2>

* One-point statistics in code (outer) units (stats_out)
  Same statistics as stats_inn in code units (R = 1, u_b = 1/2); rows from the
  third radial node from the axis to the wall (the axis row and the next row
  are not included). Divide by u_τ (summary col 18: U_b⁺ = 0.5/u_τ) to obtain
  wall units. V_θ/(ΩR) = r/R + col3/A, with A = N/2 (paper figure 6).
  Format: ASCII columns; header lines start with #
  Files:
    stat/Retau180_N0/stats_out_Retau180_N0.dat       Retau180_N0              20.0 kB
    stat/Retau180_N0.25/stats_out_Retau180_N0.25.dat Retau180_N0.25           20.1 kB
    stat/Retau180_N0.5/stats_out_Retau180_N0.5.dat   Retau180_N0.5            20.1 kB
    stat/Retau180_N1/stats_out_Retau180_N1.dat       Retau180_N1              20.1 kB
    stat/Retau180_N2/stats_out_Retau180_N2.dat       Retau180_N2              20.1 kB
    stat/Retau180_N4/stats_out_Retau180_N4.dat       Retau180_N4              20.1 kB
    stat/Retau500_N0/stats_out_Retau500_N0.dat       Retau500_N0              34.3 kB
    stat/Retau500_N0.25/stats_out_Retau500_N0.25.dat Retau500_N0.25           34.4 kB
    stat/Retau500_N0.5/stats_out_Retau500_N0.5.dat   Retau500_N0.5            34.4 kB
    stat/Retau500_N1/stats_out_Retau500_N1.dat       Retau500_N1              34.4 kB
    stat/Retau500_N1_L30/stats_out_Retau500_N1_L30.dat Retau500_N1_L30          34.4 kB
    stat/Retau500_N2/stats_out_Retau500_N2.dat       Retau500_N2              34.4 kB
    stat/Retau500_N4/stats_out_Retau500_N4.dat       Retau500_N4              34.4 kB
    stat/Retau1140_N0/stats_out_Retau1140_N0.dat     Retau1140_N0             57.9 kB
    stat/Retau1140_N0.25/stats_out_Retau1140_N0.25.dat Retau1140_N0.25          57.9 kB
    stat/Retau1140_N0.5/stats_out_Retau1140_N0.5.dat Retau1140_N0.5           57.9 kB
    stat/Retau1140_N1/stats_out_Retau1140_N1.dat     Retau1140_N1             57.9 kB
    stat/Retau1140_N2/stats_out_Retau1140_N2.dat     Retau1140_N2             57.9 kB
    stat/Retau1140_N4/stats_out_Retau1140_N4.dat     Retau1140_N4             58.0 kB
    stat/Retau1140_N4_2024/stats_out_Retau1140_N4_2024.dat Retau1140_N4_2024        58.0 kB
    stat/Retau1140_N4_L30/stats_out_Retau1140_N4_L30.dat Retau1140_N4_L30         58.0 kB
    stat/Retau1140_N4_L30_2024/stats_out_Retau1140_N4_L30_2024.dat Retau1140_N4_L30_2024    58.0 kB
    stat/Retau1140_N4_FY/stats_out_Retau1140_N4_FY.dat Retau1140_N4_FY         114.4 kB
    stat/Retau2000_N0/stats_out_Retau2000_N0.dat     Retau2000_N0            138.5 kB
    stat/Retau2000_N0.25/stats_out_Retau2000_N0.25.dat Retau2000_N0.25          85.0 kB
    stat/Retau2000_N0.5/stats_out_Retau2000_N0.5.dat Retau2000_N0.5           85.0 kB
    stat/Retau2000_N1/stats_out_Retau2000_N1.dat     Retau2000_N1             85.0 kB
    stat/Retau2000_N2/stats_out_Retau2000_N2.dat     Retau2000_N2             85.0 kB
    stat/Retau2000_N4/stats_out_Retau2000_N4.dat     Retau2000_N4             85.1 kB
    stat/Retau3000_N0/stats_out_Retau3000_N0.dat     Retau3000_N0            114.1 kB
    stat/Retau3000_N0.25/stats_out_Retau3000_N0.25.dat Retau3000_N0.25         114.0 kB
    stat/Retau3000_N0.5/stats_out_Retau3000_N0.5.dat Retau3000_N0.5          114.0 kB
    stat/Retau3000_N1/stats_out_Retau3000_N1.dat     Retau3000_N1            114.0 kB
    stat/Retau3000_N2/stats_out_Retau3000_N2.dat     Retau3000_N2            114.0 kB
    stat/Retau3000_N4/stats_out_Retau3000_N4.dat     Retau3000_N4            114.1 kB
  Columns:
      1  r/R (cell faces): r/R at radial-velocity nodes (cell faces), 0 = axis
      2  r/R (cell centres): r/R at cell centres
      3  U_theta: U_theta mean azimuthal velocity in the rotating frame, code
         units (V_theta/(Omega R) = r/R + col3/A)
      4  U_r: U_r
      5  U_z: U_z mean axial velocity, code units (u_b = 1/2)
      6  u_theta,rms: u_theta,rms
      7  u_r,rms: u_r,rms
      8  u_z,rms: u_z,rms
      9  <u_z u_r>: <u_z u_r> Reynolds shear stress
     10  (1/Re) dU_z/dr: (1/Re) dU_z/dr viscous stress
     11  <p^2>: <p^2> raw
     12  P: P mean reduced pressure (not wall-referenced)
     13  p_rms: p_rms
     14  <omega_theta>: <omega_theta>
     15  <omega_r>: <omega_r>
     16  <omega_z>: <omega_z>
     17  <omega_theta^2>: <omega_theta^2>
     18  <omega_r^2>: <omega_r^2>
     19  <omega_z^2>: <omega_z^2>

* Mean axial velocity defect (defect)
  Rows from the axis to the wall. Col 3 divided by N gives (U_CL − U_z)/(ΩR)
  as in figure 3(b) of the paper; col 4 as in figure 3(a).
  Format: ASCII columns; header lines start with #
  Files:
    stat/Retau180_N0/defect_Retau180_N0.dat          Retau180_N0               4.4 kB
    stat/Retau180_N0.25/defect_Retau180_N0.25.dat    Retau180_N0.25            4.4 kB
    stat/Retau180_N0.5/defect_Retau180_N0.5.dat      Retau180_N0.5             4.4 kB
    stat/Retau180_N1/defect_Retau180_N1.dat          Retau180_N1               4.4 kB
    stat/Retau180_N2/defect_Retau180_N2.dat          Retau180_N2               4.4 kB
    stat/Retau180_N4/defect_Retau180_N4.dat          Retau180_N4               4.4 kB
    stat/Retau500_N0/defect_Retau500_N0.dat          Retau500_N0               6.5 kB
    stat/Retau500_N0.25/defect_Retau500_N0.25.dat    Retau500_N0.25            9.7 kB
    stat/Retau500_N0.5/defect_Retau500_N0.5.dat      Retau500_N0.5             9.7 kB
    stat/Retau500_N1/defect_Retau500_N1.dat          Retau500_N1               9.6 kB
    stat/Retau500_N1_L30/defect_Retau500_N1_L30.dat  Retau500_N1_L30           6.5 kB
    stat/Retau500_N2/defect_Retau500_N2.dat          Retau500_N2               9.6 kB
    stat/Retau500_N4/defect_Retau500_N4.dat          Retau500_N4               9.6 kB
    stat/Retau1140_N0/defect_Retau1140_N0.dat        Retau1140_N0             15.5 kB
    stat/Retau1140_N0.25/defect_Retau1140_N0.25.dat  Retau1140_N0.25          15.4 kB
    stat/Retau1140_N0.5/defect_Retau1140_N0.5.dat    Retau1140_N0.5           15.3 kB
    stat/Retau1140_N1/defect_Retau1140_N1.dat        Retau1140_N1             15.3 kB
    stat/Retau1140_N2/defect_Retau1140_N2.dat        Retau1140_N2             15.2 kB
    stat/Retau1140_N4/defect_Retau1140_N4.dat        Retau1140_N4             15.2 kB
    stat/Retau1140_N4_2024/defect_Retau1140_N4_2024.dat Retau1140_N4_2024        15.2 kB
    stat/Retau1140_N4_L30/defect_Retau1140_N4_L30.dat Retau1140_N4_L30         15.2 kB
    stat/Retau1140_N4_L30_2024/defect_Retau1140_N4_L30_2024.dat Retau1140_N4_L30_2024    15.3 kB
    stat/Retau1140_N4_FY/defect_Retau1140_N4_FY.dat  Retau1140_N4_FY          28.7 kB
    stat/Retau2000_N0/defect_Retau2000_N0.dat        Retau2000_N0             35.1 kB
    stat/Retau2000_N0.25/defect_Retau2000_N0.25.dat  Retau2000_N0.25          22.0 kB
    stat/Retau2000_N0.5/defect_Retau2000_N0.5.dat    Retau2000_N0.5           21.9 kB
    stat/Retau2000_N1/defect_Retau2000_N1.dat        Retau2000_N1             21.8 kB
    stat/Retau2000_N2/defect_Retau2000_N2.dat        Retau2000_N2             21.8 kB
    stat/Retau2000_N4/defect_Retau2000_N4.dat        Retau2000_N4             21.7 kB
    stat/Retau3000_N0/defect_Retau3000_N0.dat        Retau3000_N0             29.1 kB
    stat/Retau3000_N0.25/defect_Retau3000_N0.25.dat  Retau3000_N0.25          29.0 kB
    stat/Retau3000_N0.5/defect_Retau3000_N0.5.dat    Retau3000_N0.5           28.9 kB
    stat/Retau3000_N1/defect_Retau3000_N1.dat        Retau3000_N1             28.8 kB
    stat/Retau3000_N2/defect_Retau3000_N2.dat        Retau3000_N2             28.7 kB
    stat/Retau3000_N4/defect_Retau3000_N4.dat        Retau3000_N4             28.6 kB
  Columns:
      1  y/R: y/R at cell centres
      2  y+: y+ at cell centres
      3  (U_CL - U_z)/u_b: (U_CL - U_z)/u_b velocity defect in bulk units
         (divide by N to get (U_CL - U_z)/(Omega R))
      4  (U_CL - U_z)/u_tau: (U_CL - U_z)/u_tau velocity defect in wall units

* Log-law and power-law diagnostic functions (diagnostic)
  Rows from the axis to the wall, at cell faces. Col 3 is the diagnostic
  function Ξ = y⁺dU⁺/dy⁺ of figure 2(b) of the paper; col 5 = 1 at the wall.
  Format: ASCII columns; header lines start with #
  Files:
    stat/Retau180_N0/diagnostic_Retau180_N0.dat      Retau180_N0               7.1 kB
    stat/Retau180_N0.25/diagnostic_Retau180_N0.25.dat Retau180_N0.25            7.2 kB
    stat/Retau180_N0.5/diagnostic_Retau180_N0.5.dat  Retau180_N0.5             7.2 kB
    stat/Retau180_N1/diagnostic_Retau180_N1.dat      Retau180_N1               7.1 kB
    stat/Retau180_N2/diagnostic_Retau180_N2.dat      Retau180_N2               7.1 kB
    stat/Retau180_N4/diagnostic_Retau180_N4.dat      Retau180_N4               7.1 kB
    stat/Retau500_N0/diagnostic_Retau500_N0.dat      Retau500_N0              11.5 kB
    stat/Retau500_N0.25/diagnostic_Retau500_N0.25.dat Retau500_N0.25           11.5 kB
    stat/Retau500_N0.5/diagnostic_Retau500_N0.5.dat  Retau500_N0.5            11.5 kB
    stat/Retau500_N1/diagnostic_Retau500_N1.dat      Retau500_N1              11.5 kB
    stat/Retau500_N1_L30/diagnostic_Retau500_N1_L30.dat Retau500_N1_L30          11.6 kB
    stat/Retau500_N2/diagnostic_Retau500_N2.dat      Retau500_N2              11.5 kB
    stat/Retau500_N4/diagnostic_Retau500_N4.dat      Retau500_N4              11.5 kB
    stat/Retau1140_N0/diagnostic_Retau1140_N0.dat    Retau1140_N0             18.9 kB
    stat/Retau1140_N0.25/diagnostic_Retau1140_N0.25.dat Retau1140_N0.25          18.8 kB
    stat/Retau1140_N0.5/diagnostic_Retau1140_N0.5.dat Retau1140_N0.5           18.8 kB
    stat/Retau1140_N1/diagnostic_Retau1140_N1.dat    Retau1140_N1             18.8 kB
    stat/Retau1140_N2/diagnostic_Retau1140_N2.dat    Retau1140_N2             18.8 kB
    stat/Retau1140_N4/diagnostic_Retau1140_N4.dat    Retau1140_N4             18.9 kB
    stat/Retau1140_N4_2024/diagnostic_Retau1140_N4_2024.dat Retau1140_N4_2024        18.9 kB
    stat/Retau1140_N4_L30/diagnostic_Retau1140_N4_L30.dat Retau1140_N4_L30         18.9 kB
    stat/Retau1140_N4_L30_2024/diagnostic_Retau1140_N4_L30_2024.dat Retau1140_N4_L30_2024    18.9 kB
    stat/Retau1140_N4_FY/diagnostic_Retau1140_N4_FY.dat Retau1140_N4_FY          36.4 kB
    stat/Retau2000_N0/diagnostic_Retau2000_N0.dat    Retau2000_N0             43.9 kB
    stat/Retau2000_N0.25/diagnostic_Retau2000_N0.25.dat Retau2000_N0.25          27.3 kB
    stat/Retau2000_N0.5/diagnostic_Retau2000_N0.5.dat Retau2000_N0.5           27.3 kB
    stat/Retau2000_N1/diagnostic_Retau2000_N1.dat    Retau2000_N1             27.3 kB
    stat/Retau2000_N2/diagnostic_Retau2000_N2.dat    Retau2000_N2             27.3 kB
    stat/Retau2000_N4/diagnostic_Retau2000_N4.dat    Retau2000_N4             27.3 kB
    stat/Retau3000_N0/diagnostic_Retau3000_N0.dat    Retau3000_N0             36.2 kB
    stat/Retau3000_N0.25/diagnostic_Retau3000_N0.25.dat Retau3000_N0.25          36.3 kB
    stat/Retau3000_N0.5/diagnostic_Retau3000_N0.5.dat Retau3000_N0.5           36.3 kB
    stat/Retau3000_N1/diagnostic_Retau3000_N1.dat    Retau3000_N1             36.3 kB
    stat/Retau3000_N2/diagnostic_Retau3000_N2.dat    Retau3000_N2             36.3 kB
    stat/Retau3000_N4/diagnostic_Retau3000_N4.dat    Retau3000_N4             36.3 kB
  Columns:
      1  y/R: y/R at cell faces
      2  y+: y+ at cell faces
      3  y⁺ dU_z⁺/dy⁺: y+ dU_z+/dy+ (log-law diagnostic function)
      4  (y⁺/U_z⁺) dU_z⁺/dy⁺: (y+/U_z+) dU_z+/dy+ (power-law diagnostic
         function)
      5  dU_z+/dy+: dU_z+/dy+
      6  U_z+: U_z+ interpolated to the cell faces

* Global flow properties of every case (flowprop, 24 values per case)
  One row per case, same order as the cases table; values from the
  flowprop.dat file of each case (post-processing program
  statistics_rotating.f), without the passive-scalar entries of the 36-value
  line.
  Format: ASCII columns; header lines start with #
  Files:
    stat/flowprop_all_cases.dat                      all                      18.2 kB
  Columns:
      1  Re_b: Re_b
      2  Re_tau: Re_tau
      3  lambda: lambda = f friction factor 8 tau_w/(rho u_b^2)
      4  u_tau: u_tau in code units (= u_tau/(2 u_b))
      5  U_CL+: U_CL+ centreline velocity
      6  peak ⟨u_z'²⟩⁺: peak <u_z^2>+
      7  y⁺ of peak ⟨u_z'²⟩: y+ of col 6
      8  peak P_k⁺: peak TKE production+
      9  y⁺ of peak P_k: y+ of col 8
     10  peak −(ε+D_ν)⁺: peak of -(eps+D_nu)+ (TKE dissipation + viscous
         diffusion); not valid, should not be used
     11  y⁺ of peak −(ε+D_ν): y+ of col 10
     12  d2(<u_z^2>+/2)/dy+2: d2(<u_z^2>+/2)/dy+2 at wall
     13  d2k+/dy+2: d2k+/dy+2 at wall (wall dissipation)
     14  eta+: eta+ at wall (Kolmogorov length, col13^-1/4)
     15  peak ⟨u_r'²⟩⁺: peak <u_r^2>+
     16  y⁺ of peak ⟨u_r'²⟩: y+ of col 15
     17  peak ⟨u_θ'²⟩⁺: peak <u_theta^2>+
     18  y⁺ of peak ⟨u_θ'²⟩: y+ of col 17
     19  peak ⟨u_z'u_r'⟩⁺: peak <u_z u_r>+
     20  y⁺ of peak ⟨u_z'u_r'⟩: y+ of col 19
     21  ⟨p'²⟩⁺ at wall: <p^2>+ at wall (reduced pressure)
     22  peak ⟨p'²⟩⁺: peak <p^2>+
     23  y⁺ of peak ⟨p'²⟩: y+ of col 22
     24  mean wall pressure: mean wall pressure, code units

* Drag-reduction tables of the authors (DR_RETAU*.dat)
  One row per rotating case at fixed nominal Re_τ0 (N = 0.25, 0.5, 1, 2, 4;
  the Re_τ0 ≈ 2000 table has no N = 2 entry). DR as a fraction.
  summary_all_cases.dat lists all cases.
  Format: ASCII columns; header lines start with #
  Files:
    drag_reduction/DR_RETAU500.dat                   Retau500                  1.8 kB
    drag_reduction/DR_RETAU1140.dat                  Retau1140                 1.8 kB
    drag_reduction/DR_RETAU2000.dat                  Retau2000                 1.7 kB
    drag_reduction/DR_RETAU3000.dat                  Retau3000                 1.8 kB
  Columns:
      1  N: rotation number ΩR/u_b
      2  Re_b: bulk Reynolds number
      3  Re_τ: friction Reynolds number
      4  λ: friction factor 8τ_w/(ρu_b²)
      5  DR: 1 − λ/λ_0 (fraction)
      6  DR_net(code): DR − 16N²/(λ_0 Re_b), net drag reduction as defined in
         the post-processing; not used in the paper

* Predictive friction law of the paper (model curves, not DNS)
  Friction law obtained by matching the log law (κ = 0.387, B = 4.53) with the
  power-law defect (3.4)–(3.5) of the paper, as plotted in figure 4; generated
  by the authors' programs ubp.f / ubp0.f.
  Format: ASCII columns; header lines start with #
  Files:
    model/friction_model_N0.dat                      model N=0                 6.0 kB
    model/friction_model_N0.25.dat                   model N=0.25              6.1 kB
    model/friction_model_N0.5.dat                    model N=0.5               6.1 kB
    model/friction_model_N1.0.dat                    model N=1.0               6.1 kB
    model/friction_model_N2.0.dat                    model N=2.0               6.1 kB
    model/friction_model_N4.0.dat                    model N=4.0               6.1 kB
  Columns:
      1  Re_b: bulk Reynolds number
      2  Re_τ: friction Reynolds number
      3  N U_b⁺: ΩR/u_τ
      4  U_b⁺: u_b/u_τ
      5  λ: friction factor 8/U_b⁺²
      6  φ(N): defect coefficient (eq. 3.5a)
      7  α(N): defect exponent (eq. 3.5b)
      8  η*: matching wall distance y/R from the iterative solution
      9  η*_a: asymptotic estimate of col 8

OTHER FILES
-----------
  paper/paper.pdf
      Published article (J. Fluid Mech. 996, A24, 2024), open access under CC
      BY 4.0.
  planes/Retau500_N0/Uz_wallparallel_yp9_Retau500_N0.q.gz
      Case Retau500_N0 (Re_τ0 ≈ 495 without rotation (N = 0): Re_b = 17000,
      Re_τ = 495, grid N_θ×N_r×N_z = 768×96×768, L_z = 15R, snapshot 01601):
      instantaneous axial velocity U_z/u_τ (total, not fluctuation) on the
      cylindrical shell r/R = 0.98229 (y⁺ = 8.8). Plot3D function file,
      Fortran sequential unformatted, little endian, gzip-compressed: record 1
      = 4 int32 (N_θ+1, 1, N_z, 1) = (769, 1, 768, 1); record 2 = (N_θ+1)·N_z
      float32, θ index fastest, last θ point duplicates the first. Grid: θ_i =
      2π(i−1)/N_θ, z_k = L_z(k−1)/N_z, L_z = 15R. Same convention as the pipe
      dataset.
  planes/Retau500_N0/Uz_crosssection_Retau500_N0.q.gz
      Case Retau500_N0: instantaneous axial velocity U_z/u_τ on a cross-
      sectional (r–θ) plane, same snapshot as the shell. Plot3D function file
      as above: record 1 = 4 int32 (769, 96, 1, 1); record 2 = 769×96 float32,
      θ fastest, radial index j from the axis to the wall; r_j from
      radial_grid_Retau500_N0.dat (col 3).
  planes/Retau500_N0/radial_grid_Retau500_N0.dat
      Radial grid of case Retau500_N0: j, face radius and cell-centre radius
      r/R (copy of the solver's radcor.out).
  planes/Retau500_N1/Uz_wallparallel_yp7_Retau500_N1.q.gz
      Case Retau500_N1 (Re_τ0 ≈ 495 with rotation number N = ΩR/u_b = 1 (Re_b
      = 17000, Re_τ = 412), grid 768×96×768, L_z = 15R, snapshot 04001):
      instantaneous axial velocity U_z/u_τ (total, not fluctuation) on the
      cylindrical shell r/R = 0.98229 (y⁺ = 7.3). Plot3D function file,
      Fortran sequential unformatted, little endian, gzip-compressed: record 1
      = 4 int32 (N_θ+1, 1, N_z, 1) = (769, 1, 768, 1); record 2 = (N_θ+1)·N_z
      float32, θ index fastest, last θ point duplicates the first. Grid: θ_i =
      2π(i−1)/N_θ, z_k = L_z(k−1)/N_z, L_z = 15R. Same convention as the pipe
      dataset.
  planes/Retau500_N1/Uz_crosssection_Retau500_N1.q.gz
      Case Retau500_N1: instantaneous axial velocity U_z/u_τ on a cross-
      sectional (r–θ) plane, same snapshot as the shell. Plot3D function file
      as above: record 1 = 4 int32 (769, 96, 1, 1); record 2 = 769×96 float32,
      θ fastest, radial index j from the axis to the wall; r_j from
      radial_grid_Retau500_N1.dat (col 3).
  planes/Retau500_N1/radial_grid_Retau500_N1.dat
      Radial grid of case Retau500_N1: j, face radius and cell-centre radius
      r/R (copy of the solver's radcor.out).
  planes/Retau500_N4/Uz_wallparallel_yp7_Retau500_N4.q.gz
      Case Retau500_N4 (Re_τ0 ≈ 495 with rotation number N = ΩR/u_b = 4 (Re_b
      = 17000, Re_τ = 377), grid 768×96×768, L_z = 15R, snapshot 00451):
      instantaneous axial velocity U_z/u_τ (total, not fluctuation) on the
      cylindrical shell r/R = 0.98229 (y⁺ = 6.7). Plot3D function file,
      Fortran sequential unformatted, little endian, gzip-compressed: record 1
      = 4 int32 (N_θ+1, 1, N_z, 1) = (769, 1, 768, 1); record 2 = (N_θ+1)·N_z
      float32, θ index fastest, last θ point duplicates the first. Grid: θ_i =
      2π(i−1)/N_θ, z_k = L_z(k−1)/N_z, L_z = 15R. Same convention as the pipe
      dataset.
  planes/Retau500_N4/Uz_crosssection_Retau500_N4.q.gz
      Case Retau500_N4: instantaneous axial velocity U_z/u_τ on a cross-
      sectional (r–θ) plane, same snapshot as the shell. Plot3D function file
      as above: record 1 = 4 int32 (769, 96, 1, 1); record 2 = 769×96 float32,
      θ fastest, radial index j from the axis to the wall; r_j from
      radial_grid_Retau500_N4.dat (col 3).
  planes/Retau500_N4/radial_grid_Retau500_N4.dat
      Radial grid of case Retau500_N4: j, face radius and cell-centre radius
      r/R (copy of the solver's radcor.out).
  planes/Retau3000_N1/Uz_wallparallel_yp7_Retau3000_N1.q.gz
      Case Retau3000_N1 (Re_τ0 ≈ 3020 with rotation number N = ΩR/u_b = 1
      (Re_b = 133000, Re_τ = 2275), grid 4608×327×4608, L_z = 15R, snapshot
      00764): instantaneous axial velocity U_z/u_τ (total, not fluctuation) on
      the cylindrical shell r/R = 0.99701 (y⁺ = 6.8). Plot3D function file,
      Fortran sequential unformatted, little endian, gzip-compressed: record 1
      = 4 int32 (N_θ+1, 1, N_z, 1) = (4609, 1, 4608, 1); record 2 =
      (N_θ+1)·N_z float32, θ index fastest, last θ point duplicates the first.
      Grid: θ_i = 2π(i−1)/N_θ, z_k = L_z(k−1)/N_z, L_z = 15R. Same convention
      as the pipe dataset.
  planes/Retau3000_N1/Uz_crosssection_Retau3000_N1.q.gz
      Case Retau3000_N1: instantaneous axial velocity U_z/u_τ on a cross-
      sectional (r–θ) plane, same snapshot as the shell. Plot3D function file
      as above: record 1 = 4 int32 (4609, 327, 1, 1); record 2 = 4609×327
      float32, θ fastest, radial index j from the axis to the wall; r_j from
      radial_grid_Retau3000_N1.dat (col 3).
  planes/Retau3000_N1/radial_grid_Retau3000_N1.dat
      Radial grid of case Retau3000_N1: j, face radius and cell-centre radius
      r/R (copy of the solver's radcor.out).
  planes/Retau3000_N4/Uz_wallparallel_yp5_Retau3000_N4.q.gz
      Case Retau3000_N4 (Re_τ0 ≈ 3020 with rotation number N = ΩR/u_b = 4
      (Re_b = 133000, Re_τ = 1699), grid 4608×327×4608, L_z = 15R, snapshot
      00414): instantaneous axial velocity U_z/u_τ (total, not fluctuation) on
      the cylindrical shell r/R = 0.99701 (y⁺ = 5.1). Plot3D function file,
      Fortran sequential unformatted, little endian, gzip-compressed: record 1
      = 4 int32 (N_θ+1, 1, N_z, 1) = (4609, 1, 4608, 1); record 2 =
      (N_θ+1)·N_z float32, θ index fastest, last θ point duplicates the first.
      Grid: θ_i = 2π(i−1)/N_θ, z_k = L_z(k−1)/N_z, L_z = 15R. Same convention
      as the pipe dataset.
  planes/Retau3000_N4/Uz_crosssection_Retau3000_N4.q.gz
      Case Retau3000_N4: instantaneous axial velocity U_z/u_τ on a cross-
      sectional (r–θ) plane, same snapshot as the shell. Plot3D function file
      as above: record 1 = 4 int32 (4609, 327, 1, 1); record 2 = 4609×327
      float32, θ fastest, radial index j from the axis to the wall; r_j from
      radial_grid_Retau3000_N4.dat (col 3).
  planes/Retau3000_N4/radial_grid_Retau3000_N4.dat
      Radial grid of case Retau3000_N4: j, face radius and cell-centre radius
      r/R (copy of the solver's radcor.out).
  gallery/spinning_pipe.mp4
      Video 'Spinning pipes' (entry V0080 of the APS DFD Gallery of Fluid
      Motion, 2023) by M. Xiao, A. Ceci, P. Orlandi, S. Pirozzoli: 3 min
      narrated presentation of the rotating-pipe DNS with flow animations. 279
      MB, 1920×1080 H.264.

CONTACT
-------
  sergio.pirozzoli@uniroma1.it

(README generated 2026-11-28)
