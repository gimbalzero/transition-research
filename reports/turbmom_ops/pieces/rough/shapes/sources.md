# What the sources say about the shapes, and nothing else

Cut out by Flora, 2026-12-25, for whoever writes the shape files. **No friction, velocity, roughness function, k_s or displacement is on this page.** The papers mix both, so the writer of the shape files uses this page and not the papers. If a fact is missing, ask; I look it up.
Lengths of the channels in half heights unless stated. Short quotes in quotation marks; the rest is paraphrase.

## 1. Sand in pipes: Nikuradse 1933, NACA TM 1292 (English translation, public)
| What | Where | Words |
|---|---|---|
| Pipe | p. 6 | "drawn brass pipes of circular section"; diameters "determined from the weight of the water which could be contained in the pipe with closed ends and from the length of the pipe" |
| Sieving | p. 6 | "Ordinary building sand was sifted"; for 0.8 mm, sieves with 0.82 and 0.78 mm openings |
| Size | p. 6 | "actual measurements of the diameter of several hundred grains", spread on a flat plate and measured with a Zeiss thickness gauge, accuracy 0.001 mm; "the arithmetical average was found to be 0.8 millimeter" |
| Coating | pp. 6-7 | pipe filled with "a very thin Japanese lacquer and then emptied"; after about 30 minutes filled with sand, which "was then allowed to flow out at the bottom"; dried two to three weeks; "refilled with lacquer and again emptied"; dried three to four weeks |
| Then | p. 7 | about 10 cm cut off at each end; **"After the treatment just described the pipes were ready to be measured."** Whether the water weighing of p. 6 is meant isn't said |
| Voids | p. 7 | "Figure 4 shows that voids exist between the grains." Figure 4 (p. 47) is a photograph of 0.8 mm grains |
| Projection | p. 7 | "The hydrodynamically effective amount of projection k is equal to the grain size." On a flat plate treated the same way "for a definite degree of thinness of the lacquer, this average projection agreed with the original measurements of the grains" |
| Lacquer | section I.4 | "a direct coating on the wall and also a covering on the grains no thicker than the penetration of these grains into the lacquer coating of the wall. The original form and size of the grains remained unchanged"; "the distribution of the sand grains on the wall surfaces" had to stay unchanged in the tests |

**Not stated anywhere found:** grains per area, grain shape in numbers, depth of embedding, lacquer thickness, to which plane r is counted.

## 2. G24: Yang, Stroh, Chung & Forooghi 2022, JFM 941 A47, arXiv:2106.08160
- H is "the distance between the deepest trough in the roughness and the centre-plane". Mean height above the deepest trough k_md = 0.061 H. The wall stress is counted at the mean height: tau_w = -P_x (H - k_md), Re_tau = u_tau (H - k_md)/nu.
- Gaussian height distribution, skewness 0; k = k99 = 0.1 H (99% interval of the distribution); k_rms = 0.0200 H; mean absolute height 0.016 H; heights beyond 1.2 times the 99% interval are left out; effective slope 0.43.
- Spectrum: E_k(q) = C0 (|q|/q0)^p, q = (q_x, q_z) the wave vector, p = -2, isotropic; longest wavelength 0.8 H, shortest 0.08 H. Nothing outside.
- Made by the method of Perez-Rafols & Almqvist (2019): start with the right distribution, set the Fourier amplitudes to the spectrum keeping the phases, restore the distribution by rank order, repeat until both hold "within a predetermined error". Grid about 8 points per shortest wavelength.
- Both walls rough. Plan size 8 H x 4 H in the largest runs; 4 H x 2 H at Re_tau 750. Map and seed not published.

## 3. Barros, Schultz & Flack 2018, IJHFF 71, open manuscript (OIST)
- "a circular Fast Fourier Transform (FFT) with a random set of independent phase angles, distributed between 0 and 2 pi, with a power-law slope transfer function, H = kappa^P". Also: "obeys the imposed power-law slope power spectrum (E(kappa) ~ kappa^P)". **The two differ by a factor 2 in the exponent if the filter acts on amplitudes.**
- Gaussian heights, amplitude held constant between surfaces.

| Row | P | k_a (µm) | k_rms (µm) | peak to trough k_t (µm) | Sk | Ku | ES |
|---|---|---|---|---|---|---|---|
| p05 | -0.5 | 21.0 | 25.9 | 73.3 | 0.11 | 2.9 | 0.14 |
| p15 | -1.5 | 24.3 | 40.4 | 104.2 | -0.03 | 2.9 | 0.09 |

- Statistics from ten line scans per surface, on scans of 50 x 15 mm, 3.4 µm lateral.
- Printed tiles of about 108 x 108 mm "with a spatial resolution of 40 µm"; printer 34 µm lateral, 16 µm vertical; four tiles with different phases in a 2 x 2 panel; moulded in silicone, cast in epoxy; 20 casts per surface.
- Test section 25 mm high, 200 mm wide, 3.1 m long; the rough plates form the top and the bottom wall over the last 1.5 m or so. Cut-offs, grid and seeds not stated.

