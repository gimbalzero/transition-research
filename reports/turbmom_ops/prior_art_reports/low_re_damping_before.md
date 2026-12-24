# Prior art, stage BEFORE: damping on the eddy Reynolds number (version 2, low-Reynolds damping), 2026-12-22

**Prior art, BEFORE: damping on l0·√τ/ν**

I had no shell, so I read working-tree files; commit 1169670 is not verified. I opened no run, scores or injection/suction files. Kays 1971 is an external transpiration report, so I saw its blowing/suction text.

**1. Already known? Yes, in another form.**
- **Kays 1971** (pp. read: 12–36). Eq. 19 defines Re_t = l_t·√τ_t/ν, with l_t the mixing length k·y. A+ is read as a critical value of it. Eq. 20: D = 1 − exp(−y+·√(τ/τ_w)/A+). It notes that a falling stress can keep D small everywhere (laminarisation). It reports Andersen's critical Re_t ≈ 33 at y+ = 2B+, where B+ belongs to a linear damping function.
- **Mellor; Herring & Mellor 1968** (excerpt). ν_e/ν = 1 + χ⁴/(χ³+6.9³), χ = κy√τ/ν, κ = 0.41. Same argument, different function; 6.9 was fitted to Laufer's sublayer data.
- **Galbraith, Sjolander & Head 1977** (only via Griffin & Fu 2020, appendices). l = κy·D·√(τ/τ_w), with van Driest's D still in y+.
- **Difference here.** Your l0 carries τ̂^p (and (r/r_w)^q). On the plane-wall branch the argument is d+·τ̂^(p+½) = d+·τ̂^1.139, so it is your D with s changed from 0.5 to 1.139. I found no published exponent like that. For τ̂ > 1, the min(τ̂^p,1) cap brings s back to ½.

**2. A+ against p+** (channel p+ = −1/Re_τ)

| Source | Form | A+ at Re_τ 100 / 180 / 395 |
|---|---|---|
| Cebeci, as quoted by Baldwin & Rose (NASA, eq. 9) | 26(1+11.8p+)^(−½), local τ in p+ | 27.7 / 26.9 / 26.4 |
| Kays 1971, eq. 21, with local-stress D | A0/(5.15·5.86·p+ + 1) at no transpiration, ±10% | A0 × 1.43 / 1.20 / 1.08 |

Kays's data are accelerating boundary layers, with k = 0.44. A0 comes from a figure I did not read.

My arithmetic, wall-stress A+ equivalent at y+ = 25.2:

| | Re_τ 100 | 180 | 395 |
|---|---|---|---|
| Idea | 35 | 30 | 27 |
| Current s = ½ | 29 | 27 | 26 |

Also mine: at Re_τ 100 the idea's D never exceeds about 0.6 anywhere in the channel (about 0.8 at 180). So it is not only a near-wall change.

**3. Damping or outer length?** I found no primary study that separates them in channels at Re_τ 100–200.
- **Damping (secondhand).** Citing papers say Huffman & Bradshaw 1972 found κ = 0.41 holding, with A+ rising at low Re and tied to the stress gradient.
- **Damping (preprint).** Freitag 2026, unreviewed, fits A+ ≈ 32 at Re_τ 178 and 27.2 from 395. Its outer form and offsets are fitted jointly, so this does not isolate damping.
- **Regression.** Griffin & Fu 2020: A+ = 45.2 − 11.8H − 0.993 ln Re_τ, for their own damping form.
- **Outer length.** Kays eq. 25: λ = 0.25 Re_M^(−1/8) below Re_M 6000, so it is longer at low Re. This is for boundary layers, and a longer length would not by itself reduce friction.

**Criticisms.** Griffin & Fu say Galbraith's stress factor moves the adverse-gradient intercept the wrong way. They also say van Driest inside Prandtl's form has the wrong near-wall power. Kays says local stress alone gives the right trends but too weak an effect.

**4. Untried (medium-low confidence).** The exponent p+½ with A frozen, scored across channel, pipe, annulus and Couette. Not read: Huffman & Bradshaw, Launder & Jones 1969 (sink flow, JFM 38, 817), Launder & Priddin 1973, Granville 1989, Cebeci & Smith 1974, Patel & Head 1969. From memory, unverified: one-equation models damp on √k·y/ν (Wolfshtein 1969).

