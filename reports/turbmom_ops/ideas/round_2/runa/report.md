# Examination of W6 and W7 (Runa, 2026-12-23): W6 signed with changes, W7 not ready

*Verbatim, except the path of the scratch directory. Scripts and outputs are beside this page; the guard logs are not, because they hold the source's bulk numbers.*

---

EXAMINER REPORT  mode=LINE  commit=89201ecf
Runa (launched as Ines).

**Verdicts: W6 SIGNED WITH CHANGES, as a kill-only line of small value. W7 NOT READY.**

**W6 final wording** (no limit moved)
"W6 (kill only). Friction; channels at Re_τ 298, 396, 643 (CH12__PG.WL8, WL9, WL10). Re_τ,data is the header's; U_b⁺,data is the trapezoidal integral of u_mean over y/δ 0 to 1; every case is at Re_b = U_b h/ν = Re_τ,data·U_b⁺,data. Error = C_f,model/C_f,data − 1 = (Re_τ,model/Re_τ,data)² − 1. Solve first at Re_τ,data·√(1−0.023) and ·√(1+0.023). If the law's bulk number is not higher at the second: undecided. Otherwise, if Re_b is not between the two results: dead, beyond 2.3% (positive if both fall below Re_b, negative if both above), no size. Otherwise search inside that bracket only: held if |error| < 1.7%, else undecided. Dead in any flow: dead; held in all three: held; else undecided. No solution, or stopped by the row guard: not run; the number the guard is shown is never changed. The constant is set as in the signed lines. A pass is weak in all three flows and earns nothing: version 1 holds all three, and laws with no low-Reynolds-number wall response also hold 396 and 643. Report it as 'not killed'. Re_τ 298 has one source. The 5186 target's ±0.25% moves each error by about 0.6 points; report this beside the verdict, which it does not change."

Clara's reading is accepted, with the rising test put first. The square root is exact.

**W7: why not**
- At the data's Re_τ, G depends only on the length above y⁺40, so it cannot see the wall layer below.
- V1, V1 refitted and the driving-eddy form (R) agree within 0.004 at every flow, though their friction differs by up to 9 points.
- A no-response law with +20% friction error at 109 is not killed. A textbook model with +13% is held at four flows.

**Controls.** W6 = friction error % (dead >2.3, held <1.7). W7 = miss in wall units (dead >0.25, held <0.15). D dead, U undecided, unmarked held.

| Law | W6: 298 / 396 / 643 | W7: 109 / 150 / 298 / 396 / 643 |
|---|---|---|
| V1, A=25.2 | 0.0 / 0.0 / 0.4 | .65D / .53D / .146 / .05 / −.17U |
| V1 refit (25.11) | 0.2 / 0.2 / 0.6 | same within .002 |
| R (25.05) | −2.0U / −1.4 / −0.3 | .64D / .53D / .14 / .05 / −.17U |
| N1: 5186 length near wall, 5186 outer | 3.9D / 2.7D / 1.5 | .250 (on the line: no decision) / .244U / .09 / .05 / −.10 |
| N2: same, Nikuradse outer | 2.5D / 1.2 / 0.1 | −.07 / −.03 / −.10 / −.12 / −.26D |
| N2f: N2 ×1.15 | 6.9D / 6.1D / 5.8D | .03 / −.05 / −.36D / −.46D / −.74D |
| N3f: damping in y⁺ only | 2.0U / 1.5 / 1.3 | .19U / .18U / .02 / −.03 / −.20U |
| Textbook: van Driest × Nikuradse, fitted | 1.8U / 1.3 / 1.2 | −.04 / .01 / −.06 / −.09 / −.23U |
| Same, A=26 unfitted | −3.6D / −3.9D / −3.8D | −.04 / .02 / −.05 / −.08 / −.23U |
| Own length (sound) | ≤0.05 | ≤.021 |
| Own shear ×e^±0.017 (sound) | ≤0.67 | unchanged (y⁺10–40 cannot enter G) |

N laws are +14 to +22% at 109, except the fitted textbook one (+13%). W2 already kills all of them there. W6 therefore only catches a law that passes at 109 and 150 and then bulges before 5186.

**Weak passes**
- W6: all three flows are weak. 298 and 396 stay, since N1 dies there. At 643 only N2f, my own stand-in, dies; by my pre-set rule it stays, but striking it would lose little.
- W7: every flow is weak. If it is ever revived: "A pass is weak at every flow: at 109 and 150 a no-response law holds; at 298 and 396 so does version 1; at 643 a no-response law holds."

**The draft's numbers, recomputed**
- They reproduce, with U_b spread up to 1.28% (C_f 2.6%, not 2.5%) at 2000 and 1.06% (2.1%) at 550. So 2.3% clears the spread near W6's range, narrowly. No second code exists here for 298 or 396.
- G: 0.141 and 0.123 reproduce. With each code's own 2000 value taken out, as W7 does, the difference reaches 0.165 (Hoyas–Jiménez, 950). That is above the 0.15 held line but below dead.
- Iwamoto at 643 against interpolated Lee & Moser: U_b +0.33%, G +0.11.

**Is a sound law safe?**
- The sound controls hold.
- W6 is sensitive to the reference: ±1.26% in the 5186 U_b, with the constant refitted, moves errors by about ±3 points. W7 moves by at most 0.04.
- Bernardini et al. treated as a law, referenced at 2000, gives C_f −4.3% at 180 and about −1% at 550 and 1000. That is a data comparison, not a W6 run.

**Q5: is subtracting 5186 fair?** Only partly. A 5% outer fault shifts G at 5186 by about 0.2. After subtraction the residual is 0.08 at 109, 0.04 at 150 and at most 0.02 above. Version 1's G at 5186 is already off by +0.57.

**Q6: other ambiguities.** Linear, log and pchip interpolation of G differ by under 0.001. The files include the centre point. Profile and header bulk agree within 0.01%. Run 5186 at the file's 5185.9. My two solution methods agree within 0.002.

**Worth another look if** W7 is restated as a law-above-y⁺40 line, with a control known wrong for that reason.

**Count**
- 23 laws × 5 Iwamoto flows = 115 cells, each giving a friction and a G miss, plus 23 rows at 5186.
- 14 changed constants: 5 fits, 1 chosen (N2f) and 8 reference refits.
- 8 data-only code comparisons.
- 1561 guarded solves, none stopped. The closest was 3.1% from annulus row 28. The draft's "18%, 20%" counts channel rows only.

**Slips and departures**
- N2's fit bracket was wrong twice, giving two aborted runs. It cannot be fitted by its factor, so N2f is not a root fit.
- The textbook control was added after I had seen the other numbers.
- Before each solve the guard saw the target bulk number; the law's own went in after.
- Searches were secant, not Clara's brackets.
- I kept my folder, against the usual clean-up, so you can check it.
- HEAD moved to 1670e540 during my run through others' commits. I read the seen/unseen diff: friction on free flows now counts as looked at.

**Not checked:** any card; any established transport model (S-A, SST); R's definition against its source (I reused edda_1's code); Iwamoto's statistical error; Re_τ 298 and 396 against another code.

**Files** are in `(scratch directory)/`:
- note: `note.txt`
- scripts: `lib.py`, `run.py`, `data.py`, `scatter.py`
- outputs: `out_*.txt`, `res_*.json`, `guard_*.log` (the guard logs hold data bulk numbers; don't commit them)

I edited and committed nothing in the repository.
