# The rule's power law at the wall (screen-grade, asked by the owner, 2026-12-23)

Script `validation/turbmom_v2_wall_power.py` and its log. **Exploration, never evidence for a result.**

**Question.** No slip and continuity give −uv ~ y³ at a smooth wall. Version 1 has l = κ y (y⁺/A), so −uv ~ y⁴. Is that why friction is too high in slow channels?

**Line, written before the run:** a lead if the right power, with its damping length refitted to the same high-Re offset, removes at least half of version 1's excess at
Re_τ 109 (+8.3%) and 150 (+2.9%); otherwise ruled out as the main cause.

| | Re_τ 109 | Re_τ 150 |
|---|---|---|
| change of friction at the same flow rate, D = (1 − exp(−y/63))^(1/2) | +4.0% | +2.5% |
| the same, D = (1 − exp(−(y/72)^1.5))^(1/3) | +2.4% | +1.3% |

**Ruled out as the main cause, for these two forms.** Both raise the friction, the wrong way.

- The defect is real: power 3.99 against 3.03 and 3.04 in the simulations at 182 and 543. It gives too little stress below y⁺ about 4. Putting the simulation there changes friction by about +0.1%.
- Too much stress sits from y⁺ about 5 to 20 (182: 0.421 against 0.354 at y⁺ 10). Simulation below y⁺ 15 in place of the rule: −5.1% at 182, −2.3% at 543 (first-order estimate at the same flow
  rate). At 182 and 543 the rule's friction is close, so other errors further out offset part of this. These numbers are a location, not a repair or a target.
- Both forms have a stress coefficient of 0.0022 to 0.0026 against 0.0008 to 0.0010 measured: a form with one length can't have the right power, the right coefficient and the right offset at once.
  A form with a second length was not tried.

Limits: version 1 was solved at 182 and 543, twins of channel and open-channel calibration rows, declared; the two new forms only at 109 and 150. While searching, the row guard stopped one solve of a new form at Re_τ 165,
0.5% from annulus row 28; its bulk Reynolds number was printed, no target was compared. Grids of 4001 and 8001 points agree to 0.01%. Count: 2 forms on 2 flows, and 2 readings.
