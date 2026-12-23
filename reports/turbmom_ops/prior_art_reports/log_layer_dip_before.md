**Prior art, stage BEFORE: excess dissipation and long mixing length at y+ 60 to 100**

I have no shell, so I could not run `git show 2a2b27d:.../f_omega_result.md`, and the file is not in wt_launch. I rated the finding as you stated it and opened no other agent's copy.

**1. Is it known? Yes, all of it on the data side.**
- The closest source is Schlatter, Yao, Massaro, Hussain and Örlü, arXiv:2612.35970 (21 Dec 2026, preprint, read in full; supplement not seen).
  - The indicator β = y+ dU+/dy+ has a "dip", β ≈ 2.30 at y+ ≈ 70, in channel, pipe, Couette and zero-pressure-gradient layer.
  - It sits at a fixed y+, independent of pressure gradient. Couette gives 2.31.
  - P/ε has a minimum of 0.88 to 0.91 near y+ 60 (0.884 at Re_τ 1000, 0.905 at 7987).
  - Energy from the buffer layer is carried outward and dissipated in excess between y+ ≈ 37 and 140.
  - Their eddy viscosity exceeds κy by up to about 4% (κ 0.406). Your 9% depends on κ and on how the length is defined.
  - Experiments show it too: Superpipe 2.31 to 2.33, boundary layer 2.31 to 2.32.
  - Caveats they state: the budgets "do not fix the direction of cause"; Pirozzoli 2021 pipe data give a dip 0.12 higher and are excluded.