**Sources**
- Kays 1971, Stanford HMT-14, part read: https://ntrs.nasa.gov/citations/19710026871
- Herring & Mellor 1968, NASA CR (number unverified), part read: https://ntrs.nasa.gov/citations/19680025624
- Baldwin & Rose, NASA (year and title not checked), 5 pages: https://ntrs.nasa.gov/citations/19760002932
- Griffin & Fu 2020, arXiv, read in full: https://arxiv.org/abs/2010.04097
- Freitag 2026, Research Square, read in full: https://doi.org/10.21203/rs.3.rs-10727561/v1
- Huffman & Bradshaw 1972, JFM 53, 45, cited only
- Galbraith et al. 1977, Aero. Q. 28, 97, cited only: https://doi.org/10.1017/S0001925900007952

**Papers to register** (adapt to the table)
- Kays1971 | Heat transfer to the transpired turbulent boundary layer, HMT-14 | NTRS 19710026871 | eqs 19–21 | part read
- HerringMellor1968 | NTRS 19680025624 | effective viscosity on κy√τ/ν | part read
- BaldwinRose | NTRS 19760002932 | Cebeci A+(p+) | part read
- GriffinFu2020 | arXiv:2010.04097 | A+ regression, Galbraith form | read
- Freitag2026 | doi 10.21203/rs.3.rs-10727561/v1 | A+(Re_τ), unreviewed | read
- Huffman1972 (existing row): add JFM 53, 45–60; unread

NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 2
nearest: Kays 1971 (HMT-14), eqs 19–20: A+ as a critical mixing-length Reynolds number, local stress in van Driest damping
difference: the length inside the Reynolds number carries τ̂^p (effective exponent p+½, not ½); that specific combination was not found, nearest work not excluded
would_change: a published D using a stress-reduced length or y+·τ/τ_w would confirm N1 or move it to N0; if the caller counts only the exponent p+½ as the claim, it is at most N2

**Follow-up (BEFORE): one stress taken at the viscous-layer edge**

**1. Who has done it**
- **Cebeci 1970**, as reported in NASA CR-1893 (Anderson & Lewis 1971, pp. 17–21).
  - Earlier form: A+ = 26(1−P+y+)^(−½), with local stress and P+ = −(dp/dx)ν/(ρu_τ³).
  - Cebeci then replaced y+ by 11.8, "an experimentally determined value for the laminar sublayer thickness": A+ = 26(1−11.8P+)^(−½).
  - Only the damping changes. The length keeps κ = 0.4 and no stress factor.
  - A channel has P+ = 1/Re_τ, so this is the Cebeci row in my earlier table.
- **Known failure.** The square root turns negative for P+ > 1/11.8 (strong acceleration), and no remedy was given. The earlier local form had the same problem, patched with absolute values.
- **Tests at low Re.** None found. The 1970 paper concerns porous walls with pressure gradient; I did not read it.
- **Related.** Kays 1971 reports Andersen's critical l√τ/ν ≈ 33, evaluated at y+ = 2B+.
- **Unverified (memory).** Johnson & King damp with max(u_τ, u_m), the maximum-stress velocity. Griffin & Fu confirm only that the model uses √(peak stress) as a velocity scale.
- **Not found.** An implicit height where the damping exponent equals 1, or that stress also setting the length below.

**Your form in a channel (my arithmetic).** Solve y+(1−y+/Re_τ)^1.139 = 25.2.

| Re_τ | 120 | 180 | 395 |
|---|---|---|---|
| y_e+ (effective A+) | 40 | 31 | 27 |

Below Re_τ ≈ 110 there is **no solution**, so the rule needs a stated behaviour there.

**2. Common stress against local stress.** I found no published collapse in channels, pipes or accelerating layers showing that the buffer layer follows one stress taken at a height. This was a short search.
- A+(p+) correlations fit one wall or sublayer-edge quantity, but that does not test the two against each other.
- Kays says local-stress damping gets the trends but too weak an effect. This does not show that a common stress does better.

**Sources (additions; the earlier list stands)**

| Source | Read | Link |
|---|---|---|
| Anderson & Lewis 1971, NASA CR-1893 | part | https://ntrs.nasa.gov/citations/19720003639 |
| Cebeci 1970, AIAA J. 8, 2152 | cited only | none |
| Cebeci 1969, report version (DAC 70014) | not read (server refused, 403) | https://apps.dtic.mil/sti/pdfs/AD0710435.pdf |

**Register:** AndersonLewis1971 | NASA CR-1893 | NTRS 19720003639 | Cebeci A+ with y+ = 11.8, eqs 57–63 | part read. Cebeci1970 (porous wall) | AIAA J. 8, 2152 | wanted. The page numbers come from a search summary.

NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 2
nearest: Cebeci 1970 (via NASA CR-1893, 1971): damping stress evaluated at one height, y+ = 11.8
difference: implicit height (damping exponent = 1) instead of 11.8, and the same stress also sets τ̂^p in the length below; that extension not found (N2 for this part), nearest work not excluded
would_change: a published damping or length using the stress at a self-consistent sublayer edge would confirm N1 or give N0; if the implicit height plus the length is judged the central claim, N2


*Coordinator's note: the channel table above uses the exponent p + 1/2. The form asked about puts its edge at y+ sqrt(tau) = A, exponent 1/2; there the limit is near Re_tau 65, not 110.*


**BEFORE: the buffer-layer misfit of van Driest damping**

**Correction to my last report.** Nickels 2004 (seen only as summarised by Zarei et al. 2026) takes the velocity scale at an implicit sublayer edge. It uses z_c·√(τ(z_c)/ρ)/ν = R_c ≈ 12, hence p+·z_c+³ + z_c+² = R_c², and scales the inner profile by z_c. So the implicit height is **published**. Your version differs by using damping with exponent 1, A, and τ̂^p.

**1. Known? Yes, as the buffer-layer overshoot.**
- Zarei et al.: "a velocity overshoot relative to the overlap-region scaling… observed in both experimental and numerical studies (Monkewitz et al. 2007)".
- Their term, added to Musker after Monkewitz 2007 and Chauhan 2009: f·exp(−ln²(y+/38)/0.835), with f ≈ 0.2 (zero pressure gradient), over y+ 9–150.
- Bi 2026: in channel DNS at Re_τ 1k–16k, the indicator function has a minimum at y+ ≈ 70, independent of Re.
- Your 4% and 15% against van Driest: not found.

**2. Published forms**

| Form | Constants; fitted to | −uv near wall | Bump? |
|---|---|---|---|
| Musker + Gaussian (Chauhan, Monkewitz) | κ 0.384, a −10.31, plus 3 for the bump; boundary layers | y³ (memory) | yes |
| She et al. 2017 (SED), mixing length | κ 0.45, y+ 9.7 and 41, sharpness 4, outer terms; fit data not checked | y³ | Bi: sublayer and buffer captured well; mesolayer missed |
| Cantwell 2019, damped mixing length | k 0.409, a 20.1, m 1.62 (inner); Superpipe | y^5.2 (my arithmetic) | not checked |
| Reichardt 1951 | κ 0.4, 7.8, 11, 0.33; pipe data | y³ | not checked |
| Spalding 1961 | κ 0.4, 0.1108 | y⁴ (my arithmetic) | not checked |

I tested none against your numbers.

**3. Derived shape?** Only SED claims one, from Lie-group dilation symmetry. Its layer thicknesses and κ are still set from data. Bi calls the crossover ansatz "more a mathematical convenience than a physical assumption". Criticisms: high κ, and it underpredicts length in the log and bulk regions. I found no attached-eddy or viscous-diffusion derivation of the bump (short search).

**4. Low Re**
- **Channel** (Tsukahara et al., Re_τ 64–180): no evident log region at ≤110, and strong Re dependence above y+ ≈ 10 in wall units.
- **Pipe** (El Khoury et al., Re_τ 181): U+ departs substantially from the log law above y+ 30, more than in channels or boundary layers.
- Neither separates a bump from the wake.
- Cantwell's low-Re pipe fits need different constants (k ≈ 0.455, a ≈ 25.7, m ≈ 1.25).

**papers.md rows** (also the source table; check for duplicates)

