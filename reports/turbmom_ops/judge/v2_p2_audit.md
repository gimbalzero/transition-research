JUDGE REPORT  mode=AUDIT  item=v2 P2 outcome (section 6)  commit=67b9579c

VERDICT: **UPHELD WITH LIMITS**

The failure is real, reproduces exactly and follows from the frozen lines. Line 15a carries it. The 14a and 14b misses belong to this constant set, because they reverse with the held A1. So "so it isn't the fit" is wrong. The mechanism sentence under "What broke" is contradicted by committed simulation data.

## FINDINGS

**1. decides. The numbers reproduce, and the misses follow from the frozen lines.**
- `p2_lines.py lines`: output identical, line for line, to `p2_lines_output.txt` (128 s; I fetched the two Kasagi files, checksums match).
- `p2_lines.py fit`: same constants and same errors.
- I recomputed 15a separately on 400 cells, taking the strain from exact momentum instead of the runner's spline:

| 15a, % | Re_τ 1000 | Re_τ 5200 |
|---|---|---|
| fitted set | −6.43 | +1.36 |
| published set | −5.40 | −0.57 |
| simulation | +6.64 | +5.77 |

- I refined the wall cell with the grid (200, 400, 800 cells), which the runner does not do. Numerics are not the cause:
  - 14a stays 2.736 to 2.738.
  - The y⁺ 40 value stays −0.225.
  - 15a at 1000 stays −6.40 to −6.43.
- The stop rule (a miss of 14a, 14b or 15a closes P2) was written before the fit.

**2. decides. 15a fails whatever the three fitted constants are.**
- *Refits at equal quality.* I held A1 at 0.03 to 0.30 and refitted σ_ε and C_L. The sum of squares is 1.60 to 1.84, against 1.68 for the page's set. 15a at Re_τ 1000 is −4.5 to −14.6%.
- *Coarse scan.* 108 points inside the fit's bounds, of which 96 solved. None passes 15a.
- *Why.* The line allows at most 4 points between the two Reynolds numbers.
  - The model has 7.1 to 7.9 in the refits, and 6.6 to 8.8 when any one constant is moved (±15%; Cε1 and Cε2 ±3%). That includes the six pressure constants g1 to g5.
  - The simulation has −0.9.
- *Level against change.* The pressure pair can shift the level (g1 × 0.85 gives −0.9 / +6.9) but not remove the change. I moved constants one at a time only. Another pressure form is untested.

**3. decides (for lines 14). The pipe-channel miss does depend on the constants. The page says it does not.**

| A1 held at | sum of squares | 14a (3 to 9) | y⁺ 40 (positive) | κ (0.37 to 0.42) |
|---|---|---|---|---|
| 0 (the free optimum) | 1.51 | 1.45 | −3.0 | 0.394 |
| 0.065 (page) | 1.68 | 2.74 | −0.22 | 0.374 |
| 0.10 | 1.75 | **3.34** | **+0.68** | 0.368 |
| 0.20 | 1.84 | **4.37** | **+1.93** | 0.360 |

- Friction cannot tell these sets apart, yet 14a and 14b turn from miss to pass at A1 0.10. Line 10 then misses narrowly.
- The published set itself **holds** 14a (3.1%). So "the published constants do the same" is true of 14b only.
- *What stays true.* The fade is too strong in every friction-fitted set. At y⁺ 40 the best is +2.3 to +2.4%, against 5.2 to 7.7% in four simulation pairs (`pipe_against_channel_output.txt`).
- The miss as scored is earned. "The form cannot give condition 14" is not.

**4. limits. What the printed zero singular value was.**
- The page's guess is right. The three-constant fit ended at A1 = 3e-19, on its lower bound.
- The exact 0 is an artefact: the difference step is relative, so at zero it vanishes.
- With an absolute step the smallest value is 0.20 against 57 (0.35%), and 0.16% at the start. Both are below the 1% rule, so holding A1 was correct.
- The page has two rules for this case: "ends on a bound is a failed fit" and "hold A1". The runner applies the first only to the final fit. The free optimum also fails 14a, 14b and 15a, so the overall verdict does not depend on this.

**5. limits. The reading of what broke: the description is supported, the mechanism is not.**

*Supported: "the length answers a falling stress too strongly".*
- I solved the model's Couette flow and channel at equal Re_τ. Mean l/(κy) − 1 over y⁺ 60 to 100, without stress correction:

| Re_τ | model Couette | model channel | simulated channel |
|---|---|---|---|
| 1000 | +3.9% | −11.3% | +1.1% |
| 5200 | +4.2% | +0.4% | +4.7% |

- The model's drop is about three times the simulation's, and it is absent at constant stress. The result does not hang on the 0.639 power.

*Not supported: "energy and dissipation … follow the falling stress at once".*
- Change from Re_τ 5200 to 1000, mean over y⁺ 60 to 100, in 100·Δln:

