## Prior-art report: nonlocal-uv-over-v2 (stage BEFORE, idea, main)

**Already known?** The question as posed was not found: no source tests whether the excess −uv/ΔU² of hump, step and hill shear layers over the plane mixing layer is carried by v′² with −uv/v′² held fixed. Its parts are all published.
- **Structure ratios of separated layers have been measured.** Guerin, Knopp et al. (2024, DLR backward-facing step with particle tracking, read in full) find R_uv near 0.4 in the attached boundary layer. In the separated layer it is 0.55–0.6 for x/H < 3 and about 0.5 up to reattachment. They give these values as support for Eisfeld's "free-shear equilibrium" anisotropy. They plan the same analysis on the hump LES but report no hump values.
- **v′² is fed by pressure-strain.** This is the standard budget reading for any thin shear layer. For separated layers:
  - Fröhlich et al. 2005 (hill, §4.5): the v′v′ budget in the shear layer is "dominated by dissipation and turbulent transport which are balanced mainly by a positive pressure–strain contribution, which is derived from ⟨u′u′⟩".
  - Le & Moin 1995 (step, Fig. 5.77, my reading of the figure): the velocity-pressure-gradient term is the main gain of v′² at x/h = 4. The production of v′² is not zero near reattachment, because ∂V/∂y is large (p. 152).
- **Splatting.** Fröhlich 2005: near the wall the spanwise stress exceeds the streamwise stress, fed by pressure-strain that takes energy from u′u′ + v′v′ (p. 44). They state this contradicts return-to-isotropy closures. Le & Moin 1991 and Dejoan & Leschziner 2003 report the same for steps (secondhand, via Fröhlich).

**In what form (values)**
- **Plane mixing layer**, constant-anisotropy region (Eisfeld 2021, Tables 1–2, read):

| Data | b_xy = −uv/2k | Raw coefficients (β/ΔU²) |
|---|---|---|
| Delville et al. | 0.173 | xx 0.0274, yy 0.0168, zz 0.0229, xy 0.0116 |
| Bell–Mehta / Mehta / Tavoularis–Corrsin | 0.164 | not tabulated |

  My arithmetic from these tables:
  - −uv/v′² = 0.69 (Delville) and 0.66 (composite);
  - R_uv = 0.54 and 0.49;
  - v′²/u′² = 0.61 and 0.56;
  - −uv/k = 0.35 and 0.33.
