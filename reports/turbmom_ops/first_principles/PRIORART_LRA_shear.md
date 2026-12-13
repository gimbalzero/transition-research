# Prior-art report, stage BEFORE, commit dd6e50d (stored verbatim summary; subagent turbmom-prior-art)

Item: renormalised two-point closures (DIA, LHDIA/ALHDIA/SBALHDIA, LRA) for energy-containing shear-flow statistics.

1. Yoshida, Ishihara & Kaneda 2003 (Phys. Fluids 15, 2385): LRA in homogeneous shear, inertial subrange only
   (k^-13/3 anisotropic spectrum, two universal constants); no b_ij, P/eps, growth rate. States that no analytical
   studies of anisotropic turbulence with the Lagrangian closures exist. EDQNM in the energy-containing range of shear:
   Mons, Cambon & Sagaut 2016 (JFM 788), Briard et al. 2016 (J. Turbul. 17); one eddy-damping constant tied to K_o
   (unverified); their b12 and growth numbers not obtained.
2. Wall-bounded: Ariki 2019 (arXiv:1801.10435), two-scale LRA, parameter-free algebraic stress relation, a priori
   channel test with DNS K and eps (nu_T within 10% for 0.1 < y/h < 0.8; normal-stress anisotropy too weak; fails in
   the buffer layer); no forward solution, no Karman constant. TSDIA (Yoshizawa 1984). Leslie 1973 ch. 15 (channel DIA,
   unread).
3. Eulerian DIA: wrong inertial range (k^-3/2, sweeping); LRA/ALHDIA fix it; untested in energy-containing shear.
4. RNL (Farrell et al. 2016): kappa 0.77, C 14.0 against 0.40, 5.1, without fitting. Zare et al. 2017: coloured
   forcing is fitted.
5. Not found: LRA/LHDIA for energy-containing homogeneous shear compared with DNS (N2, medium confidence); forward LRA
   channel solve (N2, low confidence).
Open sources: https://tsukuba.repo.nii.ac.jp/record/17368/files/PF_15-8.pdf ; https://arxiv.org/abs/1801.10435 ;
https://hal.sorbonne-universite.fr/hal-01429646 ; arXiv:1512.06018 ; arXiv:1412.2299.
