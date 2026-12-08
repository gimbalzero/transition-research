DNS DATABASE OF TURBULENT FLOWS — Turbulent plane Couette flow
==============================================================
https://newton.dma.uniroma1.it/couette/

Incompressible DNS of plane Couette flow up to Re_τ ≈ 1000

Authors: Sergio Pirozzoli, Matteo Bernardini, Paolo Orlandi

DESCRIPTION
-----------
Direct numerical simulation of turbulent plane Couette flow (two parallel
walls moving in opposite directions with speeds ±u_c, no pressure gradient) at
friction Reynolds numbers Re_τ ≈ 171, 260, 507 and 986, in a very large 18πh ×
2h × 8πh box (h = channel half-height) that accommodates the large-scale
streaks/rollers filling the channel core. Same second-order energy-conserving
finite-difference solver as the channel database; computations in the frame
with zero bulk velocity.

The data are wall-normal profiles of mean velocity and Reynolds stresses,
averaged in the wall-parallel planes and in time, folded about the centreline
and given for the lower half-channel (0 < y/h < 1, y = distance from the lower
wall).

REFERENCES — please cite when using these data
----------------------------------------------
[1] S. Pirozzoli, M. Bernardini, P. Orlandi (2014). Turbulence statistics in
Couette flow at high Reynolds number. J. Fluid Mech. 758, 327–343.
https://doi.org/10.1017/jfm.2014.529

LICENSE
-------
All data on this site are released under the Creative Commons Attribution 4.0
International license (CC BY 4.0): you may share and adapt them for any
purpose, provided you cite the reference paper(s) given for each dataset.

CASES
-----
  Re_τ  Re_c = h u_c/ν  N_x × N_y × N_z  L_x × L_y × L_z  Δx⁺, Δz⁺    T u_τ/h (averaging time)
  ----  --------------  ---------------  ---------------  ----------  ------------------------
  171   3000            1280×256×896     18πh×2h×8πh      7.55, 4.80  113.9                   
  260   4800            2048×256×1280    18πh×2h×8πh      7.18, 5.10  72.2                    
  507   10133           4096×384×2560    18πh×2h×8πh      7.00, 4.99  74.9                    
  986   21333           8192×512×5120    18πh×2h×8πh      6.80, 4.84  54.1                    

DATA FILES
----------
Tabular files are plain ASCII, one row per point, columns separated by blanks.
Lines that do not contain only numbers (headers, lines starting with '#' or
'*') are comments.

* Mean velocity and Reynolds-stress profiles
  Wall units (u_τ, δ_v = ν/u_τ); lower half-channel at cell centres (N_y/2
  rows). U⁺ is measured relative to the lower wall, so U⁺(centreline) =
  u_c/u_τ (= Re_c/Re_τ). Primes denote r.m.s. values. The total shear stress
  dU⁺/dy⁺ − ⟨u′v′⟩⁺ equals 1 to within 0.4 % everywhere, and U⁺ = y⁺ at the
  first point.
  Format: ASCII columns; lines that do not parse as numbers are
  header/comments (asterisk banner, column titles)
  Files:
    stat/coue171.dat                                 C1                       15.2 kB
    stat/coue260.dat                                 C2                       15.2 kB
    stat/coue507.dat                                 C3                       22.5 kB
    stat/coue986.dat                                 C4                       29.7 kB
  Columns:
      1  y/h: distance from the lower wall, outer units (h = half-height; y/h
         = 1 is the centreline)
      2  y⁺: distance from the lower wall, wall units
      3  U⁺: mean streamwise velocity relative to the lower wall / u_τ
      4  u′⁺: r.m.s. streamwise velocity fluctuation / u_τ
      5  v′⁺: r.m.s. wall-normal velocity fluctuation / u_τ
      6  w′⁺: r.m.s. spanwise velocity fluctuation / u_τ
      7  ⟨u′v′⟩⁺: Reynolds shear stress / u_τ² (tends to ≈ −0.98 at the
         centreline)

OTHER FILES
-----------
  paper/paper.pdf
      Author manuscript of Pirozzoli, Bernardini & Orlandi, J. Fluid Mech. 758
      (2014) 327–343 (pre-publication layout).

CONTACT
-------
  sergio.pirozzoli@uniroma1.it

(README generated 2026-11-28)

ADDITIONAL FILES: Cou1000.16pi.avg.txt, Cou2000.16pi.avg.txt
Hoyas & Oberlack (2024) "Turbulent Couette flow up to Re_tau = 2000", JFM 987 R9,
https://doi.org/10.1017/jfm.2024.369; downloaded from
https://www.fdy.tu-darmstadt.de/fdyresearch/dns/turbulent_couette_flow_up_to_re____2000/
Columns: y/h y+ U+ u'+ v'+ w'+ uv'+ dU/dy+ (lower half). Use with reference (see file header).
