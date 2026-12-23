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

`neves_fig3_6.csv`: −⟨uv⟩⁺ at y⁺ 10 to 40, reading error, exact stress. `digitize.py` makes it and prints `digitize.log`. The shear follows from S⁺ = τ⁺ + ⟨uv⟩⁺, the mixing length from √(−⟨uv⟩⁺)/S⁺.

**How good it is**
- Reading error 0.006 to 0.010 in stress. At y⁺ 40 the shear is a small difference of two numbers, so the length is loose there. Best between 15 and 30.
- *A check inside the figure:* its plane channel lies 2 to 13% below Lee & Moser's at Re_τ 182. Whether that is the plot, the old simulation or a shift of the axis isn't known. So every result is given twice: as read, and with the same factor put on the cylinders ("corrected"). The truth probably lies between.
- *Second figure:* U⁺ at y⁺ 40 less U⁺ at 10, read by eye from the source's figure 3.1: 5.3 and 4.4 for `a43` and `a21`; from the shear here 5.2 and 4.5.
- Averages cover 2.5 and 2.1 δ/u_τ, short by today's standard. No statistical error is stated. Experiments quoted by the source disagree with it near the wall; the source blames the measurements there. Structures that cross the cylinder aren't represented.