- Lee & Moser 2015 (pp. 5-14 read) already show the P/ε minimum near y+ 60, with no sign that it shrinks with Re_τ. Their figure has β's minimum near 70. They do not name transport as the cause.
- Names used: "dip"; "overshoot" of the velocity (Luchini 2018, near y+ 40); "late start" (Monkewitz 2021); "sublinear layer" within the "mesolayer" (Bi, arXiv:2612.06983, first part read by summary).
- "Mesolayer" also means other things (Long & Chen 1981; Wosnik, Castillo & George 2000, about 30 < y+ < 300; Afzal's stress-peak scale). These come from snippets or citations.
- A log-normal "bump" near y+ 30 in the Chauhan-Monkewitz-Nagib 2009 composite profile is **unverified** (memory).

**2. Models**
- I found no published statement that S-A, k-ω, SST, Launder-Sharma or SSG/LRR miss the dip, and no model comparison on β at this depth. Schlatter discusses only wall functions and LES wall models that assume P = ε.
- That standard k-ε and k-ω log layers have constant k, hence zero diffusion and P = ε, is textbook (**unverified** here).
- Spalart's 2019 seminar (pp. 1-20 read) lists the elusive log layer and "structural conflicts" of RANS. It says two-equation and stress models give flat stresses at high Re. It does not discuss the dip.
- Townsend 1961 (mixing length corrected for energy diffusion) is the classical transport argument. Its content here is **unverified** (memory; registered as abstract only).
- Transport changes: pressure transport added to the k equation in a NASA Lewis k-ε (NTRS 19920014106, pp. 94-104 read; C0 = 0.01). It aimed at the near-wall region, was tested at Re_τ 180, and says nothing on the dip.
- I found no report that any of these gets the dip: Hanjalić-Launder, Rodi-Mansour, Nagano-Tagawa, v2-f, elliptic blending, k-kL, or machine-learned corrections. Most were not opened, so this is not an exclusion.
- arXiv:2612.09393 (elliptic blending, first 100k characters by summary) does not mention it.
- The one form found that reproduces the dip is Schlatter's **algebraic fit**, not a transport closure:
  - ν_t+ = κy+ D (1 + b1 Λ1 - b2 Λ2), with D = [1 - exp(-(y+/A)^p)]^(2/p) and Λi = exp[-ln²(y+/yi)/(2σi²)].
  - κ 0.406, A 15.12, p 0.822, b1 0.157, y1 47.1, σ1 0.52, b2 0.057, y2 479, σ2 0.76.
  - It is fitted to these flows. The log-normal form is their stated empirical choice.

**3. Budgets** (I did not open any data file)

| Source | Flow, Re_τ | P/ε near the dip | Availability |
|---|---|---|---|
| Lee & Moser 2015 | channel 1000-5200 | min 0.884 at 1000 (Schlatter); closes to 0.1% | turbulence.oden.utexas.edu/channel2015/ (503 today); in repo |
| Lee & Moser 2018 | Couette 500 | 0.88-0.91 range | UT Austin (not checked) |
| Yamamoto/Kaneda | channel 3996-15995 | 0.905 at 7987; closes to 0.5% | URL not found |
| Yao et al. 2023 | pipe 1000-5200 | 0.88-0.91 range; closes to 4-5% only | arXiv:2207.06289; data URL not checked |
| Hoyas & Jiménez 2008 | channel 180-2000, 4200 | not read | torroja.dmt.upm.es/ftp/channels/data/statistics/ (listing seen by search) |

All reach P = ε near y+ 136 at high Re (Schlatter). He does not tabulate the full range y+ 50 to 200.

**4. Untried or unexplained, on the record found**
- No transport-equation closure shown to produce the dip.
- No published test of RANS models against it (not excluded).
- Direction of cause is open. Monkewitz 2026 calls the origin unknown (as quoted by Schlatter).
- Schlatter leaves open why β's hump still moves with Re_τ, and asks for budgets above Re_τ 10^4.

**Rating**

```
NOVELTY
stage: before
rating: N0
confidence: high
depth: shallow
read_in_full: 1
nearest: Schlatter, Yao, Massaro, Hussain & Orlu, arXiv:2612.35970 (2026): dip at y+ 70, P/eps about 0.90, fed by transport from the buffer layer
difference: none for the data statement (dissipation excess, energy imported, long length, minimum near y+ 70)
would_change: nothing plausible for the data statement; for the model part, a paper comparing RANS or stress models on the indicator function would move it from N2 to N1 or N0
```

The rating covers the physics statement. "Six standard models all miss it" is separate: **N2, nearest work not excluded**. If `f_omega_result.md` makes the model statement its central claim, use N2.

**Register lines for papers.md**

Already there, so not repeated: Lee2015, Luchini2018, Townsend1961JFM, Bi2026b (2612.06983), Yin2026 (2612.09393).

```
| Schlatter2026dip | Schlatter, P., Yao, J., Massaro, D., Hussain, F. & Örlü, R. (2026). The dip and the hump of the log-law indicator function: a universal inner structure of wall turbulence. arXiv:2612.35970 (preprint) | https://arxiv.org/abs/2612.35970 | prior_art (log-layer dip before): read in full, supplement not seen | open |
| Spalart2019AMS | Spalart, P. R. (2019). How does knowledge from DNS enter RANS models? NASA Ames AMS seminar, slides | https://www.nas.nasa.gov/assets/nas/pdf/ams/2019/AMS_20190912_Spalart_part1.pdf | prior_art (log-layer dip before): pp. 1-20 read | open |
| NTRS19920014106 | NASA Lewis CMOTT compilation (authors and title of the k-epsilon paper on p. 94 not checked) | https://ntrs.nasa.gov/citations/19920014106 | prior_art (log-layer dip before): pp. 94-104 read | open |
| Wosnik2000 | Wosnik, M., Castillo, L. & George, W. K. (2000). A theory for turbulent pipe and channel flows. J. Fluid Mech. 421, 115-145 | https://doi.org/10.1017/S0022112000001385 (DOI from memory, unverified) | prior_art (log-layer dip before): snippet only | wanted |
| Monkewitz2021 | Monkewitz, P. A. (2021). The late start of the mean velocity overlap log law at y+ = O(10^3). J. Fluid Mech. 910, A45 | doi? | prior_art (log-layer dip before): via Schlatter 2026; not read | wanted |
```

**Sources**
- Schlatter et al. 2026: https://arxiv.org/abs/2612.35970
- Lee & Moser 2015, JFM 774: https://arxiv.org/abs/1410.7809
- Spalart 2019 slides: https://www.nas.nasa.gov/assets/nas/pdf/ams/2019/AMS_20190912_Spalart_part1.pdf
- NTRS compilation: https://ntrs.nasa.gov/citations/19920014106
- Bi 2026: https://arxiv.org/abs/2612.06983
- Yin 2026: https://arxiv.org/abs/2612.09393
- Wosnik et al. 2000 (abstract snippet): https://www.cambridge.org/core/product/36B9D66560317F16400736723ECE3010
- Torroja listing: https://torroja.dmt.upm.es/ftp/channels/data/statistics/
