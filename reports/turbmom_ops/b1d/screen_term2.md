# Screen S-TERM2: result

Plan: [screen_term2_plan.md](screen_term2_plan.md) (committed before any model term was evaluated). Script and output:
[term2_scripts](term2_scripts) (not replayed in CI: the source reserves its rights, so its numbers are not in the repository). Data:
[rotating_channel_budgets_kasagi](../../../data/rotating_channel_budgets_kasagi/README.md), not our rows' simulations.
Screen-grade, diagnosis only: nothing solved, nothing fitted.

## Answer
**By the plan's lines the data can't say which term fails on the stable rotating wall.** No term is named, and "none
fails" is not met either.

| Term | size (line: 0.25) | largest same-sign component | uv: Delta in WL1, WL5 |
|---|---|---|---|
| pressure | 0.15 | uv | +0.27, +0.15 |
| turbulent transport | 0.06 | uu | +0.14, -0.13 |
| dissipation anisotropy | 0.04 | ww | +0.03, -0.03 |

Delta is (model - simulation)/eps on the stable wall minus the same in the plane channel, median over y/h 0.1 to 0.3.

## What is behind "can't say"
- **The two Reynolds numbers disagree** in the large entries: pressure on uu is +0.47 (WL1) and -0.34 (WL5); transport
  on uu is +0.06 and +0.45.
- **The plane channel itself moves by as much.** WL8 minus WL7, no rotation in either, changes the pressure term's e by
  up to 0.24 and transport's by 0.13. A rotation effect below about 0.25 cannot be told from this.
- **Dissipation anisotropy changes little** on the stable wall (every median within 0.17). That is below the line's
  size but above its 0.10 for "not at fault", so it is not cleared by the plan's rule.

## Seen, not claimed
- The pressure term drains the shear stress more on the stable wall than in the plane channel in both cases (+0.27 and
  +0.15). The sign agrees with the model's low friction there. WL1 has it at all four stations (+0.26 to +0.32); WL5
  has -0.17 to +0.20. It is below the line, and the control difference for this entry is 0.10.
- The dissipation-rate equation's imbalance on the simulated eps moves by -0.06 and +0.05 of Ce2 eps/T: no sign of a
  change with rotation, at these stations.
- Pressure wall (not judged): changes in transport and pressure on uu and vv up to 0.54.

## What would decide it
Budgets at more than one rotation rate at one Reynolds number, with a non-rotating case **at that same wall's friction
Reynolds number**, and at the Reynolds
numbers and rotation rates of our rows (Brethouwer's, Re_b 30000 and 31600). See the owner list below.

## Not found free; for the owner to ask for, if wanted
| Source | What is needed |
|---|---|
| Brethouwer, G. (2017). Statistics and structure of spanwise rotating turbulent channel flow at moderate Reynolds numbers. J. Fluid Mech. 828, 424-458 | the Reynolds stresses and their budgets (all terms) by wall-normal position, for the cases at Re_b 20000 and at 30000 to 31600, including Ro 0 |
| Brethouwer, G. (2022). Turbulent flow in curved channels. J. Fluid Mech. 931, A21 | the budgets of the four stresses for the curved cases (stresses are already held) |

No data file with these was found for either paper; nobody was contacted. The search was not exhaustive. No component budget for a rotating pipe was found.
