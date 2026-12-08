DNS DATABASE OF TURBULENT FLOWS — Supersonic turbulent square duct flow
=======================================================================
https://newton.dma.uniroma1.it/supduct/

Compressible DNS of square duct flow at M_b = 1.5 and 3, Re*_τ up to ≈ 500

Authors: Davide Modesti, Sergio Pirozzoli, Francesco Grasso

DESCRIPTION
-----------
Direct numerical simulation of fully developed compressible turbulent flow in
a square duct (side 2h, length 6πh) with isothermal walls, at bulk Mach
numbers M_b = u_b/c_w from 0.2 to 3 and friction Reynolds numbers up to Re*_τ
≈ 500 (based on the perimeter-averaged wall shear stress). The secondary
motions are only weakly affected by compressibility.

This dataset contains the supersonic cases D15A (M_b = 1.5, Re*_τ ≈ 228), D15B
(M_b = 1.5, Re*_τ ≈ 507) and D3 (M_b = 3, Re*_τ ≈ 483): 2-D maps on one
quadrant of the cross-section of mean density, velocity and pressure, and of
the density-weighted Reynolds stresses.

REFERENCES — please cite when using these data
----------------------------------------------
[1] D. Modesti, S. Pirozzoli, F. Grasso (2019). Direct numerical simulation of
developed compressible flow in square ducts. Int. J. Heat Fluid Flow 76,
130–140.  https://doi.org/10.1016/j.ijheatfluidflow.2019.02.002

LICENSE
-------
All data on this site are released under the Creative Commons Attribution 4.0
International license (CC BY 4.0): you may share and adapt them for any
purpose, provided you cite the reference paper(s) given for each dataset.

CASES
-----
  M_b = u_b/c_w  Re_b = 2ρ_w u_b h/μ_w  Re*_τ = h/δ*_v  N_x × N_y × N_z  L_x × L_y × L_z
  -------------  ---------------------  --------------  ---------------  ---------------
  1.5            6000                   228             512×128×128      6πh×2h×2h      
  1.5            14600                  507             1024×256×256     6πh×2h×2h      
  3              9760                   483             1024×256×256     6πh×2h×2h      

DATA FILES
----------
Tabular files are plain ASCII, one row per point, columns separated by blanks.
Lines that do not contain only numbers (headers, lines starting with '#' or
'*') are comments.

* Mean flow and Reynolds stresses in the duct cross-section (one quadrant)
  Averaged in time and along the duct, and folded onto the lower-left quadrant
  (−1 < y/h, z/h < 0) by symmetry. '+' and τ_w refer to the perimeter-averaged
  wall shear stress τ*_w and friction velocity u*_τ = (τ*_w/ρ_w)^½. The Re in
  the file titles (220, 500, 500) are nominal; the paper gives Re*_τ = 228,
  507, 483.
  Format: Tecplot ASCII (POINT packing, ordered I×J zone: 64×64 for D15A,
  128×128 for D15B and D3). 19 header lines (TITLE, VARIABLES, ZONE), then one
  row per point with 13 columns; column 1 (y) varies fastest.
  Files:
    stat/D15A.dat                                    D15A                    877.2 kB
    stat/D15B.dat                                    D15B                      3.5 MB
    stat/D3.dat                                      D3                        3.5 MB
  Columns:
      1  y/h: cross-stream coordinate, duct centre at 0, wall at −1 (h = duct
         half-side); lower-left quadrant only
      2  z/h: other cross-stream coordinate, −1 < z/h < 0
      3  ρ/ρ_w: mean density scaled by the mean wall density
      4  u⁺: mean streamwise velocity scaled by the global (perimeter-
         averaged) friction velocity u*_τ
      5  v⁺: mean secondary velocity along y, scaled by u*_τ
      6  w⁺: mean secondary velocity along z, scaled by u*_τ
      7  p/p_w: mean pressure scaled by the mean wall pressure
      8  ⟨u''u''⟩/u_τ²: streamwise normal stress (Favre fluctuations, not
         multiplied by the density) in wall units u_τ² = τ*_w/ρ_w; multiply by
         ρ/ρ_w (column 3) for the density-weighted stress ρ⟨u''u''⟩/τ*_w. The
         file header labels it (rho u2)/tauw
      9  ⟨v''v''⟩/u_τ²: normal stress along y, same scaling as column 8
         (header label (rho v2)/tauw)
     10  ⟨w''w''⟩/u_τ²: normal stress along z, same scaling as column 8
         (header label (rho w2)/tauw)
     11  ⟨u''v''⟩/u_τ²: shear stress u''v'', same scaling as column 8 (header
         label (rho uv)/tauw)
     12  ⟨u''w''⟩/u_τ²: shear stress u''w'', same scaling as column 8 (header
         label (rho uw)/tauw)
     13  ⟨v''w''⟩/u_τ²: secondary shear stress v''w'', same scaling as column
         8 (header label (rho vw)/tauw)

OTHER FILES
-----------
  paper/paper.pdf
      Preprint (5 February 2019) of Modesti, Pirozzoli & Grasso, Int. J. Heat
      Fluid Flow 76, 130–140 (2019).

CONTACT
-------
  sergio.pirozzoli@uniroma1.it

(README generated 2026-11-28)
