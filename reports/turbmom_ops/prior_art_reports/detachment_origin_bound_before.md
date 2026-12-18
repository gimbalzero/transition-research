# Prior-art report: detachment-origin growth bound

Stage BEFORE, item: inventor C2 (`reports/turbmom_ops/ideas/inventor/2026-12-18_separated_shear_layer.md`), commit 924cb68.

**Already known?** Partly.
- **The separated layer as a free mixing layer that starts at the separation point** is classical. It is the Chapman–Korst base-flow model (Korst 1956; Chapman, Kuehn & Larson 1958, unverified), which uses an error-function profile with a spreading parameter σ. Stella et al. 2018 cite it this way.
- **An algebraic length downstream of a step, set from the step's geometry**, is in Kwon 1983 (proceedings abstract only). The abstract says predictions were "quite sensitive" to the length scale, and that the best results came from simple formulas tied to the step's dimensions. The exact formula was not seen.
- **Freezing the outer length at its upstream value through separation** is Visbal & Knight 1984 (Baldwin–Lomax), seen through Sakowski 1992.
- **A linear growth law with an offset from the incoming layer** is published: δ_ω/h ≈ γ_S·x* + β·δ_e/h (Stella, Mazellier & Kourta 2018, eq. 4.3). That is the same form as the inventor's post hoc fit l = a + bξ.
- **Not found:** a bound min(l, own-mixing-layer length) whose slope is the closure's own similarity rate; detachment found from wall-shear topology and used to gate a closure; the support restricted to a neighbourhood of the dividing streamline.

**In what form.**
- Stella 2018: the slope L_R·dδ_ω/dx is about 1.1 ± 0.07 (γ_S), and dδ_ω/dx is 0.19–0.24 on 25° sharp-edge ramps.
- Simpson 1996 (pp. 470–473):
  - The step's shear layer "appears to be much like an ordinary plane-mixing layer through the first half" of the bubble. It differs mainly because the low-speed side is highly turbulent.
  - Turbulence intensity is 5–10% above plane mixing layers, put down to flapping.
  - The maximum mixing length and eddy viscosity in the Driver–Seegmiller and Pronchick detached flows are about half the attached values.