| Key | Full citation | Link | Status |
|---|---|---|---|
| Zarei2026 | Zarei, Lozier, Deshpande, Marusic. High-Reynolds-number turbulent boundary layers under adverse pressure gradients. Part 2. A composite mean velocity profile | arxiv.org/abs/2603.23912 | part read |
| Nickels2004 | Nickels. Inner scaling for wall-bounded flows subject to large pressure gradients. JFM 521, 217 | — | cited only |
| Bi2026 | Bi. A mixing-length perspective on the logarithmic law of mean velocity in canonical wall-bounded turbulence | arxiv.org/abs/2612.06983 | part read |
| Cantwell2019 | Cantwell. A universal velocity profile for smooth wall pipe flow. JFM 878, 834 | doi.org/10.1017/jfm.2019.669 | part read |
| She2017 | She, Chen, Hussain. Quantifying wall turbulence via a symmetry approach: a Lie group theory. JFM 827, 322 | doi.org/10.1017/jfm.2017.464 | cited only |
| ElKhoury2013 | El Khoury et al. Direct numerical simulation of turbulent pipe flow at moderately high Reynolds numbers. Flow Turbul. Combust. 91, 475 | mech.kth.se/~geert/papers/FTC_pipe.pdf | part read |
| Tsukahara2014 | Tsukahara, Seki, Kawamura, Tochio. DNS of turbulent channel flow at very low Reynolds numbers | arxiv.org/abs/1406.0248 | part read |
| KumarMahesh2021 | Kumar, Mahesh. A method to determine wall shear stress from mean profiles in turbulent boundary layers (source of the Musker, Spalding, Reichardt formulas) | arxiv.org/abs/2106.03981 | part read |
| Kays1971 | Kays. Heat transfer to the transpired turbulent boundary layer | NTRS 19710026871 | part read |
| HerringMellor1968 | Herring, Mellor. A method of calculating compressible turbulent boundary layers. NASA CR-1144 | NTRS 19680025624 | part read |
| AndersonLewis1971 | Anderson, Lewis. Laminar or turbulent boundary-layer flows of perfect gases or reacting gas mixtures in chemical equilibrium. NASA CR-1893 | NTRS 19720003639 | part read |
| BaldwinRose | Baldwin, Rose. Calculation of shock-separated turbulent boundary layers | NTRS 19760002932 | part read |
| GriffinFu2020 | Griffin, Fu. A new ODE-based turbulence wall model accounting for pressure gradient and Reynolds number effects | arxiv.org/abs/2010.04097 | read |
| Freitag2026 | Freitag. A unified algebraic turbulence closure for channel, pipe and boundary-layer flows (unreviewed) | doi.org/10.21203/rs.3.rs-10727561/v1 | read |

NOVELTY (this finding)
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 2
nearest: Monkewitz et al. 2007 and Chauhan et al. 2009, buffer-layer overshoot term on Musker
difference: stated as a mixing-length error of van Driest damping with its size at y+ 20 and 40–80; those numbers not found
would_change: a published van Driest mixing-length residual against DNS with these values would give N0

For the previous item (one stress at the viscous edge) the rating stays N1, but its difference line should read: "Nickels 2004 already uses the stress at an implicit sublayer edge; yours uses damping exponent 1 with A, and τ̂^p in the length".



---

PRIOR-ART REPORT  stage=BEFORE  item=plane Couette data at Re_tau 100 to 150

h = half-gap. "Opened" = header read by web fetch; nothing was saved to the repository.

**1. Avsarkisov, Hoyas, Oberlack et al. 2014** (best). Box 20πh x 6πh. U+, u'v'+, y+ and dU+/dy+ columns, so total stress follows. No licence stated; citation asked; files corrected in 2015. Base: https://www.fdy.tu-darmstadt.de/media/fachgebiet_fdy/dns_daten/
- `Couette_Retau125_data.txt`: opened
- `Couette_Retau180_data.txt`: opened
- `Couette_Retau250_data.txt`: listed, not opened

**2. Lee & Moser 2018**, Re_tau 93 and 220; cite the paper. **Not opened**: https://turbulence.oden.utexas.edu/couette2018/ returned 503, the Houston mirror 404, and turbulence.lab.ua.edu did not resolve (it would need allowing in the network settings). Likely file, pattern inferred from the held R0500: `data/LM_Couette_R0093_100PI_mean_prof.txt` (also R0220); box unverified.

**Kawamura** (terms not readable), base https://www.rs.tus.ac.jp/~t2lab/db/cou/text/
- `Cou8600_C_ver2.dat`: opened, Re_tau 126, box 44.8 x 12.8 in full gaps
- `Cou12800_A.dat`: opened, Re_tau 181, box only 3.2 x 1.6 full gaps

**Pirozzoli**: 171 upward only; CC BY 4.0.

**Held**: Pirozzoli 171, 260, 507, 986 and Hoyas-Oberlack (about 1000, 2000) in `data/couette_dns/`; Lee-Moser 500 in `data/couette_dns_lee_moser2018/`. Nothing at 90-150.

**Benchmark rows** (F2, C_f): `couette.Cf` at Re170, 258, 509, 989, 1033, 1975. So Darmstadt 180/250 sit close to rows Re170/258.

Not checked: Komminaho, Bech, Hu, Andreolli, Orlandi 2015.

