# How does a mean shear change the memory of swirls? (Clothilde, 2026-12-27)
**Answer in five lines**
1. **Single swirls, three sizes, two speeds: the first-order change of the xy part of the answer lies on form 1c's side of all three round-partner ways, in both sets.** In the direction reading the fluid lies below 1c and "size", on the side away from 1c. **No way tried gives both. No cause is shown.**
2. Whether the size of the xy change is 1c's is **undecided** in all six by the frozen marks. 1c isn't settled in its age step; settling it raises chi, so the change may be more than one and a half times 1c's in the two larger sizes.
3. Area under the answer up to age 0.48: **0.2% smaller** at S = 0.5 (set A, three sizes, intervals 0.18 to 0.24%), not checked for step, grid or S.
4. **Trios: no answer.** The reading counted carrying by large swirls as forgetting (found by Dashiell, confirmed here), so set B was stopped before it began. A repaired reading missed its gate with shear.
5. By symmetry, exact: on a flow that is round when the swirl is born, the memory averaged over all directions doesn't change at first order in the shear.

**Label:** PROVISIONAL, small box, round flow at birth, S = 0.5, ages up to 0.48, two low speeds. Plan judged before the run ([gate](../../judge/memory_under_shear_measured_gate.md)), result after it: **upheld with limits** ([audit](../../judge/memory_under_shear_measured_audit.md)). The lines above are the audit's wording.

## What was done
The exact equations in Dashiell's stirred box. At one moment every field gets a small nudge and, in two copies, a shear +S and -S. Half the difference of the copies is the first-order change. It is set against form 1c without its cap and against three ways that keep the partners round: "size" (linear motion alone), "fresh" (what the shear makes starts its own age) and "label" (forgetting by the size at birth). All at the clock that matches the fluid's unsheared curve.

## Numbers: area of the reading over the unsheared area, per unit shear
chi = 0 is "size", 1 is 1c ([frozen reading](sanalyse.log), [all ways](after_direction.log)). The 1c columns and chi are screen-grade digits.
| Set, waves | xy: fluid | size | label | 1c | chi, interval widened by the plan | direction: fluid | size | label | 1c |
|---|---|---|---|---|---|---|---|---|---|
| A, 2.5 to 5 | -.0191 | -.0320 | -.0294 | -.0244 | 1.71 (1.23 to 2.17) | .0185 | .0211 | .0158 | .0228 |
| A, 5 to 8 | -.0130 | -.0292 | -.0271 | -.0185 | 1.51 (1.18 to 1.84) | .0173 | .0207 | .0166 | .0225 |
| A, 8 to 12.7 | -.0137 | -.0274 | -.0262 | -.0157 | 1.17 (0.81 to 1.55), weak | .0193 | .0219 | .0194 | .0233 |
| C, 2.5 to 5 | -.0193 | -.0319 | -.0286 | -.0236 | 1.53 (1.10 to 1.94) | .0183 | .0215 | .0150 | .0233 |
| C, 5 to 8 | -.0129 | -.0289 | -.0261 | -.0170 | 1.34 (0.97 to 1.73) | .0162 | .0208 | .0151 | .0228 |
| C, 8 to 12.7 | -.0120 | -.0268 | -.0248 | -.0133 | 1.10 (0.69 to 1.51), weak | .0181 | .0207 | .0168 | .0223 |

The sizes of one set share their windows: this is two independent sets, not six tests. "Weak": the second word is won or lost by less than 0.05.

## Two weak points; they change no word
- **1c's age step.** "Size" is settled. 1c's change is still 1, 3 to 5 and 6 to 10% short in the three sizes ([log](after_step.log)), over our 2% limit for the smaller two. The audit's still finer step agrees.
- **The direction reading** is 12 to 29% below 1c and "size", and the gap grows with age from 1 to 3% at the first lag. "Label" meets it in four of six but fails in the xy part. A loss in the measurement isn't excluded; no check points to one. An equal loss in the xy part leaves the first word standing.

## What it doesn't say
That 1c describes the change under shear as a whole, or that lopsided partners are the cause; that 1c's size is right or wrong; that shear leaves the length of memory alone in general. Nothing on trios, ages beyond 0.48, strong or lasting shear, lopsided birth, the cap, the source, walls, high speed or stress. No number here enters an equation.

## What failed, what was assumed, what wasn't checked
- Production limits met: dissipation over stirring 0.98 and 1.04, k_max eta 1.51, all finite. The paired checks passed; they cover the xy part. Intervals rest on 20 and 16 groups and are somewhat too narrow.
- Slips of mine: a first version of 1c left out the partners' own exchange; the first test of the analysis passed on an empty set; the trio fault got past my checks; and my draft printed two theories in the direction reading and left out "label", which the audit found.
- Not checked: a direction reading with shear *and* carrying against a known answer; whether anything similar is in print. Raw windows are in `setA.npz` and `setC.npz`, theory files in `theory/`; `tools/verify_logs.py` wasn't used.
