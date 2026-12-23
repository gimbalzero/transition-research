**Verdict.** The method and several of the failures are published. I did not find the claim that a plain 1/l equation meets all five flows. I could not read the page: `ideas/v2_supply.md` is not in the checkout and I have no shell, so I worked from your summary. No closed files were opened.

**What is published**
- **Umlauf & Burchard 2003:** generic variable (const)·k^m l^n with exponents and constants set from elementary flows. 1/l is its member m=0, n=-1, inside the family. **Not read** (open copy returned 403). From memory and unverified: their flows are decay, homogeneous shear, log layer and shear-free turbulence, not the square-root layer, and they favour m=1, n about -0.67. A comment by Kantha & Carniel is reported to say their plain diffusion form works only for negative n.
- **Knopp et al. 2023** (pp.1-12 read): under adverse pressure gradient the ω equation, without cross-diffusion, keeps the log law, but the half-power layer is **not** a solution and needs an added source. They cite Durbin & Pettersson Reif, problem 6.14, that it solves neither k-ω nor k-ε. So the ω and ε failures on your fifth flow are known. Their fix improves separation prediction.
- **Catris & Aupoix 2000:** general constraints on the length-scale equation. **Not read**; I do not know their preferred exponents.
- **k-kL (Daris, Bézard):** secondary sources say it was designed with Catris's square-root constraints and gives a "fair approximation". It uses n=+1 with extra terms, not plain diffusion.
- **Laar et al. 2026** (read): an ω equation with extra diffusion terms, calibrated on sublayer, log, square-root and edge. "A unique set of coefficients" across the whole layer "cannot be achieved"; they use two sets. Good on two strong adverse-gradient cases, skin friction low near separation. Their targets are more than yours.
- **Cousteix et al. 1997 k-φ:** title only. If φ=ε/√k (your memory), it is k/l, i.e. m=1, n=-1, the same n=-1 line as 1/l, ω and ε.

**Not established:** Aupoix 2004 edge paper (not found); Huang & Bradshaw 1995 (summary only, nothing on exponents); Rao & Hassan (Knopp dates it 1998; it adds a pressure-diffusion term to the k equation); any named k-1/l model; Wilcox's discussion of the variable (not checked); Couette-Poiseuille results for any of these (none found).

**Untried (limited search):** m=0, n=-1 tested against all five together.

**Sources**
- Umlauf & Burchard, J. Mar. Res. 61, 235 (2003)
- Knopp et al., Flow Turb. Combust. 111, 409 (2023), https://elib.dlr.de/196215/
- Catris & Aupoix, Int. J. Heat Fluid Flow 21, 606 (2000), doi:10.1016/S0142-727X(00)00051-5
- Laar, Chedevergne, Bézard & Er-Raiy, TSFP14 (2026), https://www.tsfp-conference.org/proceedings/2026/226.pdf
- Clayson, Carniel & Kantha, AMS paper 5.3 (generic model, read), https://studio.m-anage.com/ams/pdfpapers/80360.pdf

**papers.md rows**
| Knopp2023 | Knopp, T. et al. (2023). Modification of the SSG/LRR-omega model for adverse pressure gradient. Flow Turb. Combust. 111, 409 | 10.1007/s10494-023-00457-8 | scale-variable constraints; pp.1-12 | open |
| Laar2026 | Laar, Y. et al. (2026). Modelling strong adverse pressure gradient flows using a two-layer RSM. TSFP14 | (URL above) | same; read | open |
| UmlaufBurchard2003 | J. Mar. Res. 61, 235 | doi? | same; not read | wanted |
| CatrisAupoix2000 | Int. J. Heat Fluid Flow 21, 606 | 10.1016/S0142-727X(00)00051-5 | same; not read | wanted |

NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 2
nearest: Umlauf & Burchard (2003), generic k^m l^n equation with exponents fixed from elementary flows; with Catris & Aupoix (2000) for pressure-gradient constraints
difference: the square-root layer added to the four other flows and 1/l identified as meeting all five with plain diffusion; nearest work not excluded
would_change: reading Umlauf & Burchard and Catris & Aupoix; if either admits or reports n=-1, m=0 for these flows, N1 or N0
