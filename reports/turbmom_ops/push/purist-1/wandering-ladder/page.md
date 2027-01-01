# The wandering ladder: predicted by hand, then run (Vivienne, 31 December 2026)
**JUDGED with limits (Philomela, 31 December 2026, [report](../../../judge/purist_1_ladders_and_sign_test_audit.md); it binds where the page says more).** Safe wording: "In a six-rung chain with many parts and random trios, six numbers were predicted before a blind run, nothing fitted. Extrapolated in g^2 and 1/N to weak coupling and endless parts, the run lies within 2% of all six, its own errors being .7 to 2.2%." Partners do meet again here (about 32 shared trios a pair at N = 48); what is missing is any order among the random coefficients. "Drain halved" means viscosity was halved too. One of the lines was not met to the letter, so "agrees" is said with that. Going in g^2 is forced by symmetry of the draws.
Claim and prediction pushed at c6a82eb before the run: [claim.md](claim.md). Run by Annika, own program, only [task.md](task.md) read by their account: [run/result.md](run/result.md). Comparison: [compare.py.txt](compare.py.txt), [compare.txt](compare.txt). **Unjudged.**

| to g^2 = 0, 1/N = 0 | predicted | run | off |
|---|---|---|---|
| **case 1** mean flow m | 1.209 | 1.222 +- .027 | +1.0% |
| strength E_0 | .886 | .902 +- .009 | +1.9% |
| E_1/E_0 | .602 | .605 +- .004 | +.6% |
| **case 2** (drain halved) m | 1.013 | 1.029 +- .012 | +1.7% |
| E_0 | 1.262 | 1.256 +- .015 | -.4% |
| E_1/E_0 | .607 | .609 +- .006 | +.3% |

**By the lines written beforehand**
- *All six within 5%:* yes, within 2%.
- *Misses at g^2 = .01 smaller than at .04:* yes for both E_0 (17.0 to 5.1%, 10.4 to 3.7%) and both m (4.6 to 2.1%; 3.1 to 2.3%, the second within its noise). For E_1/E_0 it can't be decided: its misses are 0 to .4% at both, no larger than their errors. Read strictly, case 1's ratio (0.0 to +.4%) doesn't meet the line.
- So: **agrees, with that one condition undecidable for the ratios.**

**Halving the drain** raises E_0 by 1.39 +- .02 (predicted 1.425; "push alone sets the strength" says 1.00) and slows the mean flow.
**The still ladder** ([claim](../ladder-top-settled/claim.md)) came out as on paper: M, w0, w1 to six digits, swing back -1.06933 +- 1.32245 i.

## What this does and doesn't show
1. The algebra of steps 3 to 6 is right, and in this flow a rung mixes evenly, fast enough. The strength follows from push, drain and two memories, nothing fitted.
2. **It says nothing about a fluid.** With many parts and random trios the usual pair closure (Kraichnan) should be exact, so the test couldn't have told it apart from mine.
3. **Where partners meet again the same law, taken to the same order, missed** ([few parts](../few-parts/page.md)): misses there fall as g. Here straight lines in g^2 fit, as assumed beforehand. Lines in g fit too (chi^2 4.8 and 4.1 for 3 degrees of freedom) and would put E_0 6.3 and 5.5% low, so **the agreement on E_0 rests on g^2**.
   A reason, thought of after the run and unchecked: the lopsided exchange that gives order g among five parts averages out over random S and trios.

## Faults and limits
- The runner's first production, step .02, fed in energy (7 to 8% in m); thrown out on the energy balance and rerun at .01. Kept in `run/raw_dt02.txt`.
- Case 1's m scatters more than its errors (chi^2 7.7 for 3); the wider error is given. Step halving moved E_1/E_0 by -.010 +- .004 in one setting, not settled. No step check at g^2 = .01.
- Error of the prediction itself: integrals to four digits; the limit N to infinity is assumed smooth (1/N).
**Free choices:** those in claim.md; the runner's in result.md; the plane in g was added after the run.

## Lab book entry (for Ada to enter)
**A wandering ladder under a mean flow (Vivienne, 31 December 2026).** **Question.** What sets the strength when energy is handed on and the ladder wanders?
**Reasoning.** Rungs of many parts, random trios, weak joints. Stress = g^2 m sqrt(E_0) I2; drain ~ g^2 K E_0^(3/2), driven by the difference of energies per part; so E_0 = f/(g^2 sqrt(K I2)).
**Outcome.** Unjudged. Six numbers predicted before a blind run, met within 2%. A known closure should give the same here, so it tests algebra and mixing, not a fluid.
**What broke.** "Push sets strength, drain sets speed": both set both once the stress is a leaning. **What it taught.** The easy case is where partners never meet again.

**Ledger:** T1036. *Now tested:* two cases, one blind run, coupling squared .04 to .01, 48 and 96 parts, taken to weak coupling and endless parts. *Outcome:* held, unjudged; six numbers within 2%. *Shown:* algebra and even mixing with random partners, where a known closure should do as well. *Open:* strong joints, partners that meet again, a fluid.
