## Prior art: the Principle as a general 2-D/3-D tensor closure with field-quantity inputs (BEFORE, 8f10d9e, 2026-12-18)

**Already known?** The general step has been published for about 45 years. Baldwin & Lomax (1978) built their model to do exactly this to Cebeci–Smith: δ, δ* and U_e along a profile were replaced by field quantities, so that the model runs in 2-D and 3-D codes with separation. The pieces of our list each have a published counterpart:
- **Damping:** local total stress in place of τ_w in the van Driest factor (Visbal & Knight 1984, as applied by Sakowski et al. 1992). This is the √τ̂ argument of our damping.
- **Multi-wall distance:** a harmonic distance 1/d̃ⁿ = 1/d₁ⁿ + 1/d₂ⁿ, with n = 1 in Launder, Reece & Rodi 1975 and n = 2 suggested by Tucker et al. 2004. Its general form is the solid-angle integral 1/d̃ = (1/π)∫L dω/d. A "modified distance" for the fin–plate corner was used with Baldwin–Lomax by Hung & Buning 1985.
- **Wall distance from PDEs:** Eikonal, Hamilton–Jacobi and Poisson equations (Tucker et al. 2004; Fares & Schröder 2002).
- **No wall distance at all:** wall-distance-free S-A (Rahman et al. 2015, abstract only). Mixing length from a PDE (Labarre et al. 2025, channel and pipe only).
- **Separated-flow lag:** the stress-maximum ODE (Johnson & King 1985) and the Shang–Hankey relaxation.

Our own derivation D39 already records that R61's line constructions (ownership, front) do not extend uniquely to 2-D.

**In what form.** These are the forms to test against:
- **Baldwin–Lomax** (constants from CFD-Online, secondary source): F = y|ω|(1 − e^(−y⁺/26)). F_wake = min(y_max F_max, C_wk y_max u_dif²/F_max). F_kleb = [1 + 5.5(C_kleb y/y_max)⁶]⁻¹. Constants: A⁺ 26, C_cp 1.6, C_kleb 0.3, C_wk 0.25 (one lecture source gives 1), κ 0.4, K 0.0168.
- **Visbal–Knight fixes** (Sakowski 1992):
  - hold y_max fixed through separation;
  - use the local total stress in D;
  - make C_cp and C_kleb depend on Mach number and on β (Granville 1987);
  - add a Shang–Hankey relaxation with λ = δ.
- **Hung & Buning corner distance:** the formula is *unverified*. From memory it is 2yz/(y + z + √(y² + z²)). Hung's TM confirms only the name.

**Known failures and criticisms**
- In separated flow the F_max search becomes ambiguous: there are several peaks, the outer peak disappears, and the inner peak migrates outward (Visbal & Knight; Sakowski 1992).
- Recovery after reattachment fails: "All the turbulence models they tested failed" (Sakowski 1992, p. 4).
- Even with C_cp fitted to Mach number and β, the constants are refitted per flow class (Sakowski 1992).
- Degani & Schiff (1986) needed a further F_max cutoff for crossflow vortices (*unverified*: named only, not read).
- Modified distances barely change airfoil lift and drag; ν_t downstream of the trailing edge changes by less than 5% (Tucker et al. 2004).
- Algebraic models in general are weak in separated flow (Wilcox, Turbulence Modeling for CFD, ch. 3; *unverified*, from memory).

**What is untried**, as far as found (medium confidence):
- the Principle's own factors written pointwise in 2-D/3-D: the stress-ratio power τ̂^p, turbulent edges used as harmonic "surfaces" with the wall κ, and (r/R)^q;
- a local turbulent/non-turbulent edge criterion with no threshold and no switch, i.e. D39's open premise N4 (Griffin, Fu & Moin 2021 need a reference total pressure);
- any such closure scored with one constant set across walls, free shear and separated rows.

The hardest open part is the edge reference. The wall-distance part is the most thoroughly published.

**Sources**
- Sakowski, Darling, Roach & van de Wall (1992), NASA NTRS 19930000899 (read in full): https://ntrs.nasa.gov/citations/19930000899
- Tucker, Rumsey, Spalart, Bartels & Biedron (2004), *Computations of wall distances based on differential equations*, AIAA 2004-2232 (read in full): https://ntrs.nasa.gov/citations/20040082254
- Hung, C.-M. (1986), *Computation of separation ahead of blunt fin in supersonic turbulent flow*, NASA TM-89416 (text read in full): https://ntrs.nasa.gov/citations/19870007358
- Baldwin & Lomax (1978), AIAA 78-257. Not read; no open copy found.
- Visbal & Knight (1984), AIAA J. 22(7), 921–928. Read through Sakowski only.
- Launder, Reece & Rodi (1975), JFM 68, 537–566. Read through Tucker only.
- Johnson & King (1985), NASA TM-86826 (already registered).
- Labarre et al. (2025), EPL / arXiv:2501.03706 (abstract re-checked).
- Rahman, Agarwal, Lampinen & Siikonen (2015), AIAA J., doi:10.2514/1.J053865 (abstract only).
- CFD-Online Baldwin–Lomax page: https://cfd-online.com/Wiki/Baldwin-Lomax_model

