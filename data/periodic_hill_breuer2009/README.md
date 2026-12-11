# Periodic hill at Re_H = 10,595: separation and reattachment (Breuer et al. 2009; Krank et al. DNS)

Sources:
- M. Breuer, N. Peller, Ch. Rapp & M. Manhart, "Flow over periodic hills - numerical and experimental study in a wide
  range of Reynolds numbers", Comput. Fluids 38(2), 433-457 (2009). Its LES
  values are read from the ERCOFTAC knowledge-base wiki, UFR 3-30 Evaluation page, section 1.5 "Separation and
  Reattachment Lengths" (https://kbwiki.ercoftac.org/w/index.php?title=UFR_3-30_Evaluation, read 2026-12-11).
- B. Krank, M. Kronbichler & W. A. Wall, DNS of flow over periodic hills at Re_H 5600 and 10595; reference data
  openly at mediaTUM, doi:10.14459/2018mp1415670. Values read from Table 2 of B. Krank, M. Kronbichler & W. A. Wall,
  "A multiscale approach to hybrid RANS/LES wall modeling within a high-order discontinuous Galerkin scheme using
  function enrichment", Int. J. Numer. Meth. Fluids (2018), arXiv:1705.08813 (row "KKW_DNS", ref. 31 there).
- Ch. Rapp & M. Manhart, "Flow over periodic hills: an experimental study", Exp. Fluids 51, 247-269 (2011). Not
  read; see below.
No PDF committed. No data files committed (the DNS profiles can be downloaded from mediaTUM if a solver needs them).

Flow: ERCOFTAC UFR 3-30 geometry: hills of height H, domain 9H x 3.036H x 4.5H (streamwise period x height x
span; Krank et al. sec. 5.2; the wiki uses 3.035H), streamwise periodic. Re_H = U_b H / nu with U_b the bulk velocity over the crest section
(the wiki's Test Case page defines U_b = (1/2.035H) int_H^3.035H u dy; its Description page says "taken at the
crest"; these are the same section).

Definition: x_sep, x_reat = mean zero crossings of the wall shear stress on the lower wall, measured from the hill
crest, over H (Krank et al. Table 2 caption states the zero-crossing definition; the wiki implies it).

| Source | Method | x_sep / H | x_reat / H |
|---|---|---|---|
| Krank, Kronbichler & Wall DNS (896x448x448 points) | DNS | 0.19 | **4.51** |
| Breuer et al. 2009 / ERCOFTAC wiki, LESOCC (case 9) | wall-resolved LES | **0.19** ("about 0.19") | **4.69** |
| Krank et al. hybrid wall-modelled LES, 3 grids + no-wall-model (Table 2) | WMLES (for information) | 0.19-0.32 | 3.98-4.24 |
| Rapp & Manhart experiment, Re 10,600 | PIV | not determinable reliably (wiki) | plotted only (wiki figs 4.22-4.23); no number read |

Krank et al. state the DNS is closer to the experiment than the LES. Not used: Fröhlich et al. 2005 LES values
(JFM 526, 19-66) were not read in a source this session, so they are not targets.

Spread: x_reat/H = 4.51-4.69 between the two resolved simulations (4%); x_sep/H = 0.19 in both, while
under-resolved simulations scatter to 0.32, so x_sep is very sensitive to near-wall resolution.

Consequence for scoring: proposed bands x_reat/H = 4.4-4.8 (DNS-LES range widened by about 2%) and x_sep/H =
0.14-0.26 (+-0.05H around the agreed 0.19; separation from a curved crest is a weak, resolution-sensitive point).
Periodic boundary conditions remove the inflow-profile ambiguity of the other cases; standard RANS models are
reported to miss the crest separation (Krank et al. citing Jakirlić & Maduta 2015).
