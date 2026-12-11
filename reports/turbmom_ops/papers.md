# turbmom papers register

This register lists every published paper, book, thesis, report and dataset that the turbmom project cites or uses. It
covers data provenance (`data/*/README*`), results (`reports/turbmom_results/R*.md`), derivations, ops notes, and
docstrings and comments in `src/turbmom/` and `validation/turbmom*.py`. Every paper the project uses is cited here, and
its PDF is kept in the owner's Google Drive folder "turbmom papers". Copyrighted PDFs are never committed to git
(`data/sources/` is gitignored). Many rows are papers the project only names: sources it read as abstracts only, or
sources on the owner's "wanted / not obtained" lists. Those rows say so in the "Used for" column, so that the register
also serves as the acquisition list. The paused hypersonic project (hyptran) is listed separately at the end.

Columns:
- **Key**: first author plus year (a/b separates same-author, same-year items; `nd` means the repo gives no year).
- **Full citation**: authors, year, title, venue (journal volume, pages or article number; or publisher, report or
  thesis). Only what the repo text states is recorded. `details?` marks an incomplete citation, usually a missing title
  or venue; the parent fills these in.
- **DOI or URL**: a DOI found in the repo text, or the open URL the repo records (arXiv, NTRS, data archive). `doi?`
  means none was found in the repo, and none was added from memory.
- **Used for**: the data directory, result numbers (R), derivations (D) or code that cite the source. "wanted" means
  the source is on a not-obtained list. "abstract only" means only the abstract was read.
- **PDF**: whether the PDF is in the Drive folder. Left as `?` for the parent to fill in.

| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Abrahamsson1994 | Abrahamsson et al. (1994), plane wall jet spreading rate 0.081. details? | doi? | quoted reference in validation/turbmom_wall_jet.py | ? |
| AGARD1998 | AGARD (1998). A Selection of Test Cases for the Validation of Large-Eddy Simulations of Turbulent Flows. AGARD Advisory Report AR-345, chapter 6 (free shear flows) database, served by Universidad Politécnica de Madrid | https://torroja.dmt.upm.es/turbdata/agard/chapter6/ | data/free_shear_agard (SHL01, SHL30, SHL31); data/mixing_layer_mehta1991 (SHL02); data/free_shear_r85 (SHL00, SHL03, SHL04, SHL05); data/integral_scales_free_shear (SHL04); R47, R72, R83, R85 | ? |
| AghaeiJouybari2021 | Aghaei Jouybari et al. (2021), 45 rough surfaces at Re_τ = 1000. arXiv:2002.01515. details? | arXiv:2002.01515 | data/rough_wall_transitional (obtained, not usable) | ? |
| Ahlman2007 | Ahlman, D., Brethouwer, G. & Johansson, A. V. (2007). Phys. Fluids 19, 065102 (wall jet DNS). details? | doi? | wall-jet y_m/y_1/2 quoted in validation/turbmom_wall_jet.py; validation/turbmom_free_shear.py | ? |
| Almagro2017 | Almagro, A., García-Villalba, M. & Flores, O. (2017). J. Fluid Mech. 818. details? | doi? | wanted (data/free_shear_r85 README; R85) | ? |
| Anderson1979 | Anderson, LaRue & Libby (1979), co-flowing jet. details? | doi? | named co-flow jet source (D19 literature check); not obtained | ? |
| Anon2015 | Temporal vs spatial mixing layer (Galilean transformation) study, arXiv:1509.00603. Authors and title not given in repo. details? | arXiv:1509.00603 | D19 literature check (reports/turbmom_derivations.md) | ? |
| Antonia1973 | Antonia, R. A. & Bilger, R. W. (1973). J. Fluid Mech. 61 (round jet in co-flow). details? | doi? | wanted (R83) | ? |
| Antonia1975 | Antonia, Prabhu & Stephenson (1975), conditional (turbulent-zone) stresses. details? | doi? | wanted (data/intermittency_free_shear README) | ? |
| AntoniaND | Antonia & Browne (1980s), plane-wake correlations and conditional stresses. details? | doi? | wanted (R72, R75, R79; data/intermittency_free_shear README) | ? |
| Baltzer2020 | Baltzer, J. R. & Livescu, D. (2020). J. Fluid Mech. 900. details? | doi? | wanted (data/free_shear_r85 README; R85) | ? |
| Bardina1997 | Bardina, J. E., Huang, P. G. & Coakley, T. J. (1997). Turbulence modeling validation, testing, and development. NASA TM-110446 (NTRS 19970017828) | https://ntrs.nasa.gov/citations/19970017828 | R78 (model performance in free shear flows) | ? |
| Barros2018 | Barros, J. M., Schultz, M. P. & Flack, K. A. (2018). Measurements of skin-friction of systematically generated surface roughness. Int. J. Heat Fluid Flow | 10.1016/j.ijheatfluidflow.2018.04.015 | data/rough_wall_transitional (fig. 3 digitised, table 1); R49 | ? |
| Batchelor1962 | Batchelor & Gill (1962), stability of the far jet. details? | doi? | R69 | ? |
| Bell1990 | Bell, J. H. & Mehta, R. D. (1990). AIAA J. 28, 2034–2042 (two-stream mixing layer, U2/U1 = 0.6; AGARD SHL01). details? | doi? | data/free_shear_agard; R24, R51, R58, R66, R68, R83; validation/turbmom_jet_profiles.py, turbmom_unify_invariant.py; D41 | ? |
| Bevilaqua1978 | Bevilaqua, P. M. & Lykoudis, P. S. (1978), axisymmetric wake. details? | 10.1017/S002211207800275X | R78 (abstract only); older round-wake data (data/round_wake_johansson2003 README) | ? |
| Birch1973 | Birch, S. F. & Eggers, J. M. (1973). A critical review of the experimental data for developed free turbulent shear layers. NASA SP-321 (NTRS 19730019424) | https://ntrs.nasa.gov/citations/19730019424 | R78 | ? |
| Bisset2002 | Bisset, D. K., Hunt, J. C. R. & Rogers, M. M. (2002). The turbulent/non-turbulent interface bounding a far wake. J. Fluid Mech. 451, 383–410 (preprint NASA NTRS 20010089652) | https://ntrs.nasa.gov/citations/20010089652 | data/intermittency_free_shear; R75, R78; validation/turbmom_r75_intermittency.py, turbmom_r78_sigmaI_screen.py | ? |
| Blackadar1962 | Blackadar (1962). J. Geophys. Res. 67 (mixing length l = κz/(1 + κz/λ0)). details? | doi? | derivations (outer-length prescriptions) | ? |
| Bobke2017 | Bobke, A., Vinuesa, R., Örlü, R. & Schlatter, P. (2017). History effects and near equilibrium in adverse-pressure-gradient turbulent boundary layers. J. Fluid Mech. 820, 667–692. Data: KTH/FAU simulation database | 10.1017/jfm.2017.236 ; https://www.lstm.tf.fau.de/database/simulation-database/ | data/apg_bl_dns; R14, R15, R48, R50–R54, R57, R60, R67, R73, R80–R82, R84; D38, D40; scorecard; D41; D42 (C3) | ? |
| Borrell2013 | Borrell, G., Sillero, J. A. & Jiménez, J. (2013). A code for direct numerical simulation of turbulent boundary layers at high Reynolds numbers in BG/P supercomputers. Computers & Fluids 80, 37–43 | doi? | cited in data/wall_budget_dns/zpg_sillero file headers | ? |
| Bradbury1965 | Bradbury, L. J. S. (1965). J. Fluid Mech. 23, 31 (still-air plane jet). details? | doi? | wanted (R51, R85; data/intermittency_free_shear README) | ? |
| Bradbury1967 | Bradbury, L. J. S. & Riley, J. (1967). J. Fluid Mech. 27, 381–394 (plane jet in a moving stream). details? | 10.1017/S0022112067000400 | data/plane_jet_coflow (via Gaskin & Wood 2001 replot); R83; D19; codex_queue item 6b | ? |
| Bradshaw1962 | Bradshaw & Gee (1962), wall jet (Stanton-tube u_τ), as listed in Gupta et al. 2020 table 1. details? | doi? | data/wall_jet_gupta2020 (BG1 rows) | ? |
| Bradshaw1966 | Bradshaw, P. (1966). J. Fluid Mech. 26. details? | doi? | wanted (R78) | ? |
| Bradshaw1967a | Bradshaw, P. (1967). The turbulence structure of equilibrium boundary layers. J. Fluid Mech. 29, 625–645 (or NPL Aero Report 1184) | doi? | wanted (R86); R88; derivations (inactive motion, stress-energy bound) | ? |
| Bradshaw1967b | Bradshaw, P., Ferriss, D. H. & Atwell, N. P. (1967). J. Fluid Mech. 28 (a1 = 0.3). details? | doi? | R78; derivations; wanted | ? |
| Bradshaw1969 | Bradshaw (1969), curvature Richardson number. details? | doi? | R17; validation/turbmom_curved_channel_ri.py, turbmom_rotating_pipe.py | ? |
| Brethouwer2017 | Brethouwer, G. (2017). Statistics and structure of spanwise rotating turbulent channel flow at moderate Reynolds numbers. J. Fluid Mech. 828, 424–458 | arXiv:1612.00254 | data/rotating_channel_dns (Table I); R28, R38, R46 | ? |
| Browne1983 | Browne, Antonia et al. (1983/84), plane wake. details? | doi? | wanted (data/free_shear_r85 README; R85) | ? |
| Busse2017 | Busse, A., Thakkar, M. & Sandham, N. D. (2017). Reynolds-number dependence of the near-wall flow over irregular rough surfaces. J. Fluid Mech. 810, 196–224 (Glasgow Enlighten 128822) | 10.1017/jfm.2016.680 | data/rough_wall_transitional (graphite surface); R49 | ? |
| Busse2023 | Busse & Jelly (2023). J. Turbulence (high skewness and kurtosis roughness). details? | doi? | wanted (data/rough_wall_transitional README) | ? |
| Cafiero2019a | Cafiero, G., Obligado, M. & Vassilicos, J. C. (2019). Length scales and eddy viscosities in turbulent free shear flows. arXiv:1811.02444 | arXiv:1811.02444 | data/integral_scales_free_shear (fig. 2a); R72, R78; validation/turbmom_r72_integral.py | ? |
| Cafiero2019b | Cafiero, G. & Vassilicos, J. C. (2019). Proc. R. Soc. A 475, 20190038 (still-air plane jet). details? | arXiv:1803.10488 | data/free_shear_r85 (cafiero2019_readings.json); R85 | ? |
| Cantwell1981 | Cantwell, B. J. (1981). Organized motion in turbulent flow. Annu. Rev. Fluid Mech. 13, 457–515 | doi? | R78 | ? |
| CantwellND | Cantwell & Coles, cylinder near wake (AGARD case CMP10). details? | doi? | R47 (checked, not usable: x/d ≤ 8) | ? |
| Cazalbou1994 | Cazalbou, J.-B., Spalart, P. R. & Bradshaw, P. (1994). On the behavior of two-equation models at the edge of a turbulent region. Phys. Fluids 6, 1797. | doi? | D40 §8 (front speed of diffusion models scales with √k; named only, not read) | ? |
| Cebeci1974 | Cebeci & Smith (1974), outer eddy viscosity. details? | doi? | R81; src/turbmom/sigma.py ("cs" outer length option); D41 (named only, not read) | ? |
| Cebeci1978 | Cebeci & Chang (1978), roughness shift Δy+. details? | doi? | R39 (reference model); validation/turbmom_rough_wall.py | ? |
| Cess1958 | Cess (1958), channel eddy viscosity. details? | doi? | src/turbmom/closures.py (baseline closure) | ? |
| Chan2015 | Chan, L., MacDonald, M., Chung, D., Hutchins, N. & Ooi, A. (2015). A systematic investigation of roughness height and wavelength in turbulent pipe flow in the transitionally rough regime. J. Fluid Mech. 771, 743–777 | 10.1017/jfm.2015.172 | wanted (data/rough_wall, data/rough_wall_transitional); k_s value quoted via MacDonald 2016; R49 | Drive (owner upload 2026-12-11; Minerva Access accepted version) |
| Chauhan2009 | Chauhan, Monkewitz & Nagib (2009). details? | doi? | R95; RESTART (BL friction sources) | ? |
| Cheng2023 | Cheng, W., Pullin, D. I., Samtaney, R. & Luo, X. (2023). Numerical simulation of turbulent, plane parallel Couette-Poiseuille flow. J. Fluid Mech. 955, A4 | 10.1017/jfm.2022.1023 | data/couette_poiseuille_cheng2023; R43, R89, R92, R93; D37 | ? |
| Cimarelli2021 | Cimarelli, A., Mollicone, J.-P., van Reeuwijk, M. & De Angelis, E. (2021). Spatially evolving cascades in temporal planar jets. J. Fluid Mech. 910, A19 | 10.1017/jfm.2020.1002 | data/plane_jet_temporal; R79, R83, R85 | ? |
| Cimbala1988 | Cimbala, J. M., Nagib, H. M. & Roshko, A. (1988). J. Fluid Mech. 190. details? | doi? | wanted (R78) | ? |
| Clauser1954 | Clauser, F. H. (1954). Turbulent boundary layers in adverse pressure gradients. J. Aero. Sci. 21, 91–108 | doi? | wanted (R86) | ? |
| Clauser1956 | Clauser (1956). details? | doi? | derivations; D41 (named only, not read) | ? |
| Colebrook1939 | Colebrook (1939), rough-pipe friction law. details? | doi? | R39 (reference); validation/turbmom_rough_wall.py | ? |
| Coleman2017 | Coleman, G. N., Pirozzoli, S., Quadrio, M. & Spalart, P. R. (2017). Direct numerical simulation and theory of a wall-bounded flow with zero skin friction. Flow Turbul. Combust. 99, 553–564. Profiles: NASA Turbulence Modeling Resource | 10.1007/s10494-017-9834-x ; https://turbmodels.larc.nasa.gov/Other_DNS_Data/couette_poiseuille_zero_cf.html | data/couette_poiseuille (Table 1); data/couette_poiseuille_cpqs; R32, R80, R89, R92, R93 | ? |
| Coles1968 | Coles, D. E. & Hirst, E. A. (eds.) (1968). Computation of Turbulent Boundary Layers, AFOSR-IFP-Stanford Conference, Vol. II | doi? | wanted (R86: equilibrium flows 2200–2500) | ? |
| Corenflos1993a | Corenflos, K. (1993). Etude expérimentale d'écoulements de Couette-Poiseuille turbulents à faible nombre de Reynolds. PhD thesis, Université des Sciences et Technologies de Lille | doi? | data/couette_poiseuille_corenflos; R89, R92, R93 | ? |
| Corenflos1993b | Corenflos, Rida, Monnier, Dupont, Dang Tran & Stanislas (1993). Experimental and numerical study of a plane Couette-Poiseuille flow as a test case for turbulence modelling. Proc. 5th Int. Symp. Refined Flow Modelling and Turbulence Measurements, Paris. Data: ERCOFTAC Classic Collection case 036 | http://cfd.mace.manchester.ac.uk/ercoftac/doku.php?id=cases:case036 | data/couette_poiseuille_corenflos; R89, R92, R93 | ? |
| Corrsin1974 | Corrsin, S. (1974). Adv. Geophys. 18A. details? | doi? | wanted (R78) | ? |
| Dairay2015 | Dairay, T., Obligado, M. & Vassilicos, J. C. (2015). J. Fluid Mech. (non-equilibrium wake). details? | doi? | R72, R78 (abstract only); wanted | ? |
| DaSilva2008 | da Silva, C. B. & Pereira, J. C. F. (2008). Phys. Fluids (temporal plane jet DNS). details? | doi? | overlay in data/plane_jet_temporal (vrh2014 fig. 4); R79; D19 (not obtained) | ? |
| DaSilva2014 | da Silva, C. B., Hunt, J. C. R., Eames, I. & Westerweel, J. (2014). Annu. Rev. Fluid Mech. 46, 567–590. details? | doi? | wanted (R78) | ? |
| DelAlamo2006 | del Alamo & Jiménez (2006), constants of the Cess eddy viscosity. details? | doi? | src/turbmom/closures.py | ? |
| DelvilleND | Delville, J., Garem, H. & Bonnet, J.-P., plane mixing layer, CEAT Poitiers, AGARD AR-345 case SHL04. details? | https://torroja.dmt.upm.es/turbdata/agard/chapter6/SHL04/ | data/free_shear_r85/delville_shl04; data/integral_scales_free_shear/delville_shl04; R72, R85 | ? |
| Deo2005 | Deo, R. C. (2005). PhD thesis, University of Adelaide (plane jet). details? | doi? | wanted (data/free_shear_r85 README; R85) | ? |
| DTIC-ADA099637 | DTIC report ADA099637, equilibrium-layer report with an "Equilibrium Layer Data" appendix. details? | doi? | wanted (R86) | ? |
| Durbin1991 | Durbin, P. A. (1991). Theor. Comput. Fluid Dyn. 3, 1 (elliptic relaxation, ν_t = C_μ v² T). details? | doi? | D27, D28; RESTART; not obtained | ? |
| ElKhoury2013 | El Khoury, G. K., Schlatter, P., Noorani, A., Fischer, P. F., Brethouwer, G. & Johansson, A. V. (2013). Direct numerical simulation of turbulent pipe flow at moderately high Reynolds numbers. Flow Turbul. Combust. 91, 475–495 | 10.1007/s10494-013-9482-8 | data/wall_budget_dns/pipe_el_khoury; D32; codex_queue | ? |
| Eriksson1998 | Eriksson, J. G., Karlsson, R. I. & Persson, J. (1998). Exp. Fluids 25, 50–60 (plane wall jet, LDV). Data: ERCOFTAC Classic Collection case 055. details? | http://cfd.mace.manchester.ac.uk/ercoftac/doku.php?id=cases:case055 | D44; data/wall_jet_ercoftac; data/wall_jet_gupta2020 (EKP1 rows); R33, R51, R76, R80; validation/turbmom_wall_jet.py | ? |
| Escudier1966 | Escudier (1966), mixing length with an outer limit. details? | doi? | R80, R82, R84; src/turbmom/sigma.py ("esc" option) | ? |
| Everitt1978 | Everitt, K. W. & Robins, A. G. (1978). J. Fluid Mech. 88 (plane jet in co-flow). details? | 10.1017/S0022112078002281 | wanted (data/plane_jet_coflow; R83; D19; codex_queue item 6b) | ? |
| Ewing1995a | Ewing, D. W., George, W. K., Moser, R. D. & Rogers, M. M. (1995). A similarity hypothesis for the two-point correlation tensor in a temporally evolving plane wake. CTR Annual Research Briefs 1995, 163– | doi? | R72, R78 | ? |
| Ewing1995b | Ewing, D. (1995). PhD thesis, SUNY Buffalo. details? | doi? | wanted (R72) | ? |
| Ewing2007 | Ewing, George, Rogers & Moser (2007). J. Fluid Mech. 577 (two-point similarity of the MRE wakes). details? | doi? | wanted (R72) | ? |
| Fekete1970 | Fekete (1970), co-flowing jet. details? | doi? | named in D19 literature check; not obtained | ? |
| Fiorini2017 | Fiorini, T. (2017). PhD thesis, University of Bologna (CICLoPE pipe). details? | doi? | wanted (R77) | ? |
| Flack2010 | Flack, K. A. & Schultz, M. P. (2010). Review of hydraulic roughness scales in the fully rough regime. J. Fluids Eng. 132, 041203 | 10.1115/1.4001492 | wanted (data/rough_wall, data/rough_wall_transitional) | Drive (owner upload 2026-12-11) |
| Flack2016 | Flack, Schultz, Barros & Kim (2016). Int. J. Heat Fluid Flow 61, 61–73 (grit-blasted transitional series). details? | doi? | wanted (data/rough_wall_transitional) | ? |
| Flack2020 | Flack, K. A., Schultz, M. P. & Barros, J. M. (2020). Skin friction measurements of systematically-varied roughness: probing the role of roughness amplitude and skewness. Flow Turbul. Combust. 104, 317–329 | doi? | wanted (data/rough_wall_transitional; R49) | Drive (found open 2026-12-11: OIST repository accepted manuscript, oist.repo.nii.ac.jp/record/1571) |
| Fornari2016 | Fornari, W., Zahtila, T., Brandt, L., Vinuesa, R. et al. Aspect ratio effect on particle transport in turbulent duct flows. arXiv:1612.01108 (Table II; DNS by Vinuesa et al.). Year not stated in repo | arXiv:1612.01108 | data/rect_duct_dns; validation/turbmom_rect_duct.py; R31 | ? |
| Forooghi2017 | Forooghi, P., Stroh, A., Magagnato, F., Jakirlić, S. & Frohnapfel, B. (2017). J. Fluids Eng. 139, 121201. details? | 10.1115/1.4037280 | wanted (data/rough_wall, data/rough_wall_transitional) | ? |
| Furuichi2015 | Furuichi et al. (2015). Phys. Fluids 27, 095108 (Hi-Reff pipe friction). details? | doi? | wanted (R77) | ? |
| Gamard2002 | Gamard et al. (2002/2004), round-jet two-point/POD. details? | doi? | wanted (R72) | ? |
| Gartshore1966 | Gartshore, I. S. (1966). J. Fluid Mech. details? | 10.1017/S0022112066000521 | R78 (abstract only); wanted | ? |
| Gaskin2001 | Gaskin, S. & Wood, I. R. (2001), plane jets in co-flow (integral model; replot of Bradbury & Riley data), McGill author copy. details? | https://hdl.handle.net/20.500.14905/75211 | data/plane_jet_coflow (figs. 6–7 digitised); D17b, D19 | ? |
| Gaskin2004 | Gaskin, S., McKernan, M. & Xue, F. (2004), shallow confined jet with co-flow. details? | https://hdl.handle.net/20.500.14905/73681 | data/plane_jet_coflow README (checked, not used) | ? |
| George1989 | George, W. K. (1989). In Advances in Turbulence, Hemisphere. details? | doi? | wanted (R78) | ? |
| Gibson1978 | Gibson & Launder (1978), pressure-strain wall-echo constants. details? | doi? | validation/turbmom_r68_phi.py; R68 | ? |
| Gourlay2001 | Gourlay et al. (2001), temporal DNS of the axisymmetric wake. details? | doi? | DNS data reported in Johansson et al. 2003 (data/round_wake_johansson2003); wanted for intermittency (data/intermittency_free_shear README) | ? |
| Granville1989 | Granville (1989), pressure-gradient damping. details? | doi? | wanted (R81) | ? |
| Grant1958 | Grant, H. L. (1958). J. Fluid Mech. 4 (cylinder-wake correlations). details? | doi? | wanted (R72, R78) | ? |
| Gupta2020 | Gupta, A., Choudhary, H., Singh, A. K., Prabhakaran, T. & Dixit, S. A. (2020). Scaling mean velocity in two-dimensional turbulent wall jets. J. Fluid Mech. 891, A11 | 10.1017/jfm.2020.132 ; arXiv:1905.00248 | data/wall_jet_gupta2020 (Table 1); R76 | ? |
| Gutmark1976 | Gutmark, E. & Wygnanski, I. (1976). J. Fluid Mech. 73, 465–495 (plane jet; AGARD SHL31). details? | doi? | D44; data/free_shear_agard; overlay in data/plane_jet_temporal; R24, R47, R51, R58, R64, R66, R72, R75, R78, R79; D30; wanted for intermittency; D41 | ? |
| Hanjalic1972 | Hanjalić, K. & Launder, B. E. (1972). J. Fluid Mech. 51, 301 (asymmetric channel). details? | doi? | derivations (cited from memory) | ? |
| Hanjalic1980 | Hanjalić & Launder (1980), dissipation-equation modification. details? | doi? | D18 literature check | ? |
| Hasan2023 | Hasan, Larsson, Pirozzoli & Pecnik (2023), compressible damping A+ → A+ + 19.3 M_τ. details? | doi? | R42; validation/turbmom_compressible_lowre.py | ? |
| Hayakawa1989 | Hayakawa, M. & Hussain, F. (1989). J. Fluid Mech. 206, 375–404. details? | doi? | R78 (abstract only) | ? |
| Head1958 | Head, M. R. (1958). Entrainment in the turbulent boundary layer. ARC R&M 3152. | doi? | D40 §1 (v_E = d[U_e(δ − δ*)]/dx is Head's entrainment rate; named only, not re-read) | ? |
| Heskestad1965 | Heskestad, G. (1965). J. Appl. Mech. 32 (still-air plane jet). details? | doi? | wanted (data/free_shear_r85 README; R85) | ? |
| Hickey2013 | Hickey et al. (2013), temporal plane jet. details? | doi? | wanted (R79) | ? |
| Ho1982 | Ho & Huang (1982), forced mixing layer. details? | doi? | wanted (R70) | ? |
| Hoyas2006 | Hoyas, S. & Jiménez, J. (2006). Scaling of velocity fluctuations in turbulent channels up to Re_τ = 2000. Phys. Fluids 18, 011702. Data: UPM torroja archive | doi? ; torroja.dmt.upm.es | data/channel_dns; scorecard (src/turbmom/data.py); R28, R30, R80; D41 | ? |
| Hoyas2008 | Hoyas, S. & Jiménez, J. (2008). Reynolds number effects on the Reynolds-stress budgets in turbulent channels. Phys. Fluids 20, 101511 | doi? | data/channel_dns (budget files); data/wall_budget_dns channel extension; D33 | ? |
| Hoyas2024 | Hoyas, S. & Oberlack, M. (2024). Turbulent Couette flow up to Re_τ = 2000. J. Fluid Mech. 987, R9. Data: TU Darmstadt FDY DNS database | 10.1017/jfm.2024.369 | data/couette_budget_hoyas2024; data/couette_dns (Cou1000, Cou2000); R12, R51, R67, R80, R92, R100; D37; HUNT #1 | Drive |
| Huffman1972 | Huffman & Bradshaw (1972). details? | doi? | wanted (R81) | ? |
| Hunt1978 | Hunt, J. C. R. & Graham, J. M. R. (1978). J. Fluid Mech. 84, 209 (shear-free blocking). details? | doi? | D27 literature check; not obtained | ? |
| Hunt1984 | Hunt (1984). details? | doi? | D27 literature check; not obtained | ? |
| Hunt1987 | Hunt, J. C. R., Spalart, P. R. & Mansour, N. N. (1987). CTR Summer Program 1987 (NASA NTRS 19880013720), wall-blocking dissipation length. details? | https://ntrs.nasa.gov/citations/19880013720 | D27, D28; RESTART | ? |
| Hussain1986 | Hussain, A. K. M. F. (1986). J. Fluid Mech. 173, 303–356. details? | doi? | R78 (abstract only) | ? |
| Hussein1994 | Hussein, H. J., Capp, S. P. & George, W. K. (1994). Velocity measurements in a high-Reynolds-number, momentum-conserving, axisymmetric, turbulent jet. J. Fluid Mech. 258, 31–75 | 10.1017/S002211209400323X | D44; data/round_jet_hcg1994; data/free_shear_agard (SHL30); R18, R24, R51, R58, R61–R64, R66, R68, R72, R90, R91; D30; heldout; D41 | Drive |
| Hutchinson2021 | Hutchinson, A. J., Hale, N., Born, K. & Mason, D. P. (2021). Prandtl's extended mixing length model applied to the two-dimensional turbulent classical far wake. Cited in R47 as "Hale et al. (2021, Proc. R. Soc. A)" | arXiv:2101.08550 | R47 (plane-wake data quoted via its fig. 3), R78 | ? |
| Jelly2018 | Jelly, T. O. & Busse, A. (2018). J. Fluid Mech. 852, 710–724 (highly skewed roughness). details? | 10.1017/jfm.2018.541 | wanted (data/rough_wall, data/rough_wall_transitional; R49) | Drive (found open 2026-12-11: Glasgow eprints 164495 accepted version) |
| Jelly2022 | Jelly et al. (2022). J. Fluid Mech. 951, A1 (spanwise effective slope). details? | doi? | data/rough_wall_transitional (obtained, not usable) | ? |
| Johansson2002 | Johansson, P. B. V. (2002). The axisymmetric turbulent wake. PhD thesis, Chalmers (includes Paper 8, Johansson & George, "The far downstream evolution of the high Reynolds number axisymmetric wake behind a disk. Part 1. Single point statistics") | https://turbulence-online.com/Publications/Theses/Johansson02.pdf | data/round_wake_johansson2003 (u' profile, u'max, spectrum); R64 | ? |
| Johansson2003 | Johansson, P. B. V., George, W. K. & Gourlay, M. J. (2003). Equilibrium similarity, effects of initial conditions and local Reynolds number on the axisymmetric wake. Phys. Fluids 15, 603–617 | 10.1063/1.1536976 | data/round_wake_johansson2003; R61–R66, R69, R90, R96; heldout | ? |
| Johansson2006 | Johansson, P. B. V. & George, W. K. (2006). J. Fluid Mech. 555 (two-point, POD). details? | doi? | wanted (R72) | ? |
| Johnston1972 | Johnston, Halleen & Lezius (1972), rotating channel (zero absolute vorticity). details? | doi? | R28 | ? |
| Jones1972 | Jones & Launder (1972), sink-flow boundary layers. details? | doi? | spread for data/sink_flow_spalart1986; R86 | ? |
| Karlsson1993 | Karlsson et al. (1993), wall jet y_max/z_T = 0.17. details? | doi? | data/wall_jet_gupta2020 README (assumed ratio) | ? |
| Kays1975 | Kays & Moffat (1975), pressure-gradient lag length (4000 viscous lengths). details? | doi? | R81; src/turbmom/sigma.py (lag option) | ? |
| Kays1980 | Kays & Crawford (1980), pressure-gradient van Driest modification (B = 7.1 × 4.25; adverse 7.1 × 2.9). details? | doi? | R73, R81; src/turbmom/principle.py, sigma.py | ? |
| Kitsios2017a | Kitsios, V. et al. (2017). Direct numerical simulation of a self-similar adverse pressure gradient turbulent boundary layer at the verge of separation. J. Fluid Mech. 829, 392–419 | doi? | data/apg_kitsios2017; R80, R82, R84, R86; D35; D41 | ? |
| Kitsios2017b | Kitsios, V., Sekimoto, A., Atkinson, C., Sillero, J. A., Borrell, G., Gungor, A. G., Jiménez, J. & Soria, J. Statistics and TKE budgets of β = 0, 1, 39 turbulent boundary layer DNS. Monash University figshare dataset (article 8790785), CC BY 4.0. Dataset year not stated in repo | 10.26180/5d1f2b59e66ea | data/apg_kitsios2017 (profiles and dissipation budgets); R80, R82, R84, R86; D35; D41 | ? |
| Klebanoff1955 | Klebanoff, P. S. (1955). Characteristics of Turbulence in a Boundary Layer with Zero Pressure Gradient. NACA Report 1247 | https://ntrs.nasa.gov/citations/19930092249 | data/zpg_klebanoff1955 (intermittency fit); R84; codex_queue; D41 | ? |
| Klein2003 | Klein, M., Sadiki, A. & Janicka, J. (2003), plane jet. details? | doi? | wanted (data/free_shear_r85 README; R85) | ? |
| Kuroda1990 | Kuroda, A. (1990). Dr. Eng. thesis, University of Tokyo. details? | doi? | data/couette_poiseuille_kkh (reference requested by the database) | ? |
| Kuroda1993 | Kuroda, A., Kasagi, N. & Hirata, M. (1993). Direct numerical simulation of turbulent plane Couette-Poiseuille flows: effect of mean shear on the near-wall turbulence structures. Proc. 9th Symp. Turbulent Shear Flows, Kyoto, pp. 8.4.1–8.4.6. Data: ERCOFTAC case 046 / THTLAB PC12__PG.WL1–3 | http://cfd.mace.manchester.ac.uk/ercoftac/doku.php?id=cases:case046 ; http://thtlab.jp/DNS/dns_database.html | data/couette_poiseuille_kkh; R40, R80, R89; src/turbmom/sigma.py (two-wall KKH rows) | ? |
| Kurth2023 | Kurth et al. (2023), GPPS paper on roughness skewness (PDF present in data/sources/; not cited in any text). details? | doi? | none yet (PDF only) | Drive |
| Langelandsvik2008 | Langelandsvik, L. I., Kunkel, G. J. & Smits, A. J. (2008). J. Fluid Mech. 595, 323–339 (commercial steel pipe). details? | 10.1017/S0022112007009305 | wanted (data/rough_wall) | ? |
| LaRue1974 | LaRue, J. C. & Libby, P. A. (1974). Phys. Fluids 17, 1956 (plane-wake intermittency; also 1976), via Pope (2000) fig. 5.40. details? | doi? | data/intermittency_free_shear (gamma_pw_larue_libby.csv); R75 | ? |
| Launder1973 | Launder, B. E., Morse, A., Rodi, W. & Spalding, D. B. (1973; cited also as 1972). Prediction of free shear flows: a comparison of the performance of six turbulence models. Free Turbulent Shear Flows, Vol. 1, NASA SP-321 (NTRS 19730019433) | https://ntrs.nasa.gov/citations/19730019433 | D44; R78; derivations (D18) | ? |
| Launder1975 | Launder, Reece & Rodi (1975), LRR-IP pressure-strain constants. details? | doi? | validation/turbmom_r68_phi.py | ? |
| Launder1983 | Launder & Rodi (1983), wall-jet review (dy_1/2/dx = 0.073). details? | doi? | validation/turbmom_wall_jet.py | ? |
| Lee2015 | Lee, M. & Moser, R. D. (2015). J. Fluid Mech. 774 (channel DNS up to Re_τ ≈ 5200). Files from Bachant mirror and archived UT Austin page. details? | 10.1017/jfm.2015.268 | data/wall_budget_dns/channel_lee_moser; D32, D33 | Drive (owner upload 2026-12-11; arXiv 1410.7809) |
| Lee2018 | Lee, M. & Moser, R. D. (2018). Extreme-scale motions in turbulent plane Couette flows. J. Fluid Mech. 842, 128–145 | 10.1017/jfm.2018.131 ; https://lee.me.uh.edu/?p=142 | data/couette_dns_lee_moser2018; R101 | Drive |
| Liu2026 | Liu & Sarkar (2026), round-wake LES (cross-stream integral scale). details? | arXiv:2607.10028 | data/integral_scales_free_shear README; R72 | ? |
| Lozano-Duran2014 | Lozano-Durán, A. & Jiménez, J. (2014). Effect of the computational domain on direct simulations of turbulent channels up to Re_τ = 4200. Phys. Fluids 26, 011702 | doi? ; torroja.dmt.upm.es | data/channel_dns (Re_τ 4200); scorecard (src/turbmom/data.py); D41 | ? |
| Luchini2017 | Luchini (2017), pipe/channel outer wake. details? | doi? | derivations | ? |
| Lusher2026 | Lusher, D. J., Sansica, A., Coleman, G. N. & Spalart, P. R. (2026). Theor. Comput. Fluid Dyn. 40, 21 (temporal mixing layer rolling into two vortices). Statistics: JAXA DNS database. details? | 10.1007/s00162-026-00788-y ; jaxa-dns-database.jaxa.jp/vortex.html | data/free_shear_r85 (lusher2026_jaxa_timeseries.csv); R85 | ? |
| MacDonald2016 | MacDonald, M., Chan, L., Chung, D., Hutchins, N. & Ooi, A. (2016). Turbulent flow over transitionally rough surfaces with varying roughness densities. J. Fluid Mech. 804, 130–161 | arXiv:2012.04130 | data/rough_wall_transitional (table 1); R49 | ? |
| MacDonald2017 | MacDonald, Chung, Hutchins, Chan, Ooi & García-Mayoral (2017). J. Fluid Mech. 816, 5–42. details? | 10.1017/jfm.2017.69 | wanted (data/rough_wall) | ? |
| Maciel2018 | Maciel et al. (2018), Clauser outer eddy viscosity in the Zagarola–Smits scale. details? | doi? | R82 | ? |
| Mani2021 | Mani & Park (2021). Phys. Rev. Fluids 6 (macroscopic forcing method). details? | arXiv:1905.08342 | R78 (non-locality) | ? |
| Marasli1989 | Marasli, B., Champagne, F. H. & Wygnanski, I. (1989). Modal decomposition of velocity signals in a plane, turbulent wake. J. Fluid Mech. 198, 255–273 (the 2026-12-11 wanted list gave "JFM 207" in error; the 1992 follow-up "Effect of travelling waves on the growth of a plane turbulent wake" is JFM 235) | doi? | R47, R51, R70; wanted (R85) | ? |
| Marusic2013 | Marusic et al. (2013). J. Fluid Mech. 716, R3 (log-region bounds). details? | doi? | R77 | ? |
| Marusic2024 | Marusic group (2024). TNTI in an adverse-pressure-gradient turbulent boundary layer at high Re (PIV). arXiv 2412.10645. details? | https://arxiv.org/abs/2412.10645 | D40 §1 (abstract only: the TNTI spans a wider y range in APG than ZPG) | ? |
| McKeon2002 | McKeon & Smits (2002), static-pressure correction. details? | doi? | Superpipe processing (data/superpipe_mckeon2004 README) | ? |
| McKeon2003 | McKeon et al. (2003), Princeton Pitot corrections. details? | doi? | Superpipe processing (data/superpipe_mckeon2004 README) | ? |
| McKeon2004a | McKeon, B. J., Li, J., Jiang, W., Morrison, J. F. & Smits, A. J. (2004). Further observations on the mean velocity distribution in fully developed pipe flow. J. Fluid Mech. 501, 135–147. Data: Princeton Gas Dynamics Lab | 10.1017/S0022112003007304 ; https://smits.princeton.edu/mckeon | data/superpipe_mckeon2004; R77 | ? |
| McKeon2004b | McKeon et al. (2004). Friction factors for smooth pipe flow. J. Fluid Mech. 511, 41–44 | doi? | wanted (R77) | ? |
| Mehta1986 | Mehta & Westphal (1986). NASA TM (on NTRS, not fetched). details? | doi? | wanted (R83) | ? |
| Mehta1991 | Mehta, R. D. (1991). Effect of velocity ratio on plane mixing layer development: influence of the splitter plate wake. Exp. Fluids 10, 194–204 (AGARD SHL02) | doi? | D44; data/mixing_layer_mehta1991; R83, R85 | ? |
| Mellor1982 | Mellor & Yamada (1982). Rev. Geophys. 20, 851. details? | doi? | derivations (outer-length prescriptions) | ? |
| Menter1994 | Menter (1994), SST model (eddy-viscosity limiter). details? | doi? | R88; derivations (stress-energy bound) | ? |
| Mi2001 | Mi, J., Nobes, D. S. & Nathan, G. J. (2001). J. Fluid Mech. 432. details? | doi? | wanted (R78) | ? |
| Modesti2016 | Modesti, D. & Pirozzoli, S. (2016). Reynolds and Mach number effects in compressible turbulent channel flow. Int. J. Heat Fluid Flow 59, 33–49 | 10.1016/j.ijheatfluidflow.2016.01.007 | data/compressible_dns (supchan); R22; validation/turbmom_compressible.py | ? |
| Modesti2018 | Modesti, D., Pirozzoli, S., Orlandi, P. & Grasso, F. (2018). On the role of secondary motions in turbulent square duct flow. J. Fluid Mech. 847, R1 | 10.1017/jfm.2018.391 | data/square_duct_dns (reference of the archive) | ? |
| Modesti2019a | Modesti, D. & Pirozzoli, S. (2019). Direct numerical simulation of supersonic pipe flow at moderate Reynolds number. Int. J. Heat Fluid Flow 76, 100–112 | 10.1016/j.ijheatfluidflow.2019.02.001 | data/compressible_dns (suppipe); validation/turbmom_compressible.py | ? |
| Modesti2019b | Modesti, D., Pirozzoli, S. & Grasso, F. (2019). Direct numerical simulation of developed compressible flow in square ducts. Int. J. Heat Fluid Flow 76, 130–140 | 10.1016/j.ijheatfluidflow.2019.02.002 | data/supduct_dns; R27, R45 | ? |
| Modesti2020a | Modesti, D. (2020). A priori tests of eddy viscosity models in square duct flow. Theor. Comput. Fluid Dyn. 34, 713–734 | 10.1007/s00162-020-00545-9 | data/square_duct_dns (reference of the archive) | ? |
| Modesti2020b | Modesti (2020), square-duct statistics dataset, 4TU.ResearchData | 10.4121/uuid:3226d808-f354-47b1-b6f8-3a8048215193 | data/square_duct_dns README (further statistics; not downloaded) | ? |
| Modesti2022 | Modesti, D. & Pirozzoli, S. (2022). Direct numerical simulation of forced thermal convection in square ducts up to Re_τ ≈ 2000. J. Fluid Mech. 941, A16 | 10.1017/jfm.2022.294 | data/square_duct_dns (Re*_τ 2041 case) | ? |
| Monkewitz2007 | Monkewitz, P. A., Chauhan, K. A. & Nagib, H. M. (2007). Phys. Fluids 19, 115101 (H relation; constant not verified, not used). details? | doi? | data/bl_zpg_oilfilm_nagib2007 README; R95; RESTART | ? |
| Monty2009 | Monty, J. P., Hutchins, N., Ng, H. C. H., Marusic, I. & Chong, M. S. (2009). J. Fluid Mech. 632, 431 (pipe vs channel outer region). details? | doi? | derivations | ? |
| Moser1987 | Moser, R. D. & Moin, P. (1987). Curved channel DNS. NASA TM-85974 | https://ntrs.nasa.gov/citations/19850003008 | data/curved_channel_dns README; R30, R38, R46; validation/turbmom_convex_curvature.py, turbmom_rotcurv_rule.py | ? |
| Moser1994 | Moser, R. D. & Rogers, M. M. (1994). NASA TM-108815 (preliminary plane-wake DNS; scanned, no text layer). details? | doi? | R51, R70, R79 (superseded by Moser et al. 1998) | ? |
| Moser1998 | Moser, R. D., Rogers, M. M. & Ewing, D. W. (1998). Self-similarity of time-evolving plane wakes. J. Fluid Mech. 367, 255–289; also TAM Report 829, UILU-ENG-1996-6016, University of Illinois (1996) | doi? | D44; data/plane_wake_moser1998; R47, R51, R55, R61–R63, R70, R78, R79, R83; D30; heldout | Drive |
| Mumford1982 | Mumford, J. C. (1982), plane-jet large eddies. details? | doi? | R78; wanted | ? |
| Mumford1983 | Mumford, J. C. (1983). J. Fluid Mech. 137 (plane-wake large eddies). details? | doi? | wanted (R72, R78) | ? |
| Nagib2007 | Nagib, H. M., Chauhan, K. A. & Monkewitz, P. A. (2007). Approach to an asymptotic state for zero pressure gradient turbulent boundary layers. Phil. Trans. R. Soc. A 365, 755–770 | 10.1098/rsta.2006.1948 | data/bl_zpg_oilfilm_nagib2007 (primary C_f, read via Nagib2024); R77, R95; scorecard | ? |
| Nagib2024 | Nagib, H. M., Monkewitz, P. A. & Sreenivasan, K. R. (2024, v4). arXiv:2312.01184 (reproduces the Nagib et al. 2007 table and figure). details? | arXiv:2312.01184 | data/bl_zpg_oilfilm_nagib2007; R95 | ? |
| Naqavi2018 | Naqavi, I. Z., Tyacke, J. C. & Tucker, P. G. (2018). J. Fluid Mech. 852 (wall-jet DNS). details? | doi? | data/wall_jet_gupta2020 (NTT1 row, y_max/z_T); R51 | Drive (preprint, owner upload) |
| Narasimha1972 | Narasimha, R. & Prabhu, A. (1972). J. Fluid Mech. 54. details? | doi? | R47, R78 (abstract only) | ? |
| NASA1973 | Free Turbulent Shear Flows, Vol. II: Summary of Data. NASA SP-321 (NTRS 19730018486) (1972 Langley conference) | https://ntrs.nasa.gov/citations/19730018486 | R78 | ? |
| Nickels1996 | Nickels, T. B. & Perry, A. E. (1996). J. Fluid Mech. 309 (round jet in co-flow). details? | doi? | wanted (R83) | ? |
| Nickels2004 | Nickels (2004), critical sublayer Reynolds number under pressure gradient. details? | doi? | R81 (form as recalled, unverified) | ? |
| Nikuradse1933 | Nikuradse, J. (1933). Strömungsgesetze in rauhen Rohren. VDI-Forschungsheft 361. English translation: Laws of flow in rough pipes, NACA TM 1292 (1950) | https://ntrs.nasa.gov/citations/19930093938 | data/rough_wall (nikuradse_friction.dat); data/rough_wall_transitional; R39, R49. (The Nikuradse pipe mixing-length profile in src/turbmom/closures.py cites no paper.) | ? |
| Obligado2016 | Obligado, M., Dairay, T. & Vassilicos, J. C. (2016). Phys. Rev. Fluids 1. details? | doi? | wanted (R78) | ? |
| Orlandi1997 | Orlandi & Fatica (1997), cylindrical-coordinate solver. details? | doi? | data/rotating_pipe_dns README (solver reference) | ? |
| Orlandi2025 | Orlandi, P., Soldati, G. & Pirozzoli, S. (2025). Effects of curvature on turbulent flow in concentric annuli and curved channels. J. Fluid Mech. 1009, A29 | 10.1017/jfm.2025.238 | data/annulus_dns; R25, R26, R35, R38, R46, R87, R90, R92, R93, R96 | ? |
| Oster1977 | Oster et al. (1977), forced mixing layer (flapping ribbon). details? | doi? | R78 (quoted) | ? |
| Oster1982 | Oster, D. & Wygnanski, I. (1982). J. Fluid Mech. 123, 91–130 (AGARD SHL03). details? | doi? | data/free_shear_r85 (oster1982_shl03); R70, R85 | ? |
| Österlund1999 | Österlund, J. M. (1999). Experimental studies of zero pressure-gradient turbulent boundary-layer flow. PhD thesis, KTH Stockholm. Profile database zpg_v1 | https://www.mech.kth.se/~jens/zpg/art/zpg.pdf ; https://www.mech.kth.se/~jens/zpg/ | data/bl_zpg_oilfilm_nagib2007 (osterlund_cases.csv, H target); R95 | ? |
| Österlund2000 | Österlund, Johansson, Nagib & Hites (2000). Phys. Fluids (oil-film c_f reproducibility ±1%). details? | doi? | data/bl_zpg_oilfilm_nagib2007 README | ? |
| Örlü2017 | Örlü et al. (2017), CICLoPE pipe friction and profiles. details? | doi? | wanted (R77) | ? |
| Pantano2002 | Pantano, C. & Sarkar, S. (2002). J. Fluid Mech. 451. details? | doi? | wanted (data/free_shear_r85 README; R85) | ? |
| Perry1973 | Perry, A. E. & Schofield, W. H. (1973). Mean velocity and shear stress distributions in turbulent boundary layers. Phys. Fluids 16, 2068–2074 | doi? | D41 (APG outer defect law in the maximum-shear-stress velocity scale; named only, via a web search; no open copy found) | ? |
| Perry1982 | Perry & Chong (1982), attached-eddy hierarchy. details? | doi? | derivations | ? |
| Perry1995 | Perry & Marusic (1995), attached-eddy model. details? | doi? | derivations | ? |
| Pirozzoli2014 | Pirozzoli, S., Bernardini, M. & Orlandi, P. (2014). Turbulence statistics in Couette flow at high Reynolds number. J. Fluid Mech. 758, 327–343 | 10.1017/jfm.2014.529 ; https://newton.dma.uniroma1.it/couette/ | data/couette_dns; data/wall_budget_dns/couette_pirozzoli; R51, R67, R80, R92, R93, R100; D27, D33; scorecard | Drive (owner upload 2026-12-11) |
| Pirozzoli2018 | Pirozzoli, S., Modesti, D., Orlandi, P. & Grasso, F. (2018). Turbulence and secondary motions in square duct flow. J. Fluid Mech. 840, 631–655 | 10.1017/jfm.2018.66 ; https://newton.dma.uniroma1.it/square_duct/ | data/square_duct_dns; R19, R45, R87 | ? |
| Pirozzoli2021 | Pirozzoli, S., Romero, J., Fatica, M., Verzicco, R. & Orlandi, P. (2021). One-point statistics for turbulent pipe flow up to Re_τ ≈ 6000. J. Fluid Mech. 926, A28 | 10.1017/jfm.2021.727 ; arXiv:2103.13383 | data/pipe_dns (2021 series); data/wall_budget_dns/pipe_pirozzoli2021; D33; codex_queue | ? |
| Pirozzoli2023 | Pirozzoli, S. (2023). Searching for the log law in open channel flow. J. Fluid Mech. 971, A15 | 10.1017/jfm.2023.616 ; https://newton.dma.uniroma1.it/open_channel/ | data/open_channel_dns; R51, R80; scorecard | ? |
| Pirozzoli2024 | Pirozzoli, S. (2024). On the streamwise velocity variance in the near-wall region of turbulent flows. J. Fluid Mech. 989, A5 | 10.1017/jfm.2024.467 ; https://newton.dma.uniroma1.it/pipe/ | data/pipe_dns (Re_τ 500–12000); R20, R51, R67, R80; scorecard; D41 | ? |
| Pirozzoli2025 | Pirozzoli, S. & Wei, T. (2025). On pressure fluctuations in the near-wall region of turbulent flows. J. Fluid Mech. 1010, A10 | 10.1017/jfm.2025.264 | data/pipe_dns (2024–2025 release); scorecard | ? |
| Pope1978 | Pope, S. B. (1978). AIAA J. 16, 279–281 (vortex-stretching term in the ε equation). details? | 10.2514/3.7521 | D44; R78 (listing only); D18 | ? |
| Pope2000 | Pope, S. B. (2000). Turbulent Flows (book); ch. 5 public figure set (pope.mae.cornell.edu). details? | doi? | data/intermittency_free_shear (figs. 5.40, 5.43); R18, R64, R75, R78; validation/turbmom_free_shear.py, turbmom_round_wake_budget.py | ? |
| Porpora2026 | Porpora, G., Soldati, G., Palumbo, A., Di Mascio, A. & Pirozzoli, S. (2026). Curvature effects on wall pressure fluctuations in moderate-Reynolds-number channel flow. AIAA Journal, 1–18 | 10.2514/1.J067160 ; https://newton.dma.uniroma1.it/curved_channel/ | data/curved_channel_dns; R17, R30, R38, R46 | ? |
| Pot1979 | Pot (1979). NLR TR-79063 (plane wake). details? | doi? | R47 | ? |
| Pozuelo2022 | Pozuelo et al. (2022), KTH pressure-gradient boundary layers. details? | doi? | R14 | ? |
| Prabhu1972 | Prabhu, A. & Narasimha, R. (1972). J. Fluid Mech. 54. details? | doi? | R78 (abstract only) | ? |
| Prandtl1942 | Prandtl, L. (1942). ZAMM 22 (free-shear eddy viscosity ν_t ∝ b ΔU). details? | doi? | D44; R56, R57, R63, R78; wanted; D41 (named only, not read) | ? |
| Prandtl1945 | Prandtl, L. (1945). Nachr. Akad. Wiss. Göttingen (one-equation model). details? | doi? | R78; derivations; wanted | ? |
| Ramaprian1982 | Ramaprian, Patel & Sastry (1982), plane wake. details? | doi? | R47 | ? |
| Ramaprian1985 | Ramaprian, B. R. & Chandrasekhara, M. S. (1985). J. Fluids Eng. 107 (plane jet). details? | doi? | overlay in data/plane_jet_temporal; R51, R79; wanted (R85) | ? |
| Redford2012 | Redford, J. A., Castro, I. P. & Coleman, G. N. (2012). J. Fluid Mech. 710, 419–452 (temporal round wake DNS). details? | doi? | R75, R78, R79 (abstract only); wanted | ? |
| Reynolds1967 | Reynolds, W. C. & Tiederman, W. G. (1967). Stability of turbulent channel flow, with application to Malkus's theory. J. Fluid Mech. 27, 253-272 | 10.1017/S0022112067000308 | src/turbmom/closures.py | ? |
| Richards1993 | Richards & Pitts (1993), round jet. details? | doi? | wanted (R78) | ? |
| Rodi1972 | Rodi (1972), algebraic stress model (C_μ as a function of P/ε). details? | doi? | derivations; RESTART; R78 | ? |
| Rodi1993 | Rodi, W., Mansour, N. N. & Michelassi, V. (1993). J. Fluids Eng. 115, 196. details? | doi? | D27 literature check (abstract only) | ? |
| Rogers1994 | Rogers, M. M. & Moser, R. D. (1994). Direct simulation of a self-similar turbulent mixing layer. Phys. Fluids 6(2), 903–923 (also AGARD SHL05) | 10.1063/1.868325 | data/mixing_layer_rogers_moser1994; data/free_shear_r85 (rogers_moser1994_shl05); R51, R61–R63, R66, R70–R72, R74, R78, R83, R85, R96, R97; heldout | Drive |
| Rogers2002 | Rogers, M. M. (2002). J. Fluid Mech. 463 (only its appendix is open). details? | doi? | wanted (R79) | ? |
| Rotta1951 | Rotta (1951), length-scale equation. details? | doi? | derivations | ? |
| Rubel1985 | Rubel (1985), Pope's term in the radial jet. details? | doi? | D18 literature check; not obtained | ? |
| Sadeghi2018 | Sadeghi, H., Oberlack, M. & Gauding, M. (2018). J. Fluid Mech. 854 (temporal plane jet). details? | doi? | wanted (R79) | ? |
| Samie2018 | Samie et al. (2018). J. Fluid Mech. 851 (Melbourne, Re_τ 6000–20000). details? | doi? | wanted (R77) | ? |
| Schlatter2009 | Schlatter et al. (2009). Bulletin APS 54:19, page 59. details? | doi? | cited in data/bl_dns and data/wall_budget_dns/zpg file headers | ? |
| Schlatter2010 | Schlatter, P. & Örlü, R. (2010). J. Fluid Mech. 659 (ZPG boundary-layer DNS). Data: KTH archive. details? | https://www.mech.kth.se/~pschlatt/DATA/ | data/bl_dns; data/wall_budget_dns/zpg; R15, R48, R67, R80–R82, R84, R88, R94; D8; scorecard; D41 | ? |
| Schwarz1961 | Schwarz & Cosart (1961), wall jet. details? | doi? | data/wall_jet_gupta2020 (SC1 rows) | ? |
| Shah2010 | Shah (2010), AFMC paper on equilibrium boundary layers (owner upload; lists Re_θ and β_max only). details? | doi? | R86 (not usable) | ? |
| She2017 | She, Z.-S., Chen, X. & Hussain, F. (2017). J. Fluid Mech. 827, 322. details? | doi? | derivations | ? |
| Shi2024 | Shi et al. (2024), database of 1018 rough surfaces. details? | arXiv:2405.09256 | data/rough_wall_transitional README (not usable: one Re, no k_s) | ? |
| Shih1995 | Shih et al. (1995), realizable k–ε. details? | doi? | wanted (R78) | ? |
| Shockling2006 | Shockling, M. A., Allen, J. J. & Smits, A. J. (2006). J. Fluid Mech. 564, 267–285 (honed Superpipe). details? | 10.1017/S0022112006001467 | wanted (data/rough_wall) | ? |
| Sillero2013 | Sillero, J. A., Jiménez, J. & Moser, R. D. (2013). One-point statistics for turbulent wall-bounded flows at Reynolds numbers up to δ+ ≈ 2000. Phys. Fluids 25, 105102. Data: Madrid DNS archive | 10.1063/1.4823831; https://torroja.dmt.upm.es/turbdata/blayers/high_re/ (open copy https://oa.upm.es/88145/) | data/bl_zpg_sillero2013; validation/turbmom_highre_wall_targets.py; data/wall_budget_dns/zpg_sillero; D32, D33 | ? |
| Simens2009 | Simens, M. P., Jiménez, J., Hoyas, S. & Mizuno, Y. (2009). A high-resolution code for turbulent boundary layers. J. Comput. Phys. 228(11), 4218–4231 | doi? | cited in data/wall_budget_dns/zpg_sillero file headers | ? |
| Skare1994 | Skare, P. E. & Krogstad, P.-Å. (1994). A turbulent equilibrium boundary layer near separation. J. Fluid Mech. 272, 319–348 | doi? | wanted (R86) | ? |
| Soldati2025 | Soldati, G. et al. (2025). Reynolds number effects on turbulent flow in curved channels. J. Fluid Mech. 1007, A28 (co-authors not listed in repo). details? | 10.1017/jfm.2025.52 | data/curved_channel_dns (soldati2025_table1.dat); R30, R38, R46 | ? |
| Spalart1986 | Spalart, P. R. (1986). Numerical study of sink-flow boundary layers. J. Fluid Mech. 172, 307–328. Also NASA TM-88220 (1986), Numerical simulation of boundary layers. Part 3: Turbulence and relaminarization in sink flows | https://ntrs.nasa.gov/citations/19880004901 | data/sink_flow_spalart1986; R80, R81, R86 | ? |
| Spalart1992 | Spalart & Allmaras (1992), one-equation turbulence model. details? | doi? | src/turbmom/sa.py (baseline closure); rans2d.py, rans2d_curv.py (SA-noft2) | ? |
| Spalart1994 | Spalart & Allmaras (1994), one-equation turbulence model. details? | doi? | src/turbmom/sa.py, sigma.py; R62, R78 | ? |
| Speziale1991 | Speziale, Sarkar & Gatski (1991), SSG pressure-strain model. details? | doi? | R68; validation/turbmom_r68_phi.py | ? |
| Sreenivasan1981 | Sreenivasan (1981). AIAA J. (plane wake). details? | doi? | R47 | ? |
| Sreenivasan1982 | Sreenivasan & Narasimha (1982). J. Fluids Eng. (plane wake). details? | doi? | R47 | ? |
| Stanley1999 | Stanley & Sarkar (1999), LBNL preprint on eScholarship (spatial plane jet DNS; normal stresses only). details? | doi? | R85 (obtained, not usable) | ? |
| Stanley2002 | Stanley, S. A., Sarkar, S. & Mellado, J. P. (2002). J. Fluid Mech. 450 (spatial plane jet DNS). details? | doi? | wanted (R79, R83, R85; D19) | ? |
| Sumitani1993 | Sumitani, Y. & Kasagi, N. (1993). A direct numerical simulation of turbulent channel flow with injection and suction. AIAA Paper 93-3101 | doi? | data/channel_injection_suction (reference requested by the database) | ? |
| Sumitani1995 | Sumitani, Y. & Kasagi, N. (1995). Direct numerical simulation of turbulent transport with uniform wall injection and suction. AIAA J. 33(12). Data: THTLAB database CH122_BS.WL1 | http://thtlab.jp/DNS/CH122_BS.WL1 | data/channel_injection_suction (not yet used in a result) | ? |
| Tailland1967 | Tailland & Mathieu (1967), wall jet. details? | doi? | data/wall_jet_gupta2020 (TM1–3 rows) | ? |
| Taveira2013 | Taveira & da Silva (2013/2014), plane-jet DNS. details? | doi? | wanted (R75; data/intermittency_free_shear README) | ? |
| Teixeira2000 | Teixeira & Belcher (2000). details? | doi? | derivations; not obtained | ? |
| Tennekes1972 | Tennekes & Lumley (1972), textbook. details? | doi? | wanted (R78) | ? |
| Thakkar2017 | Thakkar, M., Busse, A. & Sandham, N. D. (2017). Surface correlations of hydrodynamic drag for transitionally rough engineering surfaces. J. Turbulence 18(2), 138–169 (Glasgow Enlighten 130697) | doi? | data/rough_wall_transitional (thakkar2017_17surfaces.dat, sample s8); R49 | ? |
| Thakkar2018 | Thakkar, M., Busse, A. & Sandham, N. D. (2018). Direct numerical simulation of turbulent channel flow over a surrogate for Nikuradse-type roughness. J. Fluid Mech. 837, R1 | 10.1017/jfm.2017.873 | data/rough_wall_transitional; R49 | ? |
| Thomas1989 | Thomas & Chu (1989), plane wake. details? | doi? | wanted (data/free_shear_r85 README; R85) | ? |
| Thomas2004 | Thomas & Liu (2004), plane jet. details? | doi? | wanted (R79) | ? |
| Townsend1956 | Townsend, A. A. (1956), The Structure of Turbulent Shear Flow (book; repo says "book"). details? | doi? | R47 (cylinder far-wake constant quoted via Weygandt & Mehta), R78; wanted | ? |
| Townsend1961 | Townsend (1961), inactive motion. details? | doi? | derivations (from memory) | ? |
| Townsend1970 | Townsend, A. A. (1970). J. Fluid Mech. 41, 13. details? | doi? | R78 (abstract only); wanted | ? |
| Townsend1976 | Townsend, A. A. (1976), book (2nd edition of Townsend 1956). details? | doi? | R78; derivations (attached eddies); wanted | ? |
| Uberoi1970 | Uberoi & Freymuth (1970). Phys. Fluids 13 (sphere wake). details? | doi? | R75; wanted (data/intermittency_free_shear README); round-wake README (not a target) | ? |
| Vallikivi2015 | Vallikivi, M., Hultmark, M. & Smits, A. J. (2015). Turbulent boundary layer statistics at very high Reynolds number. J. Fluid Mech. 779, 371–389. Data: Princeton Gas Dynamics Lab | 10.1017/jfm.2015.273 ; https://smits.princeton.edu/high-reynolds-number-boundary-layer-data | data/bl_hrtf_vallikivi2015; data/bl_zpg_oilfilm_nagib2007 (secondary); R77, R84, R88, R95 | ? |
| vanReeuwijk2014 | van Reeuwijk, M. & Holzner, M. (2014). The turbulence boundary of a temporal jet. J. Fluid Mech. 739, 254–275 | arXiv:1304.0476 | data/plane_jet_temporal (vrh2014 fig. 4); R79; D30 | ? |
| vanReeuwijk2015 | van Reeuwijk, M. & Craske, J. (2015). Energy-consistent entrainment relations for jets and plumes. J. Fluid Mech. 782, 333–355 | doi? | R78 | ? |
| Verzicco1996 | Verzicco & Orlandi (1996), staggered finite-difference solver. details? | doi? | data/pipe_dns README (solver reference) | ? |
| Wang2026 | Wang, T., Zhang, C. & Zhao, Y. (2026). Asymmetric particle transport in turbulent flows within concentric annular ducts. J. Fluid Mech. 1037, A18 | 10.1017/jfm.2026.11697 ; arXiv:2605.26981 | data/annulus_wang2026; R40, R87, R90, R93 | ? |
| WatanabeND | Watanabe et al., temporal jets. details? | doi? | wanted (R79) | ? |
| Wei2023 | Wei, T. & Knopp, T. (2023). Outer scaling of the mean momentum equation for turbulent boundary layers under adverse pressure gradient. J. Fluid Mech. 958, A9 | https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/outer-scaling-of-the-mean-momentum-equation-for-turbulent-boundary-layers-under-adverse-pressure-gradient/5463DD82D193A315C0313F9C646B8423 | D41 (abstract only, via a web search; open-access status not checked) | ? |
| Weisbrot1988 | Weisbrot & Wygnanski (1988), forced mixing layer. details? | doi? | wanted (R70) | ? |
| Westerweel2009 | Westerweel, J., Fukushima, C., Pedersen, J. M. & Hunt, J. C. R. (2009). Momentum and scalar transport at the turbulent/non-turbulent interface of a jet. J. Fluid Mech. 631, 199–230 | doi? | data/intermittency_free_shear; R75, R78 | ? |
| Weygandt1989 | Weygandt, J. H. & Mehta, R. D. (1989). Asymptotic behavior of a flat plate wake. JIAA TR-95, Stanford University (NASA-CR-185917) | https://ntrs.nasa.gov/api/citations/19890019956/downloads/19890019956.pdf | data/plane_wake_weygandt_mehta1989; R47, R51, R64, R66, R70, R85; validation/turbmom_wake.py; D41 | ? |
| Weygandt1993 | Weygandt & Mehta (1993), flat-plate wake experiment (as cited by Moser et al. 1998). details? | doi? | data/plane_wake_moser1998 README; R55 | ? |
| Wilcox1988 | Wilcox (1988), k–ω model constants. details? | doi? | src/turbmom/komega.py | ? |
| Wilcox2006 | Wilcox (2006), k–ω model (cross-diffusion, stress limiter, f_β). details? | doi? | D44; src/turbmom/sigma.py, komega.py; R62, R77, R78 | ? |
| Wilcox2008 | Wilcox, D. C. (2008). AIAA J. 46. details? | doi? | R78; D18; wanted | ? |
| Wolfshtein1969 | Wolfshtein (1969), one-equation k–L model. details? | doi? | derivations | ? |
| Woodcock2015 | Woodcock & Marusic (2015). Phys. Fluids 27. details? | doi? | derivations | ? |
| Wygnanski1969 | Wygnanski, I. & Fiedler, H. (1969). J. Fluid Mech. 38, 577 (round jet). details? | doi? | data/round_jet_hcg1994 README (S = 0.086); R72, R75, R78; wanted | ? |
| Wygnanski1970 | Wygnanski, I. & Fiedler, H. E. (1970). J. Fluid Mech. 41, 327–361 (single-stream mixing layer; AGARD SHL00). details? | doi? | data/free_shear_r85 (wygnanski_fiedler1970_shl00); data/intermittency_free_shear (via Pope fig. 5.43); R72, R75, R83, R85 | ? |
| Wygnanski1986 | Wygnanski, I., Champagne, F. & Marasli, B. (1986). On the large-scale structures in two-dimensional, small-deficit, turbulent wakes. J. Fluid Mech. 168, 31–71 | 10.1017/S0022112086000289 | data/plane_wake_wygnanski1986; data/free_shear_r85 (wygnanski1986_readings.json); R47, R51, R55, R61–R64, R70, R78, R79, R85; heldout | Drive |
| Xiao2024 | Xiao, M., Ceci, A., Orlandi, P. & Pirozzoli, S. (2024). Direct numerical simulation of drag reduction in rotating pipe flow up to Re_τ ≈ 3000. J. Fluid Mech. 996, A24 | 10.1017/jfm.2024.811 ; https://newton.dma.uniroma1.it/rotating_pipe/ | data/rotating_pipe_dns; R20, R29, R37 | ? |
| Xu2002 | Xu & Antonia (2002), round jet. details? | doi? | wanted (R78) | ? |
| Yang2022 | Yang, J., Stroh, A., Chung, D. & Forooghi, P. (2022). Direct numerical simulation-based characterization of pseudo-random roughness in minimal channels. J. Fluid Mech. 941, A47 | 10.1017/jfm.2022.331 ; arXiv:2106.08160 | data/rough_wall (G24 profiles); data/rough_wall_transitional; R39, R49 | ? |
| Zhang2024 | Zhang, Y., Pullin, D. I., Cheng, W. & Luo, X. (2024). Direct numerical simulation of turbulent, generalized Couette-Poiseuille flow. J. Fluid Mech. 997, A76 | 10.1017/jfm.2024.799 | data/couette_poiseuille_zhang2024; R44, R89, R92, R93; D37 | ? |
| Zhao2026 | Zhao, Wang & Lyu (2026), concentric-annulus DNS at Re_b = 3000, M_b = 0.4. details? | arXiv:2601.04590 | validation/turbmom_annulus.py (four cases, Table 1); R25, R87, R90, R93 | ? |

## Hyptran (paused project) sources found under data/

Listed for completeness only. These are not used by turbmom.

- `data/*.json` sources: Schuabb et al. 2025, J. Fluid Mech. 1017, A33 (doi 10.1017/jfm.2025.369); Marineau et al.
  2014, AIAA Paper 2014-3108 (doi 10.2514/6.2014-3108); Balakumar & Chou 2018, AIAA J. 56(1), 193–208
  (doi 10.2514/1.J056040); Casper et al. 2016, AIAA J. 54(4); Leidy et al. 2021, AIAA Paper 2021-0149
  (doi 10.2514/6.2021-0149); Rufer & Berridge 2011, AIAA Paper 2011-3877 (doi 10.2514/6.2011-3877); Hildebrand,
  Choudhari & Duan 2022, AIAA Paper 2022-3776 (doi 10.2514/6.2022-3776); Hildebrand, Choudhari & Duan 2023, AIAA J.
  61(11) (doi 10.2514/1.J062631); Hildebrand et al. 2020, AIAA Paper 2020-0587 (doi 10.2514/6.2020-0587).
- PDFs in `data/sources/` (gitignored): Chou 2018 AIAA Aviation, LaRC 20-inch Mach 6 freestream fluctuations
  (NTRS 20190000987); Duan 2018 AIAA, freestream disturbances in conventional tunnels (NTRS 20180006167); Duan 2019
  J. Spacecraft Rockets, freestream disturbances (NSF PAR 10097049).
- `data/sources/pitot/`: chou2018.pdf, duan2018.pdf, hildebrand2020.pdf, nsf10074135.pdf, nsf10097049.pdf,
  ntrs20200002794.pdf.

## Separated-flow benchmark sources (added 2026-12-11 from the targets session, commit 1879bab)

| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Ali2022 | H. Ali, N. B. Khan, M. Jameel et al. (2022), numerical study of spanwise length and mesh density for the cylinder at Re 3900 using LES, PLoS ONE 17(4) e0266065 | doi:10.1371/journal.pone.0266065 | data/cylinder_re3900_parnaudeau2008 | Drive |
| Breuer2009 | M. Breuer, N. Peller, Ch. Rapp & M. Manhart (2009), Flow over periodic hills – numerical and experimental study in a wide range of Reynolds numbers, Comput. Fluids 38(2) 433-457 | doi? | data/periodic_hill_breuer2009 (via ERCOFTAC UFR 3-30) | wanted |
| Coles1979 | D. Coles & A. J. Wadcock (1979), Flying-hot-wire study of flow past an NACA 4412 airfoil at maximum lift, AIAA J. 17(4) 321-329 | doi:10.2514/3.61127 | data/naca4412_coles_wadcock1979 | Drive (found open 2026-12-11: Caltech Authors 38369) |
| Griffin2021 | Griffin, K. P., Fu, L. & Moin, P. (2021). General method for determining the boundary layer thickness in nonequilibrium flows. Phys. Rev. Fluids 6, 024608 | 10.1103/PhysRevFluids.6.024608 ; https://arxiv.org/abs/2010.14656 | D39 (front from the inviscid velocity U_I) | ? (open on arXiv) |
| Eaton1981 | Eaton, J. K. & Johnston, J. P. (1981). A review of research on subsonic turbulent flow reattachment. AIAA J. 19(9), 1093-1100 (recalled, not re-read) | doi? | D39 (literature) | wanted |
| Degani1986 | Degani, D. & Schiff, L. B. (1986). Computation of turbulent supersonic flows around pointed bodies having crossflow separation. J. Comput. Phys. 66, 173-196 (named via a search snippet; not read) | doi? | D39 (literature) | wanted |
| Bradshaw1972 | Bradshaw, P. & Wong, F. Y. F. (1972). The reattachment and relaxation of a turbulent shear layer. J. Fluid Mech. 52, 113–135 | https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/reattachment-and-relaxation-of-a-turbulent-shear-layer/AB11B442C7EA05A5F78191356B1FB4C8 | D42 §1, §5.5 (abstract only, from a search snippet: the length scale drops sharply after reattachment; slow relaxation) | wanted (no open copy found) |
| Castro1998 | Castro, I. P. & Epik, E. (1998). Boundary layer development after a separated region. J. Fluid Mech. 374, 91–116 (secondary abstract and search summary only) | doi:10.1017/S0022112098002377 (not verified) | D43 §1 (slow recovery; inner region under relaxing outer turbulence) | wanted |
| Elliott1958 | Elliott, W. P. (1958). The growth of the atmospheric internal boundary layer. Trans. Am. Geophys. Union 39, 1048–1054 (recalled, not re-read) | doi? | D43 §1 (internal-layer growth ~ fetch^0.8, fitted constant) | wanted |
| Antonia1971 | Antonia, R. A. & Luxton, R. E. (1971/72). The response of a turbulent boundary layer to a step change in surface roughness, Parts 1–2. J. Fluid Mech. 48, 721–761 and 53, 737–757 (recalled, not re-read) | doi? | D43 §1 (internal-layer edge from the knee in U against ln y) | wanted |
| Driver1985 | D. M. Driver & H. L. Seegmiller (1985), Features of a reattaching turbulent shear layer in divergent channel flow, AIAA J. 23(2) 163-171 | doi:10.2514/3.8890 | data/backstep_driver1985, data/backstep_driver1985_profiles (original LDV/C_f/C_p/Pitot tables via TMR Bradshaw disk d4 and ERCOFTAC C.30; paper not open, not read); D42 (alpha = 0 profiles, C_f, C_p) | wanted |
| Greenblatt2006 | D. Greenblatt et al. (2006), Experimental investigation of separation control Part 1: baseline and steady suction, AIAA J. 44(12) 2820-2830 | doi:10.2514/1.13817 | data/hump_greenblatt2006, data/tmr_hump (experiment behind the TMR case) (incl. 2-D PIV profiles and the PIV uncertainty, read in the open conference version AIAA 2004-2220 https://ntrs.nasa.gov/api/citations/20040084074/downloads/20040084074.pdf) | Drive (found open 2026-12-11: conference version AIAA 2004-2220, NTRS 20040084074) |
| Hastings1987 | R. C. Hastings & B. R. Williams (1987), Studies of the flow field near a NACA 4412 aerofoil at nearly maximum lift, Aeronaut. J. 91(901) 29-44 | doi:10.1017/S0001924000016079 | data/naca4412_coles_wadcock1979 (value quoted by Wadcock 1987) | Drive (found open 2026-12-11: report version RAE TM Aero 2026, 1984, DTIC AD-A157750 scan via a third-party site; cover marked UNLIMITED distribution) |
| Ko1993 | S. H. Ko (1993), Computation of turbulent flows over backward and forward-facing steps using a near-wall Reynolds stress model, CTR Annual Research Briefs 1993 | https://ntrs.nasa.gov/api/citations/19940019672/downloads/19940019672.pdf | data/backstep_driver1985 | Drive |
| Krank2018 | B. Krank, M. Kronbichler & W. A. Wall (2018), A multiscale approach to hybrid RANS/LES wall modeling within a high-order discontinuous Galerkin scheme using function enrichment, Int. J. Numer. Meth. Fluids | doi:10.1002/fld.4712; arXiv:1705.08813 | data/periodic_hill_breuer2009 | Drive |
| Krank2018data | B. Krank, M. Kronbichler & W. A. Wall, DNS reference data for periodic hills at Re 5600 and 10595 (dataset, mediaTUM) | doi:10.14459/2018mp1415670 | data/periodic_hill_breuer2009 (cited) | dataset |
| Ladson1988 | C. L. Ladson (1988), Effects of independent variation of Mach and Reynolds numbers on the low-speed aerodynamic characteristics of the NACA 0012 airfoil section, NASA TM-4074 | https://ntrs.nasa.gov/citations/19880019495 | NACA 0012 case (dropped) | Drive |
| Le1997 | H. Le, P. Moin & J. Kim (1997), Direct numerical simulation of turbulent flow over a backward-facing step, J. Fluid Mech. 330, 349-374 | doi:10.1017/S0022112096003941 | data/backstep_driver1985 (abstract only) | Drive (found open 2026-12-11: report version Le & Moin 1995, Stanford TF-58, web.stanford.edu/group/tfsa/TF_reports/TF-058_Le.pdf) |
| Naughton2006 | J. W. Naughton, S. A. Viken & D. Greenblatt (2006), Skin-friction measurements on the NASA hump model, AIAA J. 44(6) 1255-1265 | doi:10.2514/1.14192 | data/hump_greenblatt2006 (Cf via TMR) | wanted |
| Parnaudeau2008 | P. Parnaudeau, J. Carlier, D. Heitz & E. Lamballais (2008), Experimental and numerical studies of the flow over a circular cylinder at Reynolds number 3900, Phys. Fluids 20, 085101 | doi? (HAL hal-02590739) | data/cylinder_re3900_parnaudeau2008 (via secondary sources) | Drive (owner upload 2026-12-11) |
| Pereira2021 | F. S. Pereira, F. F. Grinstein & D. M. Israel (2021), Verification and validation: the path to predictive scale-resolving simulations of turbulence | arXiv:2103.09899 | data/cylinder_re3900_parnaudeau2008 | Drive |
| Rapp2011 | Ch. Rapp & M. Manhart (2011), Flow over periodic hills: an experimental study, Exp. Fluids 51, 247-269 | doi? | cited, no numbers | wanted |
| Uzun2017 | A. Uzun & M. R. Malik (2017), Wall-resolved large-eddy simulation of flow separation over NASA wall-mounted hump, AIAA paper | https://ntrs.nasa.gov/api/citations/20170000736/downloads/20170000736.pdf | data/hump_greenblatt2006 | Drive |
| Wadcock1979 | A. J. Wadcock (1979), Structure of the turbulent separated flow around a stalled airfoil, NASA CR-152263 | https://ntrs.nasa.gov/api/citations/19790012839/downloads/19790012839.pdf | data/naca4412_coles_wadcock1979 | Drive |
| Wadcock1987 | A. J. Wadcock (1987), Investigation of low-speed turbulent separated flow around airfoils, NASA CR-177450 | https://ntrs.nasa.gov/api/citations/19880003089/downloads/19880003089.pdf | data/naca4412_coles_wadcock1979 | Drive |
| Gartling1990 | D. K. Gartling (1990), A test problem for outflow boundary conditions - flow over a backward-facing step, Int. J. Numer. Methods Fluids 11(7) 953-967 | doi? | data/gartling_bfs (values quoted via Katsoudas 2025; original not read); validation/turbmom_rans2d_laminar | wanted |
| Katsoudas2025 | S. C. Katsoudas, G. T. Chrimatopoulos, M. A. Xenos & E. E. Tzirtzilakis (2025), A finite volume and Levenberg-Marquardt optimization framework for benchmarking MHD flows over backward-facing steps, Mathematics 13, 2953 | https://arxiv.org/abs/2507.16509 | data/gartling_bfs (Table 2, Re 800) | Drive |
| Bradshaw_CTTM | NASA Turbulence Modeling Resource, "Collaborative Testing of Turbulence Models" (Bradshaw, Launder & Lumley data disks), disk d4: Driver & Seegmiller backstep files bakstp1-3.dat, taken 2026-12-11 from the TMBWG mirror | https://tmbwg.github.io/turbmodels/bradshaw.html | data/backstep_driver1985_profiles (raw/bakstp1.dat, bakstp2.dat) | web (US Government work; no PDF) |
| ERCOFTAC_C30 | ERCOFTAC Classic Collection case C.30, "Backward-Facing Step with Inclined Opposite Wall" (Driver & Seegmiller), description and data files; measurement uncertainties (C_f +-8%/+-15%, C_p +-0.009) quoted from its description | http://cfd.mace.manchester.ac.uk/ercoftac/doku.php?id=cases:case030 | data/backstep_driver1985_profiles (cross-check, uncertainties) | web (no PDF) |
| CFDVAL2004_Case3 | NASA CFDVAL2004 workshop, Case 3 (wall-mounted hump) experimental data page: 2-D PIV extract, data notes and accuracy statements, taken 2026-12-11 from the TMBWG mirror | https://tmbwg.github.io/turbmodels/Other_exp_Data/CFDVAL2004/case3expdata.html | data/hump_greenblatt2006 | web (US Government work; no PDF) |
| Rumsey_TMR | C. L. Rumsey et al., NASA Langley Turbulence Modeling Resource (flat plate VERIF/2DZP; 2D backward-facing step 2DBFS; 2D wall-mounted hump 2DWMH, no plenum: grids and CFL3D SA results), taken 2026-12-11 from the TMBWG mirror tmbwg.github.io/turbmodels | https://turbmodels.larc.nasa.gov ; https://tmbwg.github.io/turbmodels/nasahump_val_sa.html ; grids https://www.nasa.gov/wp-content/uploads/2026/02/nasahump-grids.zip | data/tmr_flatplate, data/tmr_backstep (incl. CFL3D SA u, u'v' profiles), data/hump_greenblatt2006 (2DWMH exp. profiles, sa_cfl3d/); validation/turbmom_rans2d_flatplate, turbmom_rans2d_backstep, turbmom_step_profile_targets, turbmom_step_profile_sa_baseline; data/tmr_flatplate, data/tmr_backstep, data/tmr_hump; validation/turbmom_rans2d_flatplate, turbmom_rans2d_backstep, turbmom_rans2d_curv_hump | web (US Government work; no PDF) |
| ERCOFTAC_UFR3-30 | ERCOFTAC Knowledge Base Wiki, UFR 3-30 "Flow over periodic hills", Test Case page: hill contour polynomials (Mellen et al. 2000, after Almeida et al. 1993) and Re definition, read 2026-12-11 | https://kbwiki.ercoftac.org/w/index.php?title=UFR_3-30_Test_Case | validation/turbmom_rans2d_curv_hill_common.py (geometry); data/periodic_hill_breuer2009 (evaluation page) | web (no PDF) |
| Kovasznay1948 | L. I. G. Kovasznay (1948), Laminar flow behind a two-dimensional grid, Proc. Cambridge Philos. Soc. 44, 58-62 (exact steady Navier-Stokes solution used as a verification case) | doi? | validation/turbmom_rans2d_curv_order; tests/test_rans2d_curv.py | wanted (formula standard; paper not read) |
| RhieChow1983 | C. M. Rhie & W. L. Chow (1983), Numerical study of the turbulent flow past an airfoil with trailing edge separation, AIAA J. 21(11), 1525-1532 (momentum interpolation on collocated grids) | doi? | src/turbmom/rans2d_curv.py (method named in the docstring) | wanted (method standard; paper not read) |

Also in Drive (hyptran subfolder): Chou 2018, Duan 2018, Duan 2019, Hildebrand 2020, the SciTech 2018 tunnel-noise paper (NSF PAR 10074135), NTRS 20200002794.

## High-Re wall-layer data (added 2026-12-11, data session research/turbmom-data-highre-wall)

| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| EitelAmor2014 | Eitel-Amor, G., Örlü, R. & Schlatter, P. (2014). Simulation and validation of a spatially evolving turbulent boundary layer up to Re_θ = 8300. Int. J. Heat Fluid Flow 47, 57–69. Data: KTH/FAU simulation database (LES profiles) | 10.1016/j.ijheatfluidflow.2014.02.006; https://www.lstm.tf.fau.de/database/simulation-database/ | data/bl_zpg_les_eitelamor2014; validation/turbmom_highre_wall_targets.py | wanted (closed access) |
| Knoop2025 | Knoop, M. W., Hassanein, A. & Baars, W. J. (2025). Development and characterisation of a turbulent boundary layer facility at the Delft University of Technology. Aerospace Sci. Technol. 168, 110972 (CC BY) | 10.1016/j.ast.2025.110972 | data/bl_zpg_piv_knoop2025; validation/turbmom_highre_wall_targets.py | ? (open access; publisher blocks automated download) |
| Knoop2025data | Knoop, M. W. et al. (2025). Dataset underlying the publication: Development and characterisation of a turbulent boundary layer facility at the Delft University of Technology. 4TU.ResearchData, CC BY 4.0 | 10.4121/d0af5e8b-6bde-4c02-a165-c752b5ab435a | data/bl_zpg_piv_knoop2025 (PIV profiles) | dataset |
| Rkein2023 | Rkein, H. & Laval, J.-P. (2023). Direct numerical simulation of adverse pressure gradient turbulent boundary layer up to Re_θ ≃ 8000. Int. J. Heat Fluid Flow 103, 109195 | 10.1016/j.ijheatfluidflow.2023.109195; https://hal.science/hal-04166459v1/document | data/apg_bl_dns_rkein2023 (β definition); validation/turbmom_highre_wall_targets.py | ? |
| Rkein2021 | Rkein, H. (2021). Direct numerical simulation of wall turbulence subjected to an adverse pressure gradient. PhD thesis, Université de Lille | https://pepite-depot.univ-lille.fr/LIBRE/EDENGSYS/2021/2021LILUN031.pdf | data/apg_bl_dns_rkein2023 (edge, δ99, δ1, θ definitions; thesis §3.4) | ? (96 MB; compress before upload) |
| Laval2024 | Laval, J.-P. (2024). Data and statistics of a direct numerical simulation of adverse pressure gradient turbulent boundary layer. Recherche Data Gouv, CC BY 4.0 | 10.57745/FMZ9HP | data/apg_bl_dns_rkein2023 | dataset |
| SpalartWatmuff1993 | Spalart, P. R. & Watmuff, J. H. (1993). Experimental and numerical study of a turbulent boundary layer with pressure gradients. J. Fluid Mech. 249. details? | doi? | vorticity-based U_e, δ1, θ in data/apg_bl_dns_rkein2023 (cited by the dataset) | ? |
| Orlu2013 | Örlü, R. & Schlatter, P. (2013). Comparison of experiments and simulations for zero pressure gradient turbulent boundary layers at moderate Reynolds numbers. Exp. Fluids 54, 1547. Data: KTH MTL hot-wire ZPG set, FAU experimental database | 10.1007/s00348-013-1547-x | checked, not usable (single hot wire, no −uv); data session report | ? |
| SanmiguelVila2020 | Sanmiguel Vila, C., Vinuesa, R., Discetti, S., Ianiro, A., Schlatter, P. & Örlü, R. (2020). Experimental realisation of near-equilibrium adverse-pressure-gradient turbulent boundary layers. Exp. Therm. Fluid Sci. details? Data: KTH MTL APG hot-wire set, FAU experimental database | doi? | checked, not usable (single hot wire, no −uv; Re_τ to 4705, β to 1.3); data session report | ? |
| Pozuelo2022 | Pozuelo, R., Li, Q., Schlatter, P. & Vinuesa, R. (2022). An adverse-pressure-gradient turbulent boundary layer with nearly constant β ≃ 1.4 up to Re_θ ≃ 8700. J. Fluid Mech. 939, A34 | 10.1017/jfm.2022.221; arXiv:2112.01333 | wanted: profile data (no open data link found) | ? (arXiv copy) |
| Cuvier2017 | Cuvier, C. et al. (2017). Extensive characterisation of a high Reynolds number decelerating boundary layer using advanced optical metrology (title from a search listing; venue not verified). details? | arXiv:1702.02834 | wanted: APG PIV profiles with −uv at Re_θ 10600–17700 (no open data found) | ? |
| Foucaut2025 | Foucaut, J.-M., Cuvier, C. et al. (2025). Exp. Therm. Fluid Sci. (PIV of APG effects on boundary-layer scaling and Reynolds stress; title not read). details? | 10.1016/j.expthermflusci.2025.111578; https://elib.dlr.de/215857/1/ETFS_D25_00527_Foucaut_AcceptedVersion.pdf | wanted: APG PIV data (no open data found) | ? |
| Gomit2018 | Gomit, G., de Kat, R. & Ganapathisubramani, B. (2018). Simultaneous wall-shear-stress and wide-field Particle Image Velocimetry measurements. Dataset, University of Southampton (ZPG TBL, Re_τ about 4000 per the listing). details? | 10.5258/SOTON/D0377 | wanted: eprints.soton.ac.uk refused automated access (bot check) | ? |
| Marusic2024 | Marusic, I., Abu Rowin, W., Lozier, M., Lindić, L., Zarei, A. & Deshpande, R. (2024). Turbulent/non-turbulent interface in high Reynolds number pressure gradient boundary layers. arXiv:2412.10645 | arXiv:2412.10645 | wanted: Melbourne high-Re APG PIV statistics (no data release found) | ? |
| Malkus1956 | Malkus, W. V. R. (1956). Outline of a theory of turbulent shear flow. J. Fluid Mech. 1, 521. | doi? | prior_art (stability line); abstract only | wanted |
| Ierley1988 | Ierley, G. R. & Malkus, W. V. R. (1988). Stability bounds on turbulent Poiseuille flow. J. Fluid Mech. 187, 435–449 | 10.1017/S0022112088000503 | prior_art (stability); abstract only | wanted |
| Reynolds1972 | Reynolds, W. C. & Hussain, A. K. M. F. (1972). The mechanics of an organized wave in turbulent shear flow. Part 3. J. Fluid Mech. 54, 263–288 | 10.1017/S0022112072000679 | prior_art (stability); abstract only | wanted |
| Lessen1974 | Lessen, M. & Singh, P. J. (1974). Stability of turbulent jets and wakes. Phys. Fluids 17, 1329–1330 | 10.1063/1.1694885 | prior_art (stability); not read | wanted |
| Lessen1976 | Lessen, M. & Paillet, F. L. (1976). Marginal instability of turbulent shearing layers and the break point of a jet. Phys. Fluids 19, 942 | doi? | prior_art (stability); not read | wanted |
| Lessen1978 | Lessen, M. (1978). On the power laws for turbulent jets, wakes and shearing layers and their relationship to the principle of marginal instability. J. Fluid Mech. 88, 535–540 | 10.1017/S0022112078002268 | prior_art (stability); abstract only | wanted |
| Gaster1985 | Gaster, M., Kit, E. & Wygnanski, I. (1985). Large-scale structures in a forced turbulent mixing layer. J. Fluid Mech. 150, 23–39 | 10.1017/S0022112085000027 | prior_art (stability); abstract only | wanted |
| Liou1991 | Liou, W. W. & Morris, P. J. (1991). Wave models for turbulent free shear flows. NASA conference paper N91-21086 (NTRS 19910011773) | https://ntrs.nasa.gov/citations/19910011773 | prior_art (stability); read | ? |
| DelAlamo2006b | del Álamo, J. C. & Jiménez, J. (2006). Linear energy amplification in turbulent channels. J. Fluid Mech. details? | https://oa.upm.es/88859/1/energyamplification.pdf | prior_art (stability); secondary only | ? |
| Pujals2009 | Pujals, G., García-Villalba, M., Cossu, C. & Depardon, S. (2009). A note on optimal transient growth in turbulent channel flows. Phys. Fluids 21, 015109 | https://hal-polytechnique.archives-ouvertes.fr/hal-01021124 | prior_art (stability); secondary only | ? |
| Plasting2003 | Plasting, S. C. & Kerswell, R. R. (2003). Improved upper bound on the energy dissipation rate in plane Couette flow. J. Fluid Mech. 477, 363–379 | doi? | prior_art (stability; bound 0.008553 via arXiv:2503.04005) | wanted |
| Plasting2005 | Plasting, S. C. & Kerswell, R. R. (2005). A friction factor bound for transitional pipe flow. Phys. Fluids 17, 011706 | 10.1063/1.1823438 | prior_art (stability; bound 0.27 via arXiv:2009.01322) | wanted |
| Nicodemus1998 | Nicodemus, R., Grossmann, S. & Holthaus, M. (1998). Background-flow bounds on dissipation in plane Couette flow. details? | arXiv:cond-mat/9804274 | prior_art (stability) | ? |
| Thomas2014 | Thomas, V. L., Lieu, B. K., Jovanović, M. R., Farrell, B. F., Ioannou, P. J. & Gayme, D. F. (2014). Self-sustaining turbulence in a restricted nonlinear model of plane Couette flow. Phys. Fluids. details? | arXiv:1402.5059 ; 10.1063/1.4898159 | prior_art (stability); abstract only | ? |
| Bretheim2015 | Bretheim, J. U., Meneveau, C. & Gayme, D. F. (2015). Restricted nonlinear model, band-limited, half-channel. details? | arXiv:1412.2299 | prior_art (stability); abstract only | ? |
| Farrell2023 | Farrell, B. F. & Ioannou, P. J. (2023). Statistical state dynamics-based study of the stability of the mean statistical state of wall-bounded turbulence. | arXiv:2304.05631 | prior_art (stability); partly read | ? |
| Markeviciute2022 | Markeviciute, V. K. & Kerswell, R. R. (2022). Improved assessment of the statistical stability of turbulent flows using extended Orr-Sommerfeld stability analysis. J. Fluid Mech. | arXiv:2201.01540 ; 10.1017/jfm.2022.963 | prior_art (stability); partly read | ? |
| Markeviciute2024 | Markeviciute, V. K. & Kerswell, R. R. (2024). Threshold transient growth as a criterion for turbulent mean profiles. J. Fluid Mech. 996, A32 | arXiv:2206.09681 | prior_art (stability); abstract only | ? |
| Kashyap2024 | Kashyap, P. V., Duguet, Y. & Dauchot, O. (2024). Linear stability of turbulent channel flow with one-point closure. Phys. Rev. Fluids 9, 063906 | arXiv:2406.13446 | prior_art (stability); abstract only | ? |
| Iyer2019 | Iyer, A. S., Witherden, F. D., Chernyshenko, S. I. & Vincent, P. E. (2019). Identifying eigenmodes of averaged small-amplitude perturbations to turbulent channel flow. J. Fluid Mech. | 10.1017/jfm.2019.520 | prior_art (stability); abstract only | ? |
| Barkley2006 | Barkley, D. (2006). Linear analysis of the cylinder wake mean flow. Europhys. Lett. 75, 750–756 | https://wrap.warwick.ac.uk/33184 | prior_art (stability); abstract only | ? |
| Villermaux2025 | Villermaux, E. (2025). The nonlocal nature of the Reynolds stress. C. R. Mécanique 353, 879–899 (CC BY 4.0) | 10.5802/crmeca.316 | prior_art (nonlocal line): closest published form | ? |
| Park2024 | Park, D. & Mani, A. (2024). Direct calculation of the eddy viscosity operator in turbulent channel flow at Re_τ = 180. J. Fluid Mech. 998 (article no. unverified) | arXiv:2108.10898 | prior_art (nonlocal): measured kernel | ? |
| Liu2024 | Liu, J., Schäfer, F., Bryngelson, S. H., Zaki, T. A. & Mani, A. (2024). Targeted computation of nonlocal closure operators via an adjoint-based macroscopic forcing method. Phys. Rev. Fluids 9, 094606 | arXiv:2310.08763 | prior_art (nonlocal) | ? |
| Liu2021 | Liu, J., Williams, H. & Mani, A. (2021). A systematic approach for obtaining and modeling a nonlocal eddy diffusivity. details? | arXiv:2111.03914 | prior_art (nonlocal; abstract only) | ? |
| Shirian2022 | Shirian, Y. & Mani, A. Eddy diffusivity operator in homogeneous isotropic turbulence. Phys. Rev. Fluids (2022; volume unverified) | arXiv:1905.08379 | prior_art (nonlocal): kernel form, round jet | ? |
| Hamba2005 | Hamba, F. (2005). Nonlocal analysis of the Reynolds stress in turbulent shear flow. Phys. Fluids 17, 115102 | doi? | prior_art (nonlocal); wanted, not read | wanted |
| Hamba2025 | Hamba, F. (2025). Analysis and modelling of non-local eddy diffusivity in turbulent channel flow. J. Fluid Mech. 1012, A21 | 10.1017/jfm.2025.10221 | prior_art (nonlocal) | ? |
| Kraichnan1987 | Kraichnan, R. H. (1987). Eddy viscosity and diffusivity: exact formulas and approximations. Complex Systems 1, 805–820 | https://www.complex-systems.com/abstracts/v01_i04_a14/ | prior_art (nonlocal; abstract only) | ? |
| Egolf2021 | Egolf, P. W. & Hutter, K. (2021). A constitutive equation of turbulence. Fluids 6(11), 414 | 10.3390/fluids6110414 | prior_art (nonlocal): DQTM as published | ? |
| Egolf1994 | Egolf, P. W. (1994). Difference-quotient turbulence model: a generalization of Prandtl's mixing-length theory. Phys. Rev. E 49, 1260–1268 | doi? | prior_art (nonlocal); wanted, not read | wanted |
| Epps2018 | Epps, B. P. & Cushman-Roisin, B. (2018). Turbulence modeling via the fractional Laplacian. arXiv:1803.05286 | arXiv:1803.05286 | prior_art (nonlocal; first half read) | ? |
| Song2018 | Song, F. & Karniadakis, G. E. (2018). A universal fractional model of wall-turbulence. arXiv:1808.10276 | arXiv:1808.10276 | prior_art (nonlocal; abstract only) | ? |
| Mehta2021 | Mehta, P. P. (2021). Fractional models of Reynolds-averaged Navier-Stokes equations for turbulent flows. arXiv:2105.03646 | arXiv:2105.03646 | prior_art (nonlocal) | ? |
| DiLeoni2021 | Clark Di Leoni, P., Zaki, T. A., Karniadakis, G. & Meneveau, C. (2021). Two-point stress–strain-rate correlation structure and non-local eddy viscosity in turbulent flows. J. Fluid Mech. (volume unverified) | arXiv:2006.02280 | prior_art (nonlocal; abstract only) | ? |
| Chen2005 | Chen, W. (2005). Fractional and fractal derivatives modeling of turbulence. Preprint | arXiv:nlin/0511066 | prior_art (nonlocal; abstract only) | ? |