**Papers to register** (add to `reports/turbmom_ops/papers.md`)
```
| BaldwinLomax1978 | Baldwin, B. S. & Lomax, H. (1978). Thin layer approximation and algebraic model for separated turbulent flows. AIAA Paper 78-257 | none found | prior_art (Principle 2-D/3-D BEFORE): constants via CFD-Online, not read | wanted |
| VisbalKnight1984 | Visbal, M. & Knight, D. (1984). The Baldwin-Lomax turbulence model for two-dimensional shock-wave/boundary-layer interactions. AIAA J. 22(7), 921-928 | doi? | prior_art (Principle 2-D/3-D BEFORE): via Sakowski1992 | wanted |
| Sakowski1992 | Sakowski, B., Darling, D., Roach, R. L. & van de Wall, A. (1992). Evaluation and application of the Baldwin-Lomax turbulence model in two-dimensional, unsteady, compressible boundary layers with and without separation in engine inlets. NASA (NTRS 19930000899) | https://ntrs.nasa.gov/citations/19930000899 | prior_art (Principle 2-D/3-D BEFORE): read in full | open NTRS (upload) |
| Hung1986TM | Hung, C.-M. (1986). Computation of separation ahead of blunt fin in supersonic turbulent flow. NASA TM-89416 | https://ntrs.nasa.gov/citations/19870007358 | prior_art (Principle 2-D/3-D BEFORE): read; "modified distance" named | open NTRS (upload) |
| HungBuning1985 | Hung, C.-M. & Buning, P. G. (1985). Simulation of blunt-fin-induced shock wave and turbulent boundary-layer interaction. J. Fluid Mech. 154, 163-185 | doi? | prior_art (Principle 2-D/3-D BEFORE): corner modified distance, not read | wanted |
| Tucker2004 | Tucker, P. G., Rumsey, C. L., Spalart, P. R., Bartels, R. E. & Biedron, R. T. (2004). Computations of wall distances based on differential equations. AIAA Paper 2004-2232 | https://ntrs.nasa.gov/citations/20040082254 | prior_art (Principle 2-D/3-D BEFORE): read in full; harmonic multi-wall d̃, solid-angle d̃ | open NTRS (upload) |
| LaunderReeceRodi1975 | Launder, B. E., Reece, G. J. & Rodi, W. (1975). Progress in the development of a Reynolds-stress turbulence closure. J. Fluid Mech. 68, 537-566 | doi? | prior_art (Principle 2-D/3-D BEFORE): solid-angle wall function via Tucker2004 | wanted |
| Granville1987 | Granville, P. S. (1987). Baldwin-Lomax factors for turbulent boundary layers in pressure gradients. AIAA J. 25(12), 1624-1627 | doi? | prior_art (Principle 2-D/3-D BEFORE): via Sakowski1992 | wanted |
| Rahman2015 | Rahman, M. M., Agarwal, R. K., Lampinen, M. J. & Siikonen, T. (2015). Wall-distance-free version of Spalart-Allmaras turbulence model. AIAA J. | 10.2514/1.J053865 | prior_art (Principle 2-D/3-D BEFORE): abstract only | wanted |
| GessnerEmery1981 | Gessner, F. B. & Emery, A. F. (1981). The numerical prediction of developing turbulent flow in rectangular ducts. J. Fluids Eng. 103, 445-453 | doi? | prior_art (Principle 2-D/3-D BEFORE): 3-D duct length-scale model, abstract only | wanted |
| Goldberg1986 | Goldberg, U. C. (1986). Separated flow treatment with a new turbulence model. AIAA J. 24(10), 1711-1713 | doi? | prior_art (Principle 2-D/3-D BEFORE): backflow model, record only | wanted |
```

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Baldwin & Lomax 1978 with Visbal & Knight 1984 fixes (field-quantity algebraic closure for 2-D/3-D separated flow), plus the harmonic multi-wall distance of Launder, Reece & Rodi 1975 / Tucker et al. 2004
difference: the Principle's stress-ratio power, turbulent edges as harmonic surfaces with the wall kappa, (r/R)^q, and one frozen constant set across walls, free shear and separation, all in pointwise form; not found published
would_change: a published pointwise algebraic closure that uses a local stress ratio and turbulent-edge distances together in 2-D (e.g. inside Degani-Schiff 1986, Goldberg 1986 or Gessner-Emery 1981, none read) would lower it to N1
```

Sub-ratings: field-quantity generalisation of an algebraic profile closure, N0 (Baldwin–Lomax); harmonic multi-wall distance, N0/N1 (LRR 1975, Tucker 2004); local stress in the damping, N1 (Visbal & Knight); a threshold-free local edge criterion, not found (N2 at most at this depth).

**What I could and could not check**
- **Hung & Buning corner distance:** the formula is from memory and unverified; Hung's TM names the "modified distance" but does not give it.
- **Baldwin–Lomax constants:** they come from a secondary source (CFD-Online). The original AIAA 78-257 paper was not read, and no open copy was found.
- **Scanned NTRS PDFs:** the three primaries were read from page images. The downloaded copies are in the tool-results cache under `/root/.claude/projects/-home-user-transition-research/cccca51f-ddb0-5e96-a810-1944a2b19de5/tool-results/` (Tucker 2004 is `webfetch-1797630963309-4mv1nw.pdf`, Sakowski 1992 is `webfetch-1797630913144-mcozyw.pdf`, Hung 1986 is `webfetch-1797630887777-29phr3.pdf`), ready for the Drive upload.