| | stress −uv | energy k | dissipation ε | P/ε | shear |
|---|---|---|---|---|---|
| model, fitted | −7.3 | −7.9 | **−1.0** | +2.3 | +8.7 |
| simulation | −6.9 | **−28.8** | **−5.7** | −1.1 | +0.1 |

- It is the simulation's dissipation that nearly follows the stress. The model's hardly moves, and its energy moves too little.
- That sentence must not be cited as the broken assumption.

*Smaller points on the reading.*
- "Fits three of the misses", but only 16b and 15a are listed.
- "In Couette flow … the model is right" is too strong. 16a is a ratio to the model's own channel at y⁺ 5 to 15. No absolute length was scored, and section 5 records a −5% Couette friction miss.
- The −3.6 y/h estimate agrees in sign only. It would give about −23 points between the two Reynolds numbers; the model gives about −12.

*Smallest test that could refute it.*
- For the mechanism: the budget split above, on committed data. It has been done, and it refutes the wording.
- For the description: the Couette-channel comparison above. It survived.
- Still open: Couette flow also differs from a channel at the centre. Only a flow whose stress slope changes without the stress vanishing at the centre separates "slope" from "centre".

**6. limits. "The wall layer's" failure is not shown.**
- Where 15a is read (y⁺ 60 to 100), the blending weight α³ in the fitted set is 0.95 to 0.99. Wall blocking is almost off there.
- The miss sits where the homogeneous pressure term, the ε equation and the diffusion act. Which of them is responsible was not tested. An indirect effect from below was not excluded.

**7. limits. Order and process: clean, with one thing the repository cannot show.**
- *Order.* Eleven changes at 44b58dc, solver fallback at 9ab6439a, constants at 5fb7b609, lines at 4a7671c3. All eleven changes are in. No band moved; 15c was added at my request.
- *Fallback: lawful.*
  - I ran the 44b58dc runner. It stops with "channel 1000.5 200 did not converge" and prints no number.
  - The fallback uses the same equations and the same tolerance.
  - At both constant sets, plain Newton converges on every channel and pipe flow of the lines at 200 cells. So the fallback did not shape those numbers.
  - The same commit also cut the iteration limit from 500 to 150. The page does not say so.
- *"One run".* This rests on the author's word. The two commits are 126 s apart and my replay took 128 s. It could not have changed a number: the output follows from the committed code and constants.

**8. limits. No standard model is shown on these lines.** The page has no baseline, so it cannot say whether P2 does better or worse than one.

**9. minor.**
- F also misses, on a flow the constants were fitted to (pipe 1000, +1.8%). The page reports this.
- Section 4 still promises "one refit after P1". Closure by the stop rule cancels it for this form, and the text should not be read both ways.
- 14a misses its limit by 0.26 points. That is far above numerical error, and the simulation pairs give 6.1 to 7.3%.

## YOUR FIVE QUESTIONS
1. **Changes, bands, order, fallback:** yes to all. The fallback was lawful. A single run is plausible but cannot be proven.
2. **Reproduction:** yes, exactly, including grids.
3. **Is it earned?**
   - 15a: yes. It is not the fit, not the numerics, and not a mis-set single pressure constant within 15%. A different pressure form is open.
   - 14a and 14b: earned for this set, but they depend on the held A1.
4. **The reading:** the description is supported. The mechanism as written is contradicted.
5. **What is closed:** see below.

## WHAT THE RESULT MAY CLAIM
- "The published elliptic-blending stress model with the published pressure pair, Cε1 1.53 and this friction fit fails 14a, 14b, 15a, 16b and F. P2 in this form is closed by its own stop rule."
- "Within this form, no choice of σ_ε, C_L and A1 that was tried passes 15a. Between Re_τ 5200 and 1000 the model's length at y⁺ 60 to 100 falls about three times as much as the simulation's." Cite this audit for it, since the page does not show it.
- "No fall in Couette flow relative to the model's own channel (16a), and an excess over its own log layer at Re_τ 5200 (15c)."

## WHAT IT MAY NOT CLAIM
- That elliptic blending, wall blocking, ε-based stress models or gradient diffusion are closed as classes. None of them was varied.
- That the pipe-channel miss is independent of the constants, or that this form cannot meet condition 14.
- That the broken assumption has been identified.
- That the ring law is refuted. It has no valid range at Re_τ 181.
- That another pressure carrier would fail, or would succeed.
- Anything relative to standard models.

## NOT CHECKED
- Combined changes of the pressure constants, other pressure forms, other blending or diffusion forms.
- The 12 scan points that did not solve within 50 s. The scan is coarse; the refits are the stronger evidence.
- Whether the fallback was used inside the fit.
- Couette length against simulation.
- Section 4c's literature table and the prior art.
- The signs and ring scripts were not replayed this time (`turbmom_v2_p2_rival.py`: OK).
- *Exposure:* I opened no injection/suction data, Kays data, sealed file or scored-row result.
- *Housekeeping:* `git fetch` could not update three unrelated branches (ref lock). My scans are not committed. My worktree and directory are removed; nothing was committed or pushed.
