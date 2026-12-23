**Prior-art check, BEFORE: nonlinear rapid pressure-strain models for the 1-D rows. Rating N0.** Nothing was committed or changed.

**Two statements in the record conflict with the literature**
- Cubic rapid terms have been run in the rotating pipe: Pettersson, Andersson & Brunvoll 1997, with the FLT and Ristorcelli-Lumley-Abid (RLA) models. The map says "Quadratic: unknown", and the audit says quadratic terms are untested there.
- RLA has also been solved in 1-D for the rotating channel, rotating Couette, plain channel and plain Couette (Pettersson & Andersson 1997).

**Table** (R = -2Ω/S in the papers' sign; your R = -1 is their Ω/S = 0.5)

| Model | Full form with all constants, open? | Fitted to; rotation? | Walls as published | Known failures |
|---|---|---|---|---|
| Fu-Launder-Tselepidakis (FLT), 1987, cubic | **Yes:** ICASE 89-43 [(NTRS 19890018606)](https://ntrs.nasa.gov/citations/19890018606), pp. 5-6, eqs 25-27 | not found | elliptic relaxation in the pipe test | restabilises at Ω/S ≈ 0.39; fails in pipe at high Re |
| RLA 1995, cubic, variable coefficients | **Yes:** [Pettersson thesis](https://www.osti.gov/etdeweb/servlets/purl/328151), Paper IV appendix, journal pp. 273-274 (PDF pp. 117-118) | not established; built with a rotation limit (frame indifference in 2-D turbulence) | elliptic relaxation | fails in the pipe |
| Craft-Launder TCL, cubic | **Not found** | not found | unverified | not found |
| Johansson-Hallbäck 1994; Sjögren-Johansson 2000 | **Not found.** [Grundestam thesis](https://www.mech.kth.se/thesis/2006/phd/phd_2006_olof_grundestam.pdf) pp. 21-22 gives only their mean-rotation terms | JH: rapid distortion theory (snippet) | SJ: no damping functions (Grundestam p. 21) | JH weak in rotation-dominated flows (snippet); SJ-derived algebraic model can be singular |
| Girimaji 2000 | **Not found** | not found | not found | not found; that it is linear in b with variable coefficients is unverified memory |
| Speziale-Younis-Berger 2000 | **Not read** (no open repository copy) | not read | Gibson-Launder damping or Durbin ([CTR 2000](https://web.stanford.edu/group/ctr/ResBriefs00/poroseva.pdf)) | - |

SYB's "quadratic" model is SSG, as CTR 2000 describes it. SSG is quadratic in the **slow** term only, so it is outside this class.

**Homogeneous shear with rotation (FLT only, ICASE 89-43 Table 2)**

| Ω/S | b11 | b22 | b12 | SK/ε |
|---|---|---|---|---|
| 0 | 0.214 | -0.148 | -0.144 | 7.28 |
| 0.25 | -0.134 | 0.200 | -0.160 | 6.54 |
| 0.5 | -0.151 | 0.061 | 0 | infinite |

Energy decays at zero absolute vorticity. No rotating-shear numbers found for the others.

**Rotating pipe** (Paper VI; Re_b 5300 unless stated)
The table header reads λ/λ(N=0), but the text says friction falls, so I read the values as the inverse ratio.

| N | reference | IP | SSG | FLT | RLA |
|---|---|---|---|---|---|
| 0.32 | DNS 1.11 | 1.16 | 1.18 | 1.04 | 1.05 |
| 0.61 | DNS 1.22 | 1.58 | 1.64 | 1.20 | none |
| 0.5 (Re 20000) | experiment 1.20 | 1.30 | 1.33 | fails | fails |

- **Swirl:** FLT stays near solid-body rotation; RLA at N = 0.32 moves the wrong way; SSG is best.
- **Cubic models:** both "fail completely" at Re 20000. The authors blame the pressure term combined with the dissipation-tensor model.
- **u_θ u_z:** all models give it negative, like Imao's experiment; the DNS gives it positive. Check this against condition 5.
- **SYB runs (CTR 2000):** the quadratic model gives better swirl than linear ones; its u_θ u_z looks too large on Fig. 7. Stress models there laminarise at N = 1 or fail to converge for some (N, Re).

**Rotating channel (RLA, Re_τ 194), pressure wall u_τ/u_τ0, model/DNS**
Ro 0.01: 1.002/1.023; 0.05: 1.187/1.140; 0.10: 1.204/1.185; 0.20: 1.205/1.217; 0.50: 1.206/1.207.
The stable wall is shown only graphically; wall-normal intensity there is substantially low for Ro ≤ 0.10.

**This is not blind to rotation.** The dissipation equation carries an added Coriolis term, adjusted for this flow (α1 = 0.25).

**Couette, curved, plain**
- Rotating Couette, RLA in 1-D: friction deviations 0.8 to 11.9%. With resolved rolls (Paper V), u_τ/u_τ0 is 1.246 against 1.298 and 1.324 against 1.304 at |Ro| 0.1 and 0.2.
- Plain channel and Couette, RLA: generally good; the log-law level is somewhat low at higher Re, and streamwise intensity is severely low at Re 114000.
- Curved channel with a nonlinear rapid term: not found. Pettersson's curved runs used linear models.

**Which is most ready to restate (facts, not a recommendation)**
- RLA has complete formulae and published 1-D solutions on the most row types.
- FLT is far shorter and also complete.
- Neither did as well as SSG in the pipe.
- Both come with their own length-scale and dissipation constants (Paper VI Table 1 differs by model), so "one set" has to be declared.

**Not found (low to medium confidence)**
- One frozen set of any of these over all the 1-D rows.
- RLA or FLT in the rotating pipe with another wall treatment or scale equation.
- RLA on the rotating channel without the Coriolis dissipation term.
- A nonlinear rapid term on the curved channel.
- A TCL rotating pipe. TCL literature is the weakest part of this search.

**Read**
- **In full (3):** Pettersson Papers IV and VI; Poroseva et al. 2000.
- **In part:** ICASE 89-43 (pp. 3-9, tables, figures); Speziale 1991 review (pp. 124-133, 137-148); Grundestam thesis (summary chapters only; its papers are not in the file); Pettersson thesis (selected pages of the summary and Paper V); Ristorcelli ICASE 96-66 (first 18 pages).
- **Snippet only:** JH, SJ, Girimaji, TCL.

**Papers to register** (`papers.md`)
```
| PetterssonReif1997thesis | Pettersson, B. A. (1997). Near-wall turbulence modelling of rotating and curved shear flows. Thesis, NTNU (Papers IV, V, VI) | https://www.osti.gov/etdeweb/servlets/purl/328151 | prior_art (nonlinear RSM): Papers IV, VI read | open |
| PetterssonAndersson1997 | Pettersson, B. A. & Andersson, H. I. (1997). Fluid Dyn. Res. 19, 251-276 | 10.1016/S0169-5983(96)00039-1 | prior_art: RLA formula, rotating channel and Couette | open (in thesis) |
| Pettersson1997TSF | Pettersson, B. A., Andersson, H. I. & Brunvoll, A. S. (1997). 11th Symp. Turbulent Shear Flows | in thesis above | prior_art: rotating pipe FLT, RLA | open (in thesis) |
| Poroseva2000 | Poroseva, Kassinos, Langer & Reynolds (2000). CTR Annual Research Briefs, 279-290 | https://web.stanford.edu/group/ctr/ResBriefs00/poroseva.pdf | prior_art: read | open |
| Grundestam2006thesis | Grundestam, O. (2006). PhD thesis, KTH | https://www.mech.kth.se/thesis/2006/phd/phd_2006_olof_grundestam.pdf | prior_art: summary chapters | open |
| Ristorcelli1996 | Ristorcelli, J. R. (1996). ICASE 96-66 | https://ntrs.nasa.gov/citations/19970004242 | prior_art: first 18 pages | open NTRS |
| RistorcelliLumleyAbid1995 | J. Fluid Mech. 292, 111-152 | doi? | prior_art: not read | wanted |
| FuLaunderTselepidakis1987 | UMIST report TFD/87/5 | none | prior_art: via ICASE 89-43 | wanted |
| JohanssonHallback1994 | J. Fluid Mech. 269, 143-168 | 10.1017/S0022112094001515 | prior_art: snippet | wanted |
| SjogrenJohansson2000 | Phys. Fluids 12, 1554-1572 | doi? | prior_art: snippet | wanted |
| Girimaji2000 | J. Fluid Mech. 422, 91-123 | doi? | prior_art: snippet | wanted |
| CraftLaunder2001 | Craft & Launder, Flow Turbul. Combust. 66 (pages unverified) | doi? | prior_art: snippet | wanted |
```
Already registered: `SpezialeGatskiMhuiris1989` (now holds the FLT formula) and `Speziale1991ARFM`. `Speziale, Younis & Berger 2000` (10.1017/S002211209900751X) stays wanted.

Saved copy of the Pettersson thesis, for filing: `/root/.claude/projects/-home-user-transition-research/94779f4e-346d-5186-8c67-e4739b4cfb55/tool-results/webfetch-1798009963262-c5twjl.pdf`

```
NOVELTY
stage: before
rating: N0
confidence: medium
depth: standard
read_in_full: 3
nearest: Pettersson & Andersson 1997 and Pettersson, Andersson & Brunvoll 1997 (RLA and FLT solved in 1-D rotating channel, Couette and pipe)
difference: none for adopting and testing a published model; one frozen set over every 1-D row was not found (that aim alone would be N2)
would_change: nothing found would raise it for the models themselves; a published all-flow validation of one of them with one set would make the aim N0 too
```

Sources are linked in the table and register lines above; those without a link were not opened.
