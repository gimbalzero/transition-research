# Do we hold a second flow whose stress falls fast from the wall?

*Nadia, for Clara and Ada, 2026-12-23. Stage 1: a list from READMEs, file and column headers.* **No profile opened, plotted or computed.** Purpose: a second case beside the [thin cylinder](../../../data/thin_cylinder_neves1992/README.md) (stress at y⁺ 30: 0.56 and 0.41; not yet judged).

> **Note by Clara, after the [ruling](../judge/thin_cylinder_reading_audit.md):** the cylinder's length is "the same within about 0.1 to 0.15" as in the channel at 182, and which channel is its right partner is open. So the contrast in remark 2 doesn't decide anything, and the line at the end would need a like-for-like V (version 1 there minus version 1 in the channel at 182) and a new signature before use. Decided: the bumps stay closed.

## Answer

**No clean one.** Of the 1-D flows we hold, none off the rows has both profiles and a stress that falls that fast. Two 2-D flows with an accelerated stretch are **doubtful.** The sink flow would have been right, but we hold no profiles, and every K we hold is a row.

## The list

`p⁺ = (ν/ρu_τ³) dp/dx`, negative when accelerating. "Row" compares equations and inputs with `frozen_inputs.json`.

| Flow, source | Why the stress falls; exact balance | Conditions | Shear and stress columns | Against the rows | What else changes | Verdict |
|---|---|---|---|---|---|---|
| **Sink flow,** Spalart 1986 | acceleration; `τ⁺ = 1 - k∫₀^{y⁺}(1 - f²)dy⁺`, f = U/U_e, k = K(C_f/2)^{-3/2} = -p⁺ | p⁺ about -0.012 and -0.018 at K 1.5 and 2.5·10⁻⁶; roughly τ⁺(30) 0.7 and 0.6 (my estimate from README values) | **none:** Re_θ, H, C_f only | K 1.5, 2.5, 2.75·10⁻⁶ are **all rows** | near relaminarisation | **out,** twice |
| **Converging-diverging channel,** Laval & Marquillie, DNS | acceleration up the bump; `τ = τ_w + y p_x + ∫(U U_x + V U_y)dy` + normal-stress term | Re 12600, Re_τ about 600 at inlet; p⁺ on the slope not stated | U, V, all stresses, gradients, computed separately; first point about 0.02 wall units off the wall at inlet conditions (README's grid) | different flow, no row | convection; history; wall curvature; bump grows and shrinks Re_τ | **doubtful** |
| **Gaussian bump,** Uzun & Malik, DNS | same | Re_L 2·10⁶; field from x/L -0.2, crest at 0; p⁺ not stated | U, V, stresses, near-wall points; averaging not stated | different flow | same, and slight density changes | **doubtful,** second choice |
| Hump, Uzun & Malik, LES | same | columns from x/c 0.6; one at -2.0 | yes | different flow | accelerated front part **not held** | out |
| Separation bubble, Coleman 2018 | outer suction and blowing | README: no upstream acceleration | yes | different flow | separation history | out |
| Wall jet, Karlsson et al., LDV | convection: stress must pass zero below the velocity peak | x/b 100: peak at y⁺ about 290 (header values) | U and uv, measured apart; near-wall quality not stated | different flow | outer layer mixes in; growth | **out: falls too slowly** near y⁺ 30 |
| Annuli, Orlandi 2025; Wang 2026; Zhao 2026 | geometry; `τ = -Gr/2 + C/r` | inner radius small enough in some | **none:** wall values only | Orlandi's are rows; others the same flow elsewhere | second wall | out: no profiles |
| Curved channels, Rome | geometry; `τ = a + b/r²` | r_c/H 3 to 40, Re_b 5000 to 87000 | not opened (closed to me) | Re_b 87000 are rows | curvature acts on the eddies directly | out |
| Couette-Poiseuille, stressed wall | `τ⁺ = 1 - y⁺/y₀⁺`: a channel of half-height y₀ | - | in some sets | KKH, CPQS, Corenflos, Cheng are rows; Zhang 2024 has no profiles | moving wall | out |
| Square ducts | side walls and secondary flow; not a function of y alone | Re_τ 150 to 1055 | fields | different flow, 3-D | corners | out, 3-D parked |
| Supersonic channel, pipe, duct | total stress is linear in y | - | yes | channel and pipe are the rows' flows | density | out: no faster fall |
| Rotating pipe and channels | same straight stress line as without rotation | - | - | - | rotation | out: no faster fall |
| Low-Re channel, Iwamoto, Re_τ 109 | `τ⁺ = 1 - y⁺/Re_τ` | τ⁺(30) = 0.73 | both, independent | the channel rows' flow, nearest row 41% away | low Re_τ itself; centre close by | **not a new case:** calibration flow, read already |

*Named, not opened:* the sealed set (it holds a suction layer and a sink flow, by SPEC section 9), the injection flow, stationary shear, everything parked for 2-D and 3-D.

## Is the question well put? Two remarks

1. **"The stress falls" never comes alone.** Geometry also lets the eddies spread around the wall; acceleration brings convection, and nearly laminar behaviour when strong. A second flow can show that the cylinder's result isn't special to it, not that the stress is irrelevant.
2. **We already hold a contrast.** By the pages, in the channel at 109 the stress at y⁺ 30 is 0.73 and the length is shorter than at 182. On the cylinder the stress is lower still and the length isn't shorter. If both stand, the stress at the same height can't be what sets the length. But the two also differ in Re_τ (109 against 214 and 239) and in the opposite wall.

## If the doubtful one is wanted: a line, written before any value

Converging-diverging channel, lower wall, uphill side only. **First a gate from the surface files alone** (`statistics_streamwise.dat`), no profile: a station counts only if p⁺ is below -0.012 and Re_τ, from the local C_f and height, is above 180. No such station: stop.

`L` = mean over y⁺ 15 to 30 of ln(l/l of the channel at 182), as for the cylinder; `V` = the same for version 1's length at the measured stress. Data error taken as 0.05 (nothing is stated at source; the size at which codes differ in a channel). The stress at y⁺ 30 must be below 0.7 and V below -0.15, or the station says nothing.

| Outcome | If |
|---|---|
| speaks for the cylinder's statement | L above -0.05 |
| speaks against it | L at or below V + 0.05 |
| undecided | between, or stations disagree |

**It could refute better than support.** Eddies arriving from the flat part, where the stress fell less, are longer than local ones, so history alone gives "not shorter". A pass would be weak evidence, and I'd say so beforehand. *My advice:* not worth stage 2 unless the judge finds the cylinder wanting in a way this flow could mend.

**README values that stand in this page:** sink flow C_f, Re_θ and H (through p⁺); wall jet u_τ, ν and peak height at x/b 100; the cylinder's stress ratios. Statements on accuracy near the wall for the two bumps come from their READMEs' grid notes; their resolution in wall units on the slope isn't stated.
