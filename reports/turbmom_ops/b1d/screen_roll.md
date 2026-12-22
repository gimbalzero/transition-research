# Screen S-ROLL: result

2026-12-22. Screen-grade, not evidence. [Plan](screen_roll_plan.md) with the lines, committed before any number;
[script](screens/screen_roll.py), [output](screens/screen_roll_output.txt).

**Verdict: killed by its second line, narrowly.** Rolls would grow on the published model's own mean flow, and they could repair the
concave wall, but they leave the convex wall's error where it was, or slightly larger.

| r_c/H | λ0 (below 1: grows) | Convex change per unit of concave change | Error before, convex / concave | Convex error with the concave wall repaired |
|---|---|---|---|---|
| 40.5 | 0.314 | +0.011 | +8.1% / −8.1% | +8.2% |
| 20 | 0.224 | +0.054 | +3.3% / −7.7% | +3.8% |
| 10 (not judged) | 0.205 | +0.087 | −4.4% / −5.5% | −4.0% |

- First line (existence): passed at both judged points. Second line (convex error larger than before): fires at both. The margin is
  small, 0.1 and 0.5 points, so the useful reading is "no effect on the convex wall", not "makes it worse".
- Independently of that line, the condition for keeping it (convex error below 5% at both) fails at 40.5 by a wide margin.

**What it suggests, not shown:** with this background, two things are missing on curved walls: large-roll transport on the concave side and a
stronger calming on the convex side. The first alone does not give both. A stronger response of the background itself would also
move both walls the right way, and this screen does not tell the two apart.

**Limits.** Linear mode shape; one mode; ν_b held fixed when the roll stress is added; amplitude set from the simulation, so the last
column is not a prediction; curvature left out of the viscous terms; nothing here concerns rotation or plane Couette.

**Numerical repair, disclosed.** The first run (100 and 130 points) differed by 6% in λ0, so by the plan it gave no verdict
([first output](screens/screen_roll_output_first.txt)). The operator was regrouped so that the kinked viscosity is not differentiated, and
the points raised to 130, 200 and 280, which agree to 0.1%. The lines were not touched; both runs give the same reading.
