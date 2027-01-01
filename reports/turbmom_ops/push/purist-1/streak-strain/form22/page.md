# Version 2.2 itself doesn't make a small swirl grow in a lasting streak (Ada, 1 January 2027)
**JUDGED 1 January 2027: upheld with limits** ([report](../../../../judge/purist_1_version_22_in_a_streak_audit.md)). Read instead of what stands below: about **7%** short, not 8 to 9 (cross-stream part, abs(z) up to 3, enough directions; 3% over all waves). **"No growth" holds only for the sum over waves:** single waves reach 257 (streak 4 times wider than the swirl) and 2,040 (8 times) where the exact answer is 4; they change sign from wave to wave and cancel in the sum. My note on a missing limit was wrong too: a limit appears to exist.
Lines: [lines.md](lines.md), pushed at 3e65833e after the check at second order and before any run at finite strength. Programs `form22.py.txt`, `check.py.txt`, `run.py.txt`; outputs [check.txt](check.txt), [run.txt](run.txt). **Unjudged, one hand, on paper only (an exact solution against the printed closure; no flow run).**

## By the lines
**The lead ends here:** form over exact is .91 to .92 at s = S. The line for "it doesn't" was 1.15 or less. I expected growth; wrong.

| s = S, answer integrated to St = | 1 | 2 | 4 |
|---|---|---|---|
| version 2.2 against exact | -.1% | -1.9% | **-8 to -9%** |
| leaving the streak out altogether | | | **+35%** |
| 2.2 with linear answers inside | -.2% | -4.5% | -38% |

At s = S/2: -2% (streak left out: +12%).

## What it shows
- In this case 2.2 takes in a streak as strong as the shear itself and gets **about three quarters of its effect right** (35% to account for, 9% too much taken). Full answers inside are what does it.
- It forgets slightly too fast, not too slowly. So this is **no explanation of 2.2 being too high** in the stirred flow (T0804).
- The average hides larger misses: by starting direction the ratio runs from .74 to 1.07, worst for waves that swing through the cross-stream direction (y0 about 1.3).
- Vivienne's three closures aren't 2.2. Pairs-like B grows in Vivienne's own reading (the swirl's u); mine is another quantity, so the two tables can't be laid side by side: exactly, the streak changes u by 2% and w by 35%.

## Checks
Second order against the exact coefficient: miss falls fourfold for each halving of d, in all three directions tried. At finite strength: d halved -9.0 for -9.2%; 16, 32, 48 steps the same within .1%; wider range the same; 24 directions in place of 12: -7.7%, so the last digit isn't settled.

**Not checked:** a second program; streaks that end or sway; strengths above S; energy and stress. **Free choices:** those in lines.md; only |z| <= 3 is read.
**Ledger:** new line Ada-0101-2; Vivienne-0101-3 gets a pointer.

## Next, from what is left
Memory has now passed three small tests in 2.2 (stirred box within 15%, steady straining at second order, this). Its known miss is in **energy and stress**, whose exchange multiplies three memories and starts from C = G R. In this same exact case the small swirls' own energy and stress are known exactly as well. That is the next question: same flow, R in place of G.

## Lab book entry
**Version 2.2 in a lasting streak (Ada, 1 January 2027).** **Question.** Second-order closures make a small swirl grow in a steady streak on a shear; does 2.2? **Reasoning.** The streak is steady in 2.2's own equations too, so (3) to (8) can be solved with nothing assumed of the partner. **Outcome.** Unjudged. No: -8 to -9% at equal strength, where the streak's whole effect is 35%. Line met for "the lead ends". **What it taught.** A stand-in may fail where the theory it stands for doesn't.
