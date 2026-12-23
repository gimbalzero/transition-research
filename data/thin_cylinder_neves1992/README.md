# Axial turbulent flow along a thin cylinder: turbulent shear stress (digitised)

**Use: diagnosis and refutation only.** Not a benchmark flow and **not** on the calibration list of `b1d/SPEC.md` section 9: no constant or form may be set or chosen on it.

Source: Neves, J. C., Moin, P. & Moser, R. D. (1992). *Numerical study of axial turbulent flow over long cylinders.* Report TF-54, Thermosciences Division, Department of Mechanical Engineering, Stanford University; journal version J. Fluid Mech. 272, 349 (1994), not read.
Open copy: <https://web.stanford.edu/group/tfsa/TF_reports/TF-054_Neves.pdf>, read 2026-12-23 (chapter 3, pages 27 to 38, and section 2.1). The PDF is not committed; only values read from figure 3.6 are here.

**Flow.** Direct simulation between a cylinder of radius a and a stress-free outer edge at a + δ, driven by a mild pressure gradient: a model of a boundary layer without growth. It has **one** wall, so it isn't an annulus between two walls.

| Case | δ/a | Re_τ = u_τ δ/ν | a⁺ | C_f |
|---|---|---|---|---|
| plane channel (Kim, Moin & Moser 1987), shown by the source | 0 | 180 | - | 0.00604 |
| `a43` | 5 | 214 | 43 | 0.00807 |
| `a21` | 11 | 239 | 21 | 0.00987 |

**Exact total stress** (the source's equation 3.2.1, written out): τ⁺ = (a/r) [(a+δ)² − r²] / [(a+δ)² − a²]. The source shows that the computed stress lies on it.

**Three readings of figure 3.6.** The one to use is the **blind** one.
| Reading | By | File |
|---|---|---|
| **blind** | someone given only the two page images, no number of ours, no repository (the page's own caption and text were visible) | `blind_reading.csv`, `blind_reading.py` (needs pages 60 and 53 of the PDF at 400 dpi as `figA-060.png`, `figB-053.png`) |
| first | whoever looked for the source, knowing version 1's fault | `neves_fig3_6.csv`, `digitize.py`, `digitize.log`. Superseded: its channel at y⁺ 10 is 0.03 too low, and its "corrected" column is withdrawn |
| second | a colleague who knew the first | `second_reading.csv`, `second_reading.py` (checked against the first in `validation/turbmom_neves_check.py`) |

From y⁺ 15 to 40 the blind values lie within 0.008 of the first reading's. `length.py` turns the blind values into mixing lengths (`length.log`): S⁺ = τ⁺ + ⟨uv⟩⁺, l⁺ = √(−⟨uv⟩⁺)/S⁺.

The three agree as readings of one printed figure; they aren't three confirmations of the flow.

**Result, blind reading, mean over y⁺ 15 to 30, in ln** ([judge](../../reports/turbmom_ops/judge/thin_cylinder_reading_audit.md): upheld with limits)
| | against a channel at Re_τ 182 | against a channel at Re_τ 5186 | stress at y⁺ 30 (channel at 182: 0.84) |
|---|---|---|---|
| radius 43 | +0.03 | −0.12 | 0.56 |
| radius 21 | 0.00 | −0.15 | 0.41 |

The two comparisons are always quoted together: which channel is the right partner is open. **Wording for others, verbatim:**
> "In one 1992 simulation of flow along a cylinder (radius 21 and 43 wall units, one wall, stress-free outer edge), the mixing length at equal y+ from 15 to 30 is the same, within about 0.1 to 0.15 in ln, as in a plane channel at Re_tau 182, and probably shorter, by roughly 0.1 to 0.15, than in a channel at high Re_tau. The total stress at y+ 30 is 0.41 and 0.56 of the wall value, mostly because it spreads over a larger area. Which channel is the right partner is open. The eddy viscosity is lower than in the channel."

**How good it is: about ±0.1 to 0.15 in all** (the judge's estimate; the sampling part isn't known)
- *Reading error of the stress,* about ±0.003 (2 sigma, the reader's estimate; the judge finds it slightly tight): moves the mean by 0.02 to 0.03, mostly the same way at every height.
- *The figure against itself:* its plane channel lies 0.015 to 0.018 below Lee & Moser's at Re_τ 182. The cause isn't known. If the cylinder curves were low by the same amount, their lengths would be 0.12 to 0.16 **longer.** "Not shorter" is safe against this one error only, not against the others.
- *The simulation:* averages over 2.5 and 2.1 δ/u_τ, with two to four streaks around the cylinder; no statistical error stated. For scale, 3% in the turbulent stress moves the mean by 0.10 to 0.12.
- *Second figure* (mean velocity, blind reading): gain of U⁺ from y⁺ 15 to 30 is 2.50 ± 0.09 and 2.15 ± 0.10 at radius 43 and 21; the stress figure as first read gives 2.56 and 2.22. Same simulation, so it doesn't test the sampling error. The reader notes that the dotted log line in that figure lies up to 0.5 above its own caption formula.
- *The source against itself:* at radius 21 the edge velocity in its table (14.3) is about 2% above its figure. If that is an error of the friction velocity, it enters the stress twice.
- *Experiments* quoted by the source disagree with it near the wall; its conclusions attribute this to their much larger a⁺. It also mentions measurement difficulties.
- *Range:* y⁺ 10 to about 40 only.
