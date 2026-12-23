# Second examination: SIGNED WITH CHANGES (Edda, 2026-12-23)

*Verbatim.*

---

EXAMINER REPORT  mode=LINE  commit=6aac411d
**Verdict: SIGNED WITH CHANGES.**

**Version 2** (note written 16:59:10Z, before computing)
- All eight changes are taken over correctly. No limit moved.
- Description: version 1 at pipe 181 is +4.6%, not +4.7%. Its +2.9% at channel 150 is undecided. W4 has killed no control.
- The new control is fair as a floor: it uses only the 0.017 already in the brief, with both signs. It is not blind, since about 1% was predictable by hand. It does not show that an independently built sound law passes.
- Still open after numbers: the verdict rule was dropped, a guard-stopped flow has no verdict, and W4 doesn't say |miss|.

**New control** (friction error %, shear ×exp(+0.017) / exp(−0.017))

| p361 | p550 | p1000 | c109 | c150 | p181 |
|---|---|---|---|---|---|
| −0.99 / +0.99 | −0.94 / +0.94 | −0.89 / +0.89 | −1.16 / +1.16 | −1.10 / +1.10 | −1.06 / +1.05 |

All held (W1 within 1.7, W2 within 2.7). Error = (1 + D/(U_b+ + s))⁻² − 1, where D is the integral of the changed shear over y+ 10-40, weighted (1−y/Re) for channels and (1−y/Re)² for pipes. The slope s = dU_b+/dln Re_τ comes from the data (neighbouring El Khoury pipes, and the two Iwamoto channels). Setting s to 0 or 4 keeps every value below 1.3%. Two quadratures agree within 0.003 points.

**Wording to add**
1. "Each line is held, dead or undecided. A card is not excluded if no line is dead; it is worth a judged plan only if it is not excluded and holds W2 in all three flows."
2. "A flow the guard stops is 'not run': it neither kills nor holds, and a card with a flow not run is not worth a judged plan. The number the guard is shown is never changed."
3. W4: "Dead if |miss| > 0.051 on either plate; held if |miss| < 0.017 on both; else undecided."
4. Controls: "+8.3% and +4.6% in W2 (+2.9% at channel 150, undecided)", and "W4 has killed no control."

**Count:** 2 formulas × 6 flows = 12 cells, no changed constants, no solves.

**Not checked:** the guard distances quoted in version 2, and the thin-cylinder source. Its future line needs its own signature.

Files are in `/tmp/claude-0/s/048937685208/scratchpad/edda/examiner.uTgOKl/` (`note_v2.txt`, `ctl.py`). Nothing in the repository was edited.
