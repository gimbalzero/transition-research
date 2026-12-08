DNS DATABASE OF TURBULENT FLOWS — Turbulent square duct flow
============================================================
https://newton.dma.uniroma1.it/square_duct/

DNS of pressure-driven flow in a square duct, Re*_τ ≈ 150–2000

Authors: Sergio Pirozzoli, Davide Modesti, Paolo Orlandi, Francesco Grasso

DESCRIPTION
-----------
Direct numerical simulation of fully developed turbulent flow in a straight
duct of square cross-section (side 2h, length 6πh), driven by a uniform
pressure gradient. Friction Reynolds numbers based on the perimeter-averaged
wall shear stress range from Re*_τ ≈ 150 to ≈ 1055 (Pirozzoli et al. 2018),
plus a case at Re*_τ ≈ 2041 from Modesti & Pirozzoli (2022). The flow develops
the well-known corner secondary motions (eight counter-rotating cells), of the
order of 1–2% of the bulk velocity.

The DNS use a fourth-order co-located finite-difference compressible solver
run at very low Mach number (turbulence Mach number below 0.01), i.e. close to
incompressible.

The dataset contains 2-D cross-sectional maps of mean velocity, Reynolds
stresses, mean streamwise vorticity and secondary-flow stream function (one
quadrant), and full-section budgets of the normal Reynolds stresses. Further
statistics (Modesti 2020) are available at 4TU.ResearchData,
doi:10.4121/uuid:3226d808-f354-47b1-b6f8-3a8048215193.

REFERENCES — please cite when using these data
----------------------------------------------
[1] S. Pirozzoli, D. Modesti, P. Orlandi, F. Grasso (2018). Turbulence and
secondary motions in square duct flow. J. Fluid Mech. 840, 631–655.
https://doi.org/10.1017/jfm.2018.66
[2] D. Modesti, S. Pirozzoli, P. Orlandi, F. Grasso (2018). On the role of
secondary motions in turbulent square duct flow. J. Fluid Mech. 847, R1.
https://doi.org/10.1017/jfm.2018.391
[3] D. Modesti (2020). A priori tests of eddy viscosity models in square duct
flow. Theor. Comput. Fluid Dyn. 34, 713–734.
https://doi.org/10.1007/s00162-020-00545-9
[4] D. Modesti, S. Pirozzoli (2022). Direct numerical simulation of forced
thermal convection in square ducts up to Re_τ ≈ 2000. J. Fluid Mech. 941, A16.
https://doi.org/10.1017/jfm.2022.294

LICENSE
-------
All data on this site are released under the Creative Commons Attribution 4.0
International license (CC BY 4.0): you may share and adapt them for any
purpose, provided you cite the reference paper(s) given for each dataset.

CASES
-----
  Re*_τ = hu*_τ/ν  Re_b = 2hu_b/ν  N_x × N_y × N_z  L_x × L_y × L_z  Files                              
  ---------------  --------------  ---------------  ---------------  -----------------------------------
  150              4410            512×128×128      6πh×2h×2h        budgetsyz_ret150, plotyz_Retau150  
  227              7000            640×144×144      6πh×2h×2h        budgetsyz_ret250, plotyz_Retau220  
  519              17800           1024×256×256     6πh×2h×2h        budgetsyz_ret500, plotyz_Retau500  
  1055             40000           2048×512×512     6πh×2h×2h        budgetsyz_ret1000, plotyz_Retau1000
  2041             84000           4096×1024×1024   6πh×2h×2h        plotyz_Retau2000                   

DATA FILES
----------
Tabular files are plain ASCII, one row per point, columns separated by blanks.
Lines that do not contain only numbers (headers, lines starting with '#' or
'*') are comments.

* Mean velocity, Reynolds stresses and secondary flow in the cross-section (one quadrant)
  Statistics averaged in time and along the duct, and folded onto the lower-
  left quadrant (−1 < y/h, z/h < 0) using the duct symmetries. '+'/'*'
  quantities use the perimeter-averaged friction velocity u*_τ. The file names
  give a nominal Re_τ; the actual Re*_τ are 150, 227, 519, 1055, 2041. In
  plotyz_Retau1000.dat (Re*_τ = 1055) the secondary-flow columns 5, 6 and
  10–14 are not available and are written as “-”.
  Format: Tecplot ASCII (POINT packing, ordered I×J zone; 64², 72², 128²,
  256², 512² points for A, B, C, D, F). 20 header lines (21 for
  plotyz_Retau1000.dat, which has one '#' comment line), then one row per
  point with 14 columns; column 1 (z) varies slowest.
  Files:
    stat/plotyz_Retau150.dat                         A                       948.0 kB
    stat/plotyz_Retau220.dat                         B                         1.2 MB
    stat/plotyz_Retau500.dat                         C                         3.8 MB
    stat/plotyz_Retau1000.dat                        D                        15.1 MB
    stat/plotyz_Retau2000.dat                        F                       110.4 MB
  Columns:
      1  z/h: spanwise cross-stream coordinate, duct centre at 0, walls at ±1
         (h = duct half-side); lower-left quadrant only, −1 < z/h < 0
      2  y/h: vertical cross-stream coordinate, −1 < y/h < 0
      3  U/u_b: mean streamwise velocity in bulk units
      4  U/u*_τ: mean streamwise velocity scaled by the perimeter-averaged
         friction velocity u*_τ
      5  V/u_b: mean secondary velocity along y, bulk units
      6  W/u_b: mean secondary velocity along z, bulk units
      7  ⟨u'u'⟩/u*_τ²: streamwise velocity variance in global wall units
      8  ⟨v'v'⟩/u*_τ²: y-velocity variance in global wall units
      9  ⟨w'w'⟩/u*_τ²: z-velocity variance in global wall units
     10  ⟨u'v'⟩/u*_τ²: Reynolds shear stress u'v' in global wall units
         (negative near the wall y = −h)
     11  ⟨u'w'⟩/u*_τ²: Reynolds shear stress u'w' in global wall units
     12  ⟨v'w'⟩/u*_τ²: secondary Reynolds shear stress v'w' in global wall
         units
     13  Ω_x h/u_b: mean streamwise vorticity, bulk units
     14  ψ/(u_b h): stream function of the mean secondary flow, bulk units

