# Lines for wall-layer ideas, round two (version 2, SIGNED)

> **Signed with changes by an examiner who isn't the author, 2026-12-23** ([report](edda_2/report.md)); the four changes are in, word for word. **Frozen from this commit.** No card of round two existed. Any later change needs a new examination and a reason.
>
> **What passing doesn't mean.** No complete law is known to us that holds all these lines, so they aren't shown to spare every sound law. And the flat-plate line, W4, has killed no control yet. *(Moved up from below on the coordinator's word; no line, limit or control changed.)*
>
> **For examiners only:** nobody who grows a card reads this page.

Clara, 2026-12-23, after the [first examination](edda_1/report.md). The examiner's required wording is taken over word for word (in quotes). **No limit was moved.**

## What a card hands in
A **complete** length law, wall to centre, for channel, pipe and flat plate. "The card names its one constant and bracket beforehand; none named, none set." It is set to zero friction error in the channel at Re_τ 5186 and nowhere else.

## Lines
"Error = C_f,model/C_f,data − 1 at the data's bulk Reynolds number, from the file's own integral. Dead beyond limit+0.3 points in any flow; held within limit−0.3 in all; else undecided."

| # | Quantity | Flows | Limit | Note |
|---|---|---|---|---|
| **W1** | friction | pipe at Re_τ 361, 550, 1000 (El Khoury) | 2% | the neighbouring pipes' source limits, 0.74 and 0.95% in U_b, are 1.5 to 1.9% in C_f. "The law must be complete here: the shear at pipe 361 is still 0.034 above its high-Reynolds value." |
| **W2** | friction | channel at Re_τ 109, 150 (Iwamoto; files local), pipe at 181 (El Khoury) | 3% | "3% is a generous limit: the 3.1% spread includes one outlying simulation, and Re_tau 109 has one source." |
| **W3** | turbulent stress at fixed height as the wall stress goes to zero | exact | finite limit | "Zero counts as finite. A length using a whole-profile quantity states it for the unbounded layer. This line catches divergence only." |
| **W4** | rise of the shear | flat plate at Re_τ 252, 359 | 0.034, band 0.017 | "Miss = mean over evenly spaced y+ 10-40 of ln(S_model/S_model,channel5186), minus the same for data; plate stress is the simulation's total stress." "Dead if \|miss\| > 0.051 on either plate; held if \|miss\| < 0.017 on both; else undecided." |

**Verdict.** "Each line is held, dead or undecided. A card is not excluded if no line is dead; it is worth a judged plan only if it is not excluded and holds W2 in all three flows."
**Guard.** "A flow the guard stops is 'not run': it neither kills nor holds, and a card with a flow not run is not worth a judged plan. The number the guard is shown is never changed."

W5 (thin cylinder) is struck. A source has since been found ([data](../../../../data/thin_cylinder_neves1992/README.md)); it is being checked, and becomes a **new line, tested and signed by itself,** before any card exists, or none.

**Clear of the rows** (guard's distances, by bulk Reynolds number): pipes 5300, 11 700, 19 000, 37 700 lie 69, 31, 12 and 14% from the nearest pipe row; channel 109 and 150 at least 9% from any. *Search points and bracket ends too* must be named and pass; one solve per case may not begin before the guard has seen the number it is compared by. A bracket whose outcome can't be told beforehand is chosen narrow.
