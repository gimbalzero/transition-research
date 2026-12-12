## Prior-art report: line `stability`, attempt 2. Mixing length set by the width of the KH (Rayleigh) eigenfunction, l_m = c·w_KH, with one c for the separated layer and the free mixing layer (origin/main, 2026-12-12)

What I read: abstracts, search snippets and pages already in the repository. I read no paper in full this session. Anything marked "unverified" is from memory.

**Already known?**
- I did not find a RANS or algebraic closure that takes its mixing length or turbulence length from the width of a local linear-stability eigenfunction or from the most-amplified wavelength, in separated, reattaching or free shear layers. I ran about 12 searches and am moderately confident. Searches for "KH-based RANS length" return only SAS (von Kármán length) and DES subgrid lengths. Neither uses a stability eigenfunction.
- Close relatives that are published:
  - **Coherent-structure (wave) models.** Liu (1989, Annu. Rev.) and the Mankbadi & Liu line; Liou & Morris (1991, NASA, read in an earlier report). These take the local mode shape from Rayleigh theory on the mean and its amplitude from an energy integral. The small-scale turbulence is closed separately by a conventional eddy viscosity or mixing length scaled on the layer width. The eigenfunction sets the shape of the coherent stresses, not the mixing length of the background turbulence. (The Liu side is from the NASA 1986 report snippet; Mankbadi's constants are unverified.)
  - **Gaster, Kit & Wygnanski (1985, JFM 150, 23–39).** Linear inviscid theory with slow-divergence corrections, applied to the measured mean of a forced turbulent mixing layer, gave the local structures well and the overall amplification poorly (abstract). Marasli, Champagne & Wygnanski (1989) report the same for the turbulent wake (registered; their finding here is unverified).
  - **Sandham & Reynolds (1990, AIAA J. 28, 618–624).** The spatial linear amplification rate predicts the trends in turbulent mixing-layer growth with velocity ratio, density ratio and Mach number (abstract/snippet). This is the nearest published use of a stability quantity to scale mean turbulent spreading. It scales a rate, not a length, and it is relative to an incompressible reference.

**In what form (constants)**
- For the tanh profile, the most-amplified temporal wavelength is about 7 δω (Michalke 1964). The spatial value is St_θ = fθ/Ū ≈ 0.032 (quoted through Ho & Huerre 1984). Both are unverified: no source text was obtained. For tanh, δω = 4θ, which is exact by arithmetic.
- The eigenfunction width is not a single published quantity. The charter must define w_KH itself, for example by the |û| or Reynolds-stress envelope. For tanh, that width is a fixed multiple of δω. **In a free mixing layer, l_m = c·w_KH is therefore algebraically the same as l_m ∝ δω.** The two can differ only where the profile departs from tanh: at the wall, in the bubble, near reattachment.

**Measured relations in step and hump flows**
- Troutt, Scheelke & Norman (1984, JFM 143, abstract): large vortices that pair upstream of reattachment and stay organized downstream with pairing suppressed. These vortices are blamed for the reduced turbulence energy near reattachment and the slow recovery.
- Laminar-separation step (Hasan 1992, snippet): a shear-layer mode at St_θ ≈ 0.012 and a step mode at St_h ≈ 0.185. Another study gives the most-amplified mode near St_θ ≈ 0.0175 (snippet).
- Wall-bounded, piecewise-linear profile scalings: Diwan & Ramesh (2009, JFM 629, abstract).
- Beneddine et al. (2016, JFM 798) give the conditions under which mean-flow modes are meaningful, illustrated on a turbulent step at high Reynolds number (abstract).
- I found no published ratio of KH wavelength or eigenfunction width to δω, or to a measured mixing length, in a step or hump flow.

**Known failures**
- **Global amplitude** is poorly predicted even when the local shapes match (Gaster et al. 1985).
- **Wall proximity** alters the inflectional mode and its frequency scaling (Diwan & Ramesh 2009, abstract).
- **The recirculation bubble:** reverse flow above about 15–20% of U∞ makes the profile absolutely unstable. The mode then becomes global and local convective theory stops applying (a secondhand snippet attributes this to Diwan & Ramesh; Hammond & Redekopp 1998 is unverified).
- **Near reattachment**, the eddies split and pairing is suppressed (Troutt et al. 1984; Bradshaw & Wong 1972, in the earlier report). The local mode then reflects the incoming structures, not equilibrium turbulence.
- **The dominant mode is not the most-unstable mode.** One report (TU Delft snippet, unverified context) finds the most-unstable length scale much larger than the dominant one.
- **Structure spacing is not the same as the wavelength.** Bernal (1981, thesis snippet) gives a mean spacing about equal to δω, against the linear value of about 7 δω. That is a factor of about 7 between "structure" and "most-amplified" lengths. This is a snippet: whether the snippet refers to spanwise or streamwise spacing is unclear.

**Untried (moderate confidence)**
- Using w_KH as l_m in any closure.
- One c across a free mixing layer and a separated or reattaching layer.
- Any test of w_KH against δω or a measured l_m in step or hump data.

**Sources**
- Gaster, Kit & Wygnanski 1985, J. Fluid Mech. 150, 23–39: https://doi.org/10.1017/S0022112085000027
- Troutt, Scheelke & Norman 1984, J. Fluid Mech. 143, 413–427: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/organized-structures-in-a-reattaching-separated-flow-field/2267D9D2165490FE4821FE642B3E32B1
- Sandham & Reynolds 1990, AIAA J. 28, 618–624: https://eprints.soton.ac.uk/168677 (Southampton record; not opened)
- Beneddine et al. 2016, J. Fluid Mech. 798, 485–504: https://doi.org/10.1017/jfm.2016.331 (HAL hal-01445633)
- Diwan & Ramesh 2009, J. Fluid Mech. 629, 263–298: https://eprints.iisc.ac.in/21840/
- Liu 1989, Annu. Rev. Fluid Mech. 21, 285–315 (no open copy); Liu, NASA report 1986: https://ntrs.nasa.gov/api/citations/19860015461/downloads/19860015461.pdf
- Bernal 1981, PhD thesis, Caltech: https://thesis.library.caltech.edu/3228/
- Ho & Huerre 1984, Annu. Rev. Fluid Mech. 16, 365–424 (no open copy found)
- Hasan 1992, J. Fluid Mech. 238 (abstract page): https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/flow-over-a-backwardfacing-step-under-controlled-perturbation-laminar-separation/20C4F977558D91149B6B6C412098DCF4
- Not found or not opened: Crighton & Gaster 1976; Michalke 1964/65; Morris, Giridharan & Lilley 1990; any Mankbadi paper.

**Papers to register** (Gaster1985, Marasli1989 and Liou1991 are already in the register)

| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Ho1984 | Ho, C.-M. & Huerre, P. (1984). Perturbed free shear layers. Annu. Rev. Fluid Mech. 16, 365–424 (not read) | doi? | prior_art (stability, KH width) | wanted |
| Troutt1984 | Troutt, T. R., Scheelke, B. & Norman, T. R. (1984). Organized structures in a reattaching separated flow field. J. Fluid Mech. 143, 413–427 (abstract only) | https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/organized-structures-in-a-reattaching-separated-flow-field/2267D9D2165490FE4821FE642B3E32B1 | prior_art (stability, KH width) | wanted |
| Sandham1990 | Sandham, N. D. & Reynolds, W. C. (1990). Compressible mixing layer: linear theory and direct simulation. AIAA J. 28, 618–624 (snippet only) | https://eprints.soton.ac.uk/168677 | prior_art (stability, KH width) | ? |
| Beneddine2016 | Beneddine, S., Sipp, D., Arnault, A., Dandois, J. & Lesshafft, L. (2016). Conditions for validity of mean flow stability analysis. J. Fluid Mech. 798, 485–504 (abstract only) | 10.1017/jfm.2016.331 | prior_art (stability, KH width) | ? (HAL hal-01445633) |
| Diwan2009 | Diwan, S. S. & Ramesh, O. N. (2009). On the origin of the inflectional instability of a laminar separation bubble. J. Fluid Mech. 629, 263–298 (abstract only) | https://eprints.iisc.ac.in/21840/ | prior_art (stability, KH width) | ? |
| Liu1989 | Liu, J. T. C. (1989). Coherent structures in transitional and turbulent free shear flows. Annu. Rev. Fluid Mech. 21, 285–315 (not read) | doi? | prior_art (stability, KH width) | wanted |
| Bernal1981 | Bernal, L. P. (1981). The coherent structure of turbulent mixing layers. PhD thesis, Caltech (snippet only) | https://thesis.library.caltech.edu/3228/ | prior_art (stability, KH width) | ? |
| Hasan1992 | Hasan, M. A. Z. (1992). The flow over a backward-facing step under controlled perturbation: laminar separation. J. Fluid Mech. 238 (snippet only; pages unverified) | https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/flow-over-a-backwardfacing-step-under-controlled-perturbation-laminar-separation/20C4F977558D91149B6B6C412098DCF4 | prior_art (stability, KH width) | wanted |
