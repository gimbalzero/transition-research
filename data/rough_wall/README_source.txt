ROUGH-WALL DATA (Result 39, validation/turbmom_rough_wall.py)
=============================================================

1. nikuradse_friction.dat
   Source:  J. Nikuradse (1933) "Strömungsgesetze in rauhen Rohren", VDI-Forschungsheft 361.
            English translation: "Laws of flow in rough pipes", NACA TM 1292 (1950).
            Public scan: https://ntrs.nasa.gov/citations/19930093938
            (PDF: https://ntrs.nasa.gov/api/citations/19930093938/downloads/19930093938.pdf)
   Extraction: OCR text layer of the scan (pdftotext -layout), tables 2-7, parsed by
            extract_nikuradse_tm1292.py. A row is kept only if its printed log(v*k/nu) (or
            1/sqrt(lambda) - 2 log r/k) agrees with the value recomputed from the printed log Re,
            log(100 lambda) and r/k (tolerances in the script); 324 rows kept, 29 OCR-damaged rows dropped.
   Sand: uniform sand grains glued to the pipe wall; k = grain size = k_s (Nikuradse's sand defines k_s).
   Columns: r/k [-] (507, 252, 126, 60, 30.6, 15; r = pipe radius)
            log10(Re), Re = u_b d / nu
            log10(100 lambda), lambda = (dp/dx) d / (rho u_b^2 / 2)  (Darcy friction factor)
            log10(k_s+), k_s+ = v* k / nu as printed (v* = sqrt(tau_w/rho))
            u_b/U_max as printed (nan when unreadable)
   Known caveats: OCR (rows checked as above); Nikuradse's u_b/U_max gives (U_max-u_b)/v* = 3.75,
            below modern smooth-pipe DNS (4.4-4.8), already for his hydraulically smooth rows.

1b. nikuradse_scan_quadratic.dat
   Rows of tables 3-7 with log10(v*k/nu) > 1.83, read by eye from images of the same scan (2026-12-22, once), to check
   file 1: validation/turbmom_b1d_nikuradse_scan.py lists the wrong recognised values. File 1 is unchanged.

2. yang2022_G24_profiles.dat
   Source:  J. Yang, A. Stroh, D. Chung, P. Forooghi (2022) "Direct numerical simulation-based
            characterization of pseudo-random roughness in minimal channels", J. Fluid Mech. 941, A47,
            doi:10.1017/jfm.2022.331; arXiv:2106.08160v4 (source tarball, files CSV/Reall{18,7,6,5}.csv
            = plot data of their figure "Re_expand", and tikz/KsRe.tex for Delta U+).
   Case:    irregular Gaussian-PDF roughness "G24", k/H = 0.1, k+ = 25, 50, 75, 100 at Re_tau = 250,
            500, 750, 1000; full-span (F) channel at 250/500, large-span M0 at 750/1000.
            k_s = 1.05 k (authors' fit to the fully rough asymptote), d/k = 0.92 (their table 1, Re_tau 500).
   Columns: Re_tau, k+, k_s+, Delta U+ (F/M0, relative to U+ = ln(y+)/0.4 + 5.2), (y-d)+, U+
            (double-averaged mean velocity).

Not obtained (paywalled or not public as tables; would strengthen the test if supplied):
   - Chan, MacDonald, Chung, Hutchins & Ooi (2015) JFM 771, 743-777, doi:10.1017/jfm.2015.172
     (sinusoidal-roughness pipes, Delta U+ tables).
   - MacDonald, Chung, Hutchins, Chan, Ooi & Garcia-Mayoral (2017) JFM 816, 5-42, doi:10.1017/jfm.2017.69.
   - Shockling, Allen & Smits (2006) JFM 564, 267-285, doi:10.1017/S0022112006001467 (honed Superpipe);
     Langelandsvik, Kunkel & Smits (2008) JFM 595, 323-339, doi:10.1017/S0022112007009305 (commercial steel).
   - Flack & Schultz (2010) J. Fluids Eng. 132, 041203, doi:10.1115/1.4001492.
   - Jelly & Busse (2018) JFM 852, 710-724, doi:10.1017/jfm.2018.541 (data: Univ. Glasgow Enlighten).
   - Forooghi, Stroh, Magagnato, Jakirlic & Frohnapfel (2017) J. Fluids Eng. 139, 121201, doi:10.1115/1.4037280.

1b. nikuradse_friction_v2.dat (2026-12-22) supersedes 1 for new work: the same tables read by eye from the scan
   (rows wrong or missing in 1: validation/turbmom_nikuradse_second_reading.log). Built by build_nikuradse_v2.py from
   nikuradse_scan_second_reading.dat and nikuradse_scan_second_reading_below70.dat. Same columns; misprinted rows are
   flagged in trailing comments. File 1 is kept unchanged: Results 39 and 49 and the frozen rows were made from it.