**Known failures and criticisms.**
- **Detachment criterion (Simpson 1996, p. 459):** vanishing wall shear is "too narrow" a criterion for separation. In 3-D, the rotational layer can depart without τ_w falling to zero (open separation). This hits C2's 3-D wall-topology step directly.
- **Unsteady separation point on smooth walls:** the intermittent-detachment region is wide. Simmons et al. 2024 report that the unsteady separation extent is twice the mean one. A single detachment point ξ = 0 is therefore ill-defined there.
- **Algebraic models generally:** Baldwin–Lomax and Cebeci–Smith "failed to capture the separating flow behavior" (Simpson 1996, p. 476). Johnson–King did better because of its lag (Menter's comparison).
- **Direction of the change:** published "separation fixes" raise the eddy viscosity in the bubble, for example Rumsey 2009's P/ε trigger. C2 only lowers it.
- **Sharp versus smooth:**
  - Deck 2012 (secondary) classifies separations as fixed by geometry (I), pressure-induced with a thin incoming layer (II), or with δ/H of order 1 (III).
  - Stella 2018 attributes changes in growth to δ_e/h.
  - Simmons et al. 2024, on a smooth ramp, describe the embedded shear layer's growth as "comparable to" canonical free shear layers, with no number seen. This is a possible conflict with the screen's 1.9–2.6× excess. It is not checked, because the quantity is not the same (δ_ω against l).
  - A published ratio of smooth-separation growth to plane-layer growth was not found. Neither was an explanation of the 2× excess.
- **The l_peak/half-width ≈ 0.11 fact:** step layer ≈ plane mixing layer is qualitatively published (Simpson 1996). A tabulated l/δ_h on step layers was not found.

**What is untried, as far as I can tell (low–medium confidence).**
- The cap with the closure's own derived slope, and the ΔU/U_c mapping from temporal to spatial growth.
- Gating by wall-shear topology inside an algebraic closure.
- The quantitative sharp-versus-smooth growth ratio across step, hump, curved step and hill.

Not read: Eaton & Johnston 1981, Chandrsuda & Bradshaw 1981, Bradshaw & Wong 1972, Driver & Seegmiller 1985, Kwon 1981 thesis (403), Chapman et al. 1958, Deck 2012.

**Sources**
- Simpson 1996, Prog. Aerosp. Sci. 32, 457–521. Pages 457–459 and 464–481 read. https://archive.aoe.vt.edu/simpson/aoe6154/Prog%20AeroSci_%20AspectsOfTBLSeparation.pdf
- Stella, Mazellier & Kourta 2018, arXiv:1811.05025. Pages 1–8 and 14–20 read.
- Simmons, Thomas, Corke & Gluzman 2024, JFM 1000 A12. First half read through a summary tool.
- Kwon 1983, Computation of Internal Flows (ADS 1983cifm.proc...73K). Abstract only.
- Sakowski et al. 1992, NTRS 19930000899. Already registered; Visbal–Knight fix via a search snippet.
- Wu, Meneveau & Mittal 2020, JFM 883 A45, arXiv:1908.10473. Abstract only; the growth agreement with mixing layers is from a search snippet (unverified).
- Deck 2012, Theor. Comput. Fluid Dyn., doi:10.1007/s00162-011-0240-z. Secondary (unverified).
- Chapman, Kuehn & Larson 1958, NACA. Unverified.

**Papers to register**
```
| Stella2018 | Stella, F., Mazellier, N. & Kourta, A. (2018). On scaling of mass entrainment in separated shear layers: the footprint of the incoming boundary layer. arXiv:1811.05025 | https://arxiv.org/abs/1811.05025 | prior_art (C2 detachment-origin bound): pp. 1-8, 14-20 read | open (upload) |
| Simmons2024 | Simmons, D. J., Thomas, F. O., Corke, T. C. & Gluzman, I. (2024). Experimental characterization and similarity scaling of smooth body flow separation and reattachment on a 2-D ramp. J. Fluid Mech. 1000, A12 | https://doi.org/10.1017/jfm.2024.824 | prior_art (C2): first half read | open (upload) |
| Kwon1983 | Kwon, O. K. (1983). Turbulent flow over a rearward-facing step by viscous-inviscid interaction. Computation of Internal Flows (proc.) (title unverified) | https://ui.adsabs.harvard.edu/abs/1983cifm.proc...73K | prior_art (C2): abstract only | wanted |
| Deck2012 | Deck, S. (2012). Recent improvements in the Zonal Detached Eddy Simulation (ZDES) formulation. Theor. Comput. Fluid Dyn. 26, 523-550 | https://doi.org/10.1007/s00162-011-0240-z | prior_art (C2): separation categories, secondary only | wanted |
| WuMeneveauMittal2020 | Wu, W., Meneveau, C. & Mittal, R. (2020). Spatio-temporal dynamics of turbulent separation bubbles. J. Fluid Mech. 883, A45 | https://arxiv.org/abs/1908.10473 | prior_art (C2): abstract only | open (upload) |
| Chapman1958 | Chapman, D. R., Kuehn, D. M. & Larson, H. K. (1958). Investigation of separated flows in supersonic and subsonic streams with emphasis on the effect of transition. NACA Rep. 1356 (unverified) | none checked | prior_art (C2): not read | wanted |
```
Simpson1996 is already registered; add "C2: pp. 457–481 read".

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Chapman-Korst separated layer as a mixing layer from the separation point (1958), with Stella et al. 2018 linear growth plus incoming-layer offset and Kwon 1983 step-geometry algebraic length
difference: cap at the closure's own derived mixing-layer slope, gated by wall-shear topology with a dividing-streamline support; sharp/smooth growth ratio not found; nearest work not excluded
would_change: Kwon 1981 thesis or Eaton & Johnston 1981 giving l or nu_t growing linearly from the separation point at a mixing-layer rate would move it to N1; a published smooth-ramp dδ_ω/dx at plane-layer value would bear on the sharp/smooth fact (conflict, not raised here)
```

Other parts:
- Separated layer = mixing layer from the separation point: N1.
- Linear growth with an incoming-layer offset: N1 (Stella 2018).
- Step l/δ_h equal to the plane-layer value: N1, qualitative only.
- Sharp-versus-smooth growth ratio: N2, nearest work not excluded.