## 4. Graphite and grit: Busse, Thakkar & Sandham 2017, JFM 810; Thakkar et al. 2018, JFM 837 R1
- **Maps:** `data/rough_surfaces_busse2017/` (see its README; don't open the deposit). Scans, low-pass filtered with a circular cut-off k_c = 24/l_x, periodic.
- Datum: the mean height of each rough wall is set to zero, "giving a mean channel half-height of delta". Both walls rough.
- 2017 table 1, both surfaces: mean peak-to-valley height S_z,5x5 = 0.167 (1/6). Effective slopes 0.28/0.28 (graphite), 0.23/0.22 (grit).
- 2018: the grit surface is a scan of a standard comparator sample, called s8. For k+ of 30 and more k/delta = 1/6 and the plan size is 5.63 along the flow. Below, the k+ = 30 surface is shrunk: **k+ = 15 is half size in all directions with 2 x 2 tiles at Re_tau 180, so k/delta = 1/12.** The datum is the mean height again.
- Whether the 2017 and the 2018 grit maps are the same is not stated in what I read; name, k/delta and plan size agree.

## 5. For the record
While cutting this out I saw further results of these flows: a G24 roughness function at another Reynolds number, Barros's k_s, and lines on the k_s of graphite and grit. I had seen the five pipe values and the two G24 centres before. So I fix no choice in the shape files.

## 6. Answers to Linnea's questions (2026-12-25)
1. **Barros p15, k_a 24.3 with k_rms 40.4:** the open manuscript prints exactly these, checked on the page image. The ratio 0.60 can't belong to a near-Gaussian surface (0.80), so one of the numbers is wrong *in the source*, or they weren't taken from the same data. k_t / k_rms = 2.6 there and 2.8 for p05. The journal's
   version wasn't seen. Don't correct it: list both readings (k_rms 40.4, or about 30.4 from k_a) and say which other printed numbers each one fits.
2. **Sand, figure 4:** [tm1292_figure4.jpg](tm1292_figure4.jpg), crop of p. 47, public NACA report. Caption: "Microphotograph of sand grains which produce uniform roughness. (Magnified about 20 times.)" Our scan's scale isn't the print's, so use the grain size (0.8 mm, p. 6) for scale. **The caption doesn't say that the grains lie on a wall**, though p. 7
   uses the figure to say that voids exist. Some grains seem to lie on others or out of focus.
3. **G24, k+:** you are right. The paper writes "at fixed k/H = 0.1, leading to k+ = 25, 50, 75, and 100" for Re_tau = 250, 500, 750, 1000, that is k+ = 0.1 Re_tau, while its own Re_tau uses H - k_md = 0.939 H. With its definitions k+ is 79.9 at 750. I take the printed k+ as nominal labels; the paper doesn't comment on it. The shape is fixed by k/H = 0.1,
   and the row by Re_tau. I tell the coordinator; no row is changed.
4. **Barros, spectrum:** no measured spectrum, correlation length or cut-off found. Whether E(kappa) is per ring, wave vector or line isn't stated. But the paper's table 2 gives the statistics **after a high-pass filter of 1 mm** (filter shape not stated in what I read), geometry only:

   | Row | k_a (µm) | k_rms (µm) | k_t (µm) | Sk | Ku | ES |
   |---|---|---|---|---|---|---|
   | p05 | 9.6 | 12.1 | 37.5 | 0.16 | 3.1 | 0.13 |
   | p15 | 5.5 | 7.0 | 23.9 | 0.04 | 3.2 | 0.08 |

   *The 1 mm was chosen in the paper by a comparison with drag; the statistics at 1 mm are not. Use them only as a measurement of how much height lies below 1 mm, never as a reason to filter the surface.* Scans had tilt and curvature removed; the ten lines run along the flow, 1 mm apart. Printed and designed k_rms differ by up to 10 to 15 µm.
5. **Upper wall.** Busse et al. 2017: the same surface, shifted by half the domain length and half the width. Thakkar et al. 2017 (which describes the method of 2018): a mirror image of the lower wall, shifted the same way. Yang et al.: both walls rough; how the two relate isn't stated in what I read.

## 7. Further facts, after reading Linnea's first files (81d51f55)
1. **Sand, the listed diameters.** Table 1 of TM 1292, "dimensions of test pipes", gives inside diameters 25, 50 and 100 mm. The headings of the later tables give k, d and log r/k for each pipe. Headings only, from the scan's text layer:

   | k (mm) | d (mm) | log r/k as printed | r/k as printed | d / 2k |
   |---|---|---|---|---|
   | 0.1 | 99.4 | 2.705 | 507 | 497 |
   | 0.1 | 49.4 | 2.401 | 252 | 247 |
   | 0.2 | 99.4 | 2.401 | 252 | 248.5 |
   | 0.1 | 24.74 | 2.10 | 126 | 123.7 |
   | 0.4 | 99.2 | 2.10 | 126 | 124 |
   | 0.2 | 24.34 | 1.78 | 60.3 | 60.9 |
   | 0.8 | 98 | 1.78 | 60.3 | 61.3 |
   | 0.4 | 24.34 | 1.486 | 30.6 | 30.4 |
   | 0.8 | 48.7 | 1.486 | 30.6 | 30.4 |
   | 0.8 | 24.12 | 1.176 | 15.0 | 15.1 |
   | 1.6 | 46.2 | 1.176 | 15.0 | 14.4 |

   The 49.4 is printed 4.94 cm. What the paper says about why d varies: nothing found. How this bears on "weighed before or after coating" is for you to judge; the first nominal ("bare brass wall") was chosen without it.
2. **G24 at Re_tau 1000:** plan 3.0 H x 1.0 H, 720 x 240 points; at 750: 4.0 H x 2.0 H, 640 x 320 points. So their grids are 0.0042 H and 0.0063 H, finer than 0.01 H.
   Their definitions: ES = mean |dk/dx| over the surface; k_a, k_rms and Sk about the mean height; k_md from the deepest trough. The spectrum's cut is drawn as high-pass at q0 and low-pass at q1 of the size |q|; a square cut isn't mentioned.
3. **Barros, k_t:** the paper only calls it "peak-to-trough height"; statistics come from ten line scans per surface.
