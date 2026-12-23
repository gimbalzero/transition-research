**Gap:** I had no shell, so I could not run `git show` and did **not read** `v2_p2_frame.md` at 08e789b7. This rates the item as your message states it. Check that wording against the page. No project details went into searches.

**Already known?** I did not find the first-order statement (two-equation pipe/channel length ratio 1 - y/(2R), sign flipping with the scale variable). Its surroundings are published.

- **Luchini 2017:** u+ = ln(z+)/κ + A1 g z+/Re_τ + B, with κ=0.392, A1=1, B=4.50 and g=4h/D_H (pipe 2, channel 1, Couette 0). He attributes geometry differences to the pressure gradient and discusses no turbulence model.
  - My rearrangement, not his statement: with l+ = sqrt(τ+)/(du+/dz+) and τ+ = 1 - y/R, the leading-order pipe/channel length ratio is **1 - κ A1 y/R ≈ 1 - 0.39 y/R**.
  - It does **not contradict** the item's sign. The size is similar (0.39 against 0.5). It is a competing explanation with no scale equation. I found no statement that it applies at Re_τ 181.
- **Eggels et al. 1994:** at low Re, the pipe profile does not follow the accepted law of the wall, unlike the channel.
- **Bi 2026:** has l+ = κy+(1 - y*/2) for both pipe and channel. That factor is sqrt(total stress), **not** the item's pipe/channel ratio; do not confuse them.
- **Transverse curvature in eddy-viscosity models:** Dewan & Arakeri 1996 tested four on external cylinder and axial flows. They report large underprediction for thick layers at small a+. I found no analytic y/R result there (abstract only).
- **From memory, unverified:** Nikuradse's one mixing-length polynomial is commonly used for both pipes and channels. Wilcox's book has perturbation analyses of log and defect layers. I did not check whether it treats the pipe radius term.

**Known failures or criticisms:** none of this specific result, since I did not find it published. I also found no DNS source stating the 4 to 8 % length difference.

**Untried, as far as found (low confidence):** the first-order solution of the ε or ω equation in ring geometry against the plane one, the sign rule across scale variables, and its use to explain the Re_τ 181 difference. Not checked: Wilcox's text, Piquet & Patel in full, Afzal & Yajnik, wall-function literature for cylindrical k-ε, and Rotta / k-kL axisymmetric analyses.

**Read:** nothing in full myself. Luchini 2017 (HTML) and Bi 2026 (first half only) were queried through the fetch tool's summariser. Everything else is abstract or search snippet.

**Sources**
- Luchini, P. (2017), Phys. Rev. Lett. 118, 224501 (volume unverified): https://arxiv.org/abs/1612.07361
- Luchini, P. (2018), Eur. J. Mech. B/Fluids 71, 15-34 (not read): https://arxiv.org/abs/1706.02760
- Eggels, J. et al. (1994), J. Fluid Mech. 268, 175-209: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/fully-developed-turbulent-pipe-flow-a-comparison-between-direct-numerical-simulation-and-experiment/8ACF5F10518B61EB85ED7FF18E2F5C96
- Dewan, A. & Arakeri, J. (1996), AIAA J. 34(4), 842-844: https://eprints.iisc.ac.in/11153/
- Piquet, J. & Patel, V. C. (1999), Prog. Aerosp. Sci. 35 (snippet only): https://doi.org/10.1016/S0376-0421(99)00007-X
- Bi (2026), arXiv: https://arxiv.org/abs/2612.06983
- Chin, Monty & Ooi (2014), Int. J. Heat Fluid Flow 45, 33-40 (snippet only): https://digital.library.adelaide.edu.au/items/b483a486-7bad-4a76-98d3-ece5bbb94168

**Papers to register** (Luchini2017 and Bi are already there or cited; check Bi's key)
```
| Luchini2018 | Luchini, P. (2018). Structure and interpolation of the turbulent velocity profile in parallel flow. Eur. J. Mech. B/Fluids 71, 15-34 | arXiv:1706.02760 | prior_art (v2 P2 before); not read | open |
| Eggels1994 | Eggels, J. G. M. et al. (1994). Fully developed turbulent pipe flow: DNS and experiment. J. Fluid Mech. 268, 175-209 | none checked | prior_art (v2 P2 before); abstract | ? |
| Dewan1996 | Dewan, A. & Arakeri, J. H. (1996). Comparison of four turbulence models for wall-bounded flows affected by transverse curvature. AIAA J. 34(4), 842-844 | 10.2514/3.13148 | prior_art (v2 P2 before); abstract | wanted |
| Piquet1999 | Piquet, J. & Patel, V. C. (1999). Transverse curvature effects in turbulent boundary layer. Prog. Aerosp. Sci. 35 | 10.1016/S0376-0421(99)00007-X | prior_art (v2 P2 before); snippet | wanted |
| Chin2014 | Chin, C., Monty, J. P. & Ooi, A. (2014). Reynolds number effects in DNS of pipe flow and comparison with channels and boundary layers. Int. J. Heat Fluid Flow 45, 33-40 | none checked | prior_art (v2 P2 before); snippet | wanted |
```

```
NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 0
nearest: Luchini 2017, geometry parameter g=4h/D_H in a pressure-gradient correction to the log law (pipe vs channel)
difference: nearest work not excluded; not found: the constant-free 1 - y/(2R) length ratio from ring-geometry diffusion of the scale variable, and its sign flip for length or time-scale variables
would_change: a perturbation analysis of the pipe log layer in k-epsilon or k-omega (Wilcox's text or a wall-function paper) giving this factor would move it to N0 or N1
```
