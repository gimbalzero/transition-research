# Transitional rough-wall data (Result 49)

Used by `validation/turbmom_transitional_roughness.py`. Each surface used in the held-out test has a
fully rough equivalent sand-grain height k_s from its own source, measured height statistics, and
Delta U+ in the transitional range.

| file | content | source (how obtained) |
|---|---|---|
| `surfaces.dat` | k_rms/k_s, Sk, ES per surface | from the sources below |
| `dns_points.dat` | Re_tau, k+, k_s+, Delta U+, U_b+ | DNS tables, see below |
| `barros2018_digitized.dat` | k_s+, Delta U+ for three surfaces | figure 3, digitised |
| `thakkar2017_17surfaces.dat` | 17 industrial surfaces at k+ = 30 (no k_s) | tables 2-3 |
| `macdonald2016_sinusoids.dat` | sinusoids, Lambda = 0.05-0.54 at k+ = 10 (k_s only for Lambda = 0.18) | table 1 |

Sources:
- **Thakkar, Busse & Sandham (2018)**, "Direct numerical simulation of turbulent channel flow over a surrogate for
  Nikuradse-type roughness", JFM 837, R1, doi:10.1017/jfm.2017.873. Open access; read from University of Glasgow
  Enlighten 152358. Table 1 gives the grit-blasted surface at k+ = 3.75-120, with k_s = 0.87 k (k = Sz,5x5).
- **Thakkar, Busse & Sandham (2017)**, "Surface correlations of hydrodynamic drag for transitionally rough
  engineering surfaces", J. Turbulence 18(2), 138-169. Read from Enlighten 130697.
  The PDF text layer has no digits, so tables 2 and 3 were read from rendered page images. Statistics of s8
  (grit-blasted) are used for the grit surface; the 17-surface table is kept but not used, because no surface has a k_s.
- **Busse, Thakkar & Sandham (2017)**, "Reynolds-number dependence of the near-wall flow over irregular rough
  surfaces", JFM 810, 196-224, doi:10.1017/jfm.2016.680. Read from Enlighten 128822. Table 1 gives the statistics,
  table 3 gives Delta U+, and the text gives k_s ~ (4/3) Sz,5x5 for graphite (grit k_s ~ Sz, refined to 0.87 Sz in 2018).
- **Yang, Stroh, Chung & Forooghi (2022)**, JFM 941 A47, arXiv:2106.08160. Table 1: G24 has Sk = 0, ES = 0.43 and
  k_rms = 0.02H with k = 0.1H. k_s = 1.05k and Delta U+ are as in `data/rough_wall/`.
- **MacDonald, Chan, Chung, Hutchins & Ooi (2016)**, "Turbulent flow over transitionally rough surfaces with
  varying roughness densities", JFM 804, 130-161, arXiv:2012.04130 (table 1). k_s = 4.1k for Lambda = 0.18 is
  from Chan et al. (2015), as quoted in this paper.
- **Barros, Schultz & Flack (2018)**, "Measurements of skin-friction of systematically generated surface roughness",
  Int. J. Heat Fluid Flow (2018), doi:10.1016/j.ijheatfluidflow.2018.04.015. Author manuscript from the OIST repository (CC BY-NC-ND).
  Table 1 gives k_rms, Sk, ES and k_s. Figure 3 (Delta U+ vs k_s+) was digitised by marker colour from the page
  rendered at 250 dpi: connected components of each marker colour, with fragments under 15 px dropped. Overlapping
  markers break into fragments, so a few points are duplicated or shifted; take about +-0.15 in Delta U+.
  Channel height H = 25 mm (the Schultz & Flack 2013 facility). This value comes from that facility's description,
  not from this paper; it is used only to convert to Re_tau for Cf.
- **Nikuradse (1933)**: the 324 rows in `data/rough_wall/`. The sand geometry was never measured. k_rms/k_s = 0.267
  (Sk = -1.98, ES = 1.33) is computed for a hexagonally close-packed monolayer of spheres of diameter k_s, with the
  height map taken as the upper envelope of the spheres and the gaps reaching the plate. This is an idealisation:
  Nikuradse's lacquer partly filled the gaps. The grit-blasted value 0.247 is run as a sensitivity check, since
  Thakkar et al. (2018) show that surface is a Nikuradse surrogate.

Not obtained (paywalled, no open copy found through OpenAlex, arXiv or the Glasgow/Southampton repositories):
- Flack & Schultz (2010) J. Fluids Eng. 132, 041203 (a fully rough review in any case).
- Flack, Schultz & Barros (2020) Flow Turb. Combust. 104, 317-329, "Skin friction measurements of systematically-varied
  roughness: probing the role of roughness amplitude and skewness". Listed as open access, but the publisher PDF link
  returned an HTML page through the proxy. This paper would add transitional series for surfaces with negative and positive skewness.
- Flack, Schultz, Barros & Kim (2016) IJHFF 61, 61-73 (grit-blasted transitional series).
- Chan, MacDonald, Chung, Hutchins & Ooi (2015) JFM 771, 743-777 (sinusoids at several k+ and slopes, with k_s).
- Jelly & Busse (2018) JFM 852, 710-724 (highly skewed surfaces), and Busse & Jelly (2023) J. Turbulence (high
  skewness and kurtosis); only a conference abstract (Enlighten 250631) was found.
- Forooghi, Stroh, Magagnato, Jakirlic & Frohnapfel (2017) J. Fluids Eng. 139, 121201 (mostly fully rough).
- The 1018-surface database of Shi et al. (2024, arXiv:2405.09256), which is at one Reynolds number and has no k_s.
- Obtained but not usable: Jelly et al. (2022) JFM 951 A1 (spanwise effective slope; Re_tau = 395 only, no k_s), and
  Aghaei Jouybari et al. (2021, arXiv:2002.01515: 45 surfaces at Re_tau = 1000, k_s given only for fully rough cases).