- **Boundary layer** (Eisfeld's reference values: b_xy = 0.150, 4:2:3 normal-stress ratio): −uv/v′² = 0.68.
- So −uv/v′² hardly separates the plane mixing layer from the boundary layer, while R_uv and −uv/k do. Eisfeld re-calibrates SSG/LRR-ω with b_xy = 0.165 and says this needs a flow-type switch.
- **Separating boundary layer** (Simpson, Chew & Shivaprasad 1981, abstract): uv/(u′² + v′²) is about 25% lower in the outer separated flow than upstream, and very low in the backflow.

**Known failures and criticisms**
- **Production of −uv.** In 2-D the exact production is P₁₂ = u′²∂V/∂x + v′²∂U/∂y. The item's v′²∂U/∂y is only the thin-layer part. The u′²∂V/∂x term is Bradshaw's curvature mechanism (AGARDograph 169; not opened, unverified).
- **Curvature.** Castro & Bradshaw 1976 (abstract): stabilising curvature lowers the stresses, then they overshoot plane-layer values. Castro & Haque 1987 (abstract) instead:
  - name re-entrainment of turbulent fluid at the low-speed edge as the dominant effect, with curvature weak;
  - report normal stresses that rise steadily toward reattachment and stay well above plane-layer values;
  - find a very low-frequency motion.
- **Unsteadiness.** Driver, Seegmiller & Marvin (1983 conference version, snippet, unverified): flapping "does not appear to contribute significantly to the stress". Wu, Meneveau & Mittal 2019 and Fang & Wang 2024 give no energy fraction for the low-frequency motion.
- **Near reattachment.** Chandrsuda & Bradshaw 1981 (abstract): the shear stress falls "spectacularly" because the surface confines the large eddies.
- **Pressure-strain models.** NTRS 20130003229 (authors not verified): all pressure-strain models fail a priori in the high-strain region near separation. Fröhlich 2005 calls the pressure-strain/pressure-diffusion split "somewhat synthetic" near the wall.

**What is untried (medium-low confidence; shallow search)**
- Not found: −uv/v′², v′²/ΔU² and R_uv at the stress peak, compared on one footing across hump, step and hill against the plane layer.
- Not found: a split of the excess into a v′² part and a structure part.

Not read: the full texts of Castro & Haque, Chandrsuda & Bradshaw, Driver & Seegmiller, Na & Moin, Abe, Coleman et al. 2018, Avdis et al., Uzun & Malik 2018 and Breuer 2009. I could not reach the Cambridge, NTRS and AIAA full texts in this session.

**Sources** (read = read by me)
- Guerin, Knopp, Grabe et al. 2024, STAB Mitteilung (read in full). https://elib.dlr.de/210062/1/STAB-Mitteilung-2024_Guerin_Knopp_v5_AS2_final.pdf
- Eisfeld 2021, AIAA J. 59, 180–195 (read pp. 1–8 and 11–17). https://elib.dlr.de/143459/1/Eisfeld.Anisotropie.AIAA-Journal.2020.pdf
- Fröhlich et al. 2005, JFM 526, 19–66 (read pp. 19–20 and 42–49). https://tu-dresden.de/ing/maschinenwesen/ism/psm/ressourcen/dateien/forschung/downloads/Froehlich_Mellen_Rodi_Temmerman_Leschziner_JFM_05.pdf
- Le & Moin 1995, TF-58 (read pp. v, ix and 146–154).
- Wu, Meneveau & Mittal 2019 (ar5iv, first 100k characters).
- Abstract or snippet only: Castro & Haque 1987; Castro & Bradshaw 1976; Chandrsuda & Bradshaw 1981; Simpson et al. 1981; Driver, Seegmiller & Marvin 1987; Kiya & Sasaki 1983; Fang & Wang 2024; Plesniak & Mehta 1994; Na & Moin 1998; Mollicone et al. 2017; Bentaleb et al. 2012; Eisfeld 2022; NTRS 20130003229.

**Papers to register**
```
| Guerin2024 | Guerin, M., Knopp, T., Grabe, C., Costantini, M., Schröder, A., Schanz, D. & Geisler, R. (2024). Analysis of separated shear flow and reattachment over a backward facing step using the DLR ADaMant experiment. STAB Mitteilung | https://elib.dlr.de/210062/1/STAB-Mitteilung-2024_Guerin_Knopp_v5_AS2_final.pdf | prior_art (nonlocal-uv-over-v2): read in full | open (upload) |
| Eisfeld2021 | Eisfeld, B. (2021). Characteristics of incompressible free shear flows and implications for turbulence modeling. AIAA J. 59(1), 180-195 | 10.2514/1.J059654; https://elib.dlr.de/143459/1/Eisfeld.Anisotropie.AIAA-Journal.2020.pdf | prior_art (nonlocal-uv-over-v2): pp. 1-8, 11-17 read (Tables 1-3) | open (upload) |
| Eisfeld2022 | Eisfeld, B. (2022). The importance of turbulent equilibrium for Reynolds-stress modeling. Phys. Fluids 34, 025123 | 10.1063/5.0081157; https://elib.dlr.de/185368/ | prior_art (nonlocal-uv-over-v2): abstract only | ? |
| Froehlich2005 | Fröhlich, J., Mellen, C. P., Rodi, W., Temmerman, L. & Leschziner, M. A. (2005). Highly resolved large-eddy simulation of separated flow in a channel with streamwise periodic constrictions. J. Fluid Mech. 526, 19-66 | 10.1017/S0022112004002812; https://tu-dresden.de/ing/maschinenwesen/ism/psm/ressourcen/dateien/forschung/downloads/Froehlich_Mellen_Rodi_Temmerman_Leschziner_JFM_05.pdf | prior_art (nonlocal-uv-over-v2): pp. 19-20, 42-49 read | author-hosted (check before upload) |
| Simpson1981 | Simpson, R. L., Chew, Y.-T. & Shivaprasad, B. G. (1981). The structure of a separating turbulent boundary layer. Part 1. Mean flow and Reynolds stresses. J. Fluid Mech. 113, 23-51 | doi? | prior_art (nonlocal-uv-over-v2): abstract only | wanted |
| CastroBradshaw1976 | Castro, I. P. & Bradshaw, P. (1976). The turbulence structure of a highly curved mixing layer. J. Fluid Mech. 73 (pages unverified) | doi? | prior_art (nonlocal-uv-over-v2): abstract only | wanted |
| Driver1987 | Driver, D. M., Seegmiller, H. L. & Marvin, J. G. (1987). Time-dependent behavior of a reattaching shear layer. AIAA J. 25(7), 914-919 | 10.2514/3.9722 | prior_art (nonlocal-uv-over-v2): snippet of 1983 conference version only | wanted |
| KiyaSasaki1983 | Kiya, M. & Sasaki, K. (1983). Structure of a turbulent separation bubble. J. Fluid Mech. 137, 83-113 | 10.1017/S002211208300230X | prior_art (nonlocal-uv-over-v2): abstract only | wanted |
| FangWang2024 | Fang, X. & Wang, Z. (2024). On the low-frequency flapping motion in flow separation. J. Fluid Mech. 984, A76 | 10.1017/jfm.2024.280 | prior_art (nonlocal-uv-over-v2): abstract only | ? |
| Plesniak1994 | Plesniak, M. W., Mehta, R. D. & Johnston, J. P. (1994). Curved two-stream turbulent mixing layers: three-dimensional structure and streamwise evolution. J. Fluid Mech. 270, 1-50 | 10.1017/S0022112094004180 | prior_art (nonlocal-uv-over-v2): snippet only | wanted |
| NaMoin1998 | Na, Y. & Moin, P. (1998). Direct numerical simulation of a separated turbulent boundary layer. J. Fluid Mech. 370, 175-201 | doi? | prior_art (nonlocal-uv-over-v2): snippet only | wanted |
| Mollicone2017 | Mollicone, J.-P. et al. (2017). Effect of geometry and Reynolds number on the turbulent separated flow behind a bulge in a channel. J. Fluid Mech. (details?) | https://arxiv.org/abs/1512.05527 | prior_art (nonlocal-uv-over-v2): snippet only | open arXiv |
| Bentaleb2012 | Bentaleb, Y., Lardeau, S. & Leschziner, M. A. (2012). Large-eddy simulation of turbulent boundary layer separation from a rounded step. J. Turbulence 13 | 10.1080/14685248.2011.637923 | prior_art (nonlocal-uv-over-v2): snippet only | wanted |
| NTRS20130003229 | (authors unverified) Reynolds-stress model analysis of 2-D separated flows (title unverified). NASA NTRS 20130003229 | https://ntrs.nasa.gov/api/citations/20130003229/downloads/20130003229.pdf | prior_art (nonlocal-uv-over-v2): snippet only | open NTRS |
```
Update the LeMoin1995 row (or the Le1997 note) to add: pp. 146–154 read (v′² budget).

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Guerin, Knopp et al. 2024 (R_uv 0.5-0.6 in a step's separated layer vs 0.4 attached) with Eisfeld 2021 (mixing-layer anisotropies) and Fröhlich 2005 (pressure-strain feeds v'2 in the hill shear layer)
difference: a test of whether the 1.2-1.4x excess in -uv/ΔU² is carried by v'2/ΔU² at fixed -uv/v'2, across hump, step and hill against the plane layer; nearest work not excluded
would_change: a full-text source tabulating -uv/v'2 or v'2/ΔU² at the stress peak of separated layers against the plane layer (check Castro & Haque 1987, Chandrsuda & Bradshaw 1981, Driver & Seegmiller 1985) would lower it to N1
```
By part:
- "Pressure-strain feeds v′² in separated shear layers": N0 (Fröhlich 2005; Le & Moin 1995).
- "The separated-layer structure differs from the attached one, in R_uv and a12": N0 (Guerin 2024; Eisfeld 2021).
- The specific −uv/v′² comparison against the plane layer: not found.

Copies saved during this run, untrusted, outside the repository:
- /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797106941656-x72gui.pdf (Guerin 2024)
- /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797106959846-jxrmdr.pdf (Eisfeld 2021)
- /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797106989369-52q082.pdf (Fröhlich 2005)
- /root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1797106474103-z6gn4a.pdf (Le & Moin TF-58)