* Budgets of the normal Reynolds stresses in the full cross-section
  All budget terms scaled by ρ_w u*_τ³/δv* (global wall units). Full cross-
  section, not symmetrised. The terms close exactly as −C + P − ε − T + Π = 0
  (relative residual ≈ 1e−16). Note the sign conventions: ε (cols 11–13) is
  stored positive, and T (cols 14–16) has the opposite of the usual sign.
  Format: Tecplot ASCII 'plotxy' format: one line 'zone i=N , j=N', then N²
  rows of 19 columns (N = 128, 144, 256, 512). Large files (9–150 MB).
  Files:
    stat/budgetsyz_ret150.dat                        A                         9.4 MB
    stat/budgetsyz_ret250.dat                        B                        11.8 MB
    stat/budgetsyz_ret500.dat                        C                        37.4 MB
    stat/budgetsyz_ret1000.dat                       D                       149.7 MB
  Columns:
      1  z/h: cross-stream coordinate z/h (−1…1, full section); listed as y/h
         in readme_budgets.txt
      2  y/h: other cross-stream coordinate y/h (−1…1); listed as z/h in
         readme_budgets.txt
      3  (col1+h)/δv*: distance from the wall at col1 = −1, in global viscous
         units δv* = ν/u*_τ
      4  (col2+h)/δv*: distance from the wall at col2 = −1, in global viscous
         units
      5  C₁₁: mean-flow convection of ⟨u'u'⟩
      6  C₂₂: mean-flow convection of ⟨v'v'⟩
      7  C₃₃: mean-flow convection of ⟨w'w'⟩ (mislabelled 'convection_22' in
         readme_budgets.txt)
      8  P₁₁: production of ⟨u'u'⟩
      9  P₂₂: production of ⟨v'v'⟩
     10  P₃₃: production of ⟨w'w'⟩
     11  ε₁₁: dissipation of ⟨u'u'⟩, stored as a positive number (sink)
     12  ε₂₂: dissipation of ⟨v'v'⟩, positive. Zero at the walls col2 = ±1
     13  ε₃₃: dissipation of ⟨w'w'⟩, positive. Zero at the walls col1 = ±1
     14  T₁₁: transport (turbulent + viscous diffusion) of ⟨u'u'⟩, stored with
         the sign of a loss (negative at the wall where viscous diffusion is a
         gain)
     15  T₂₂: transport of ⟨v'v'⟩, same sign convention
     16  T₃₃: transport of ⟨w'w'⟩, same sign convention
     17  Π₁₁: pressure term (velocity–pressure-gradient correlation) of ⟨u'u'⟩
     18  Π₂₂: pressure term of ⟨v'v'⟩
     19  Π₃₃: pressure term of ⟨w'w'⟩

OTHER FILES
-----------
  stat/readme_budgets.txt
      Column list of the budgetsyz files. Column 7 is mislabelled and columns
      1 and 2 are given in the order y, z instead of z, y; the column
      descriptions on this page apply.
  paper/paper.pdf
      Submitted manuscript (January 2018) of Pirozzoli et al., J. Fluid Mech.
      840, 631–655 (2018).
  paper/paper_DM.pdf
      Author version of Modesti et al., J. Fluid Mech. 847, R1 (2018).
  paper/Modesti2020_Article_APrioriTestsOfEddyViscosityMod.pdf
      Published open-access version of Modesti, Theor. Comput. Fluid Dyn. 34,
      713–734 (2020).

CONTACT
-------
  sergio.pirozzoli@uniroma1.it

(README generated 2026-11-28)

-------------------------------------------------------------------
Repository note: the plotyz_Retau*.dat cross-section maps (Re*_tau = 150, 227, 519, 1055)
were downloaded 2026-12 from newton.dma.uniroma1.it/square_duct and stored as float32 .npz
(z, y, U/u_b, U/u*_tau, V, W, uv, uw; arrays indexed [iz, iy], lower-left quadrant).
Citation: Pirozzoli, Modesti, Orlandi & Grasso (2018) J. Fluid Mech. 840, 631-655. CC BY 4.0.
