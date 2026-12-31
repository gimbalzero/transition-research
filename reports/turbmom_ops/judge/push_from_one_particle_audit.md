JUDGE REPORT mode=AUDIT item=push/from-one-particle commit=f1441ec9 (Solgerd, 29 December 2026)
VERDICT: LIMITED (= UPHELD WITH LIMITS)
The stop stands: a second program with a different method crosses the same line, by more. But the logs aren't in the commit, the resolution clause isn't met, and "in any frame that moves with the flow" isn't shown.

## Findings
1. **[limits] The logs aren't in the repository.** page.md cites `runs/` and the commit title says "page and logs", but the tree at f1441ec9 holds three files: lines, page, program. `.gitignore` line 33 is `runs/`. Times and step counts per row aren't on the page either. As committed, no number can be traced. Rule 7 isn't met.
2. **[limits] The resolution clause of the lines fails.** At .7 the page admits a 2.5% move against an allowed .9%. At .25 the rows are "the coarse run" and the finer runs hadn't ended: unconverged. The lines don't say what follows from a failed clause, so by them alone the word is not clean. My converged numbers settle it (table).
3. **[decides] The stop holds by a second program.** Mine takes the coupling table from sums on a grid, and solves the steady pair equations directly by frequency (no marching from a start).

| viscosity | k² = 1, 2, 4, 5 | u-miss | w-miss | spread |
|---|---|---|---|---|
| .7 exact (mine) | 2.993, 1.336, .00111, .00861 | | | |
| .7 pairs u | 2.994, 1.337, .001175, .00847 | 6% | | |
| .7 pairs w | 2.969, 1.353, .000771, .00708 | | 30% | 1.6% |
| .25 exact (mine) | 10.77, 2.108, .0672, .1488 | | | |
| .25 pairs u | 10.62, 2.211, .0631, .1409 | 6% | | |
| .25 pairs w | 10.00, 2.631, .0463, .1085 | | 31% | .6% |

   Ratio about 5 at both, against the line's 2. Steps .02 and .04 (.7), .025 and .05 (.25) move k² = 4 by under .5% and 2%; a window of 45 against 25 moves nothing. Exact 2s: 2% or less. The first draws I made at .7 were 5 to 7% low in the small sizes, from my own lopsided splitting; mended, they agree with the page's.
4. **[limits] The program is what the page says.** Coupling tables of both kinds equal mine to 2e-14 after a change of basis. The memory terms (4 A G C A, 2 A C C A, order of times included) are right as read. The committed `dia` run at .7 with time 6 in 120 steps gives the page's .7 rows to the digits shown; at .25 (time 8, 80 and 160 steps) it tends to my steady answer. Draws: exact u and w agree within scatter in mine too. Not a numerical fault: energy balance closes to .1%, the noise stays positive, and the equal-energy control rerun gives 1e-16 or less.
5. **[limits] Viscosity 2 was set aside by a reason not in the lines** ("too little to read"). It can be read: my w-miss at k² = 4 is about 4%, u-miss about 1% or less, the same direction, but near the scatter (1 to 1.5%). Nothing contrary is hidden.
6. **[limits] "What I had wrong": supported, but the test the page proposes is empty.** The whole of w(0) pushes a trio's legs alike (k = p + q), so "dropping the shared part" drops the added term and gives the u-equations by definition. Two tests that could have failed:
   - *Ordinary pairs plus a uniform ride unrelated to the swirls*, with the strength and memory of w(0) read from the w-run. Exactly, it does nothing. Pairs give .00075, .0069 (.7) and .0415, .1012 (.25): within 3% of the w-answer at .7, 9% at .25.
   - *Frame moved by s w(0)*: exact energies are the same for every s. Pairs at s = -1 give the same loss as at s = +1 (.000767 against .000768; .0445 against .0454); s = .5 loses less, s = 2 much more.
   So the loss is that of a ride counted as forgetting, whichever way the frame goes. "Three times over", leg by leg, was not separated by any run; it is a reading of the equations.
7. **[limits] Overclaim: "A closure on pairs, in any frame that moves with the flow, must know ... trios".** One closure (random-coupling pairs with full memory), one frame, 20 numbers, two dimensions. Kraichnan's pair closures that follow labelled particles through their history are pair closures in a moving frame that let a uniform ride pass and don't carry this fault (known literature, from memory, not rerun); they have no copies behind them. At most: pairs *from random-coupling copies*.
8. **[limits] No size separation.** All waves lie within a factor 2.2. The benefit the frame is meant to give, a large slow swirl carrying much smaller ones, was never tried; only its cost was. The stop is by the author's own line, not a proof that the form is worse there.

## The hand steps
- 1 holds. After truncation it stays exact if X moves with the truncated u: w_k = u_k exp(ik.X), and the added term is i k.w(0) w_k. The stirring keeps its law in the particle's frame because it is white in time, alike everywhere, and X depends only on its past. The lines say none of this. [minor]
- 2 holds for steady or white stirring. Zero mean is assumed silently: in the closure averages depend on r, and the pair equations then ask for a small mean flow (source .0015 at .7, .027 at .25, zero in the exact flow). Copies with random couplings have none; its energy would be under 1% of the smallest sizes by estimate. An unlisted choice. [minor]
- 3 is true; the reason is misworded: the trace is the sum of i k.w(0) over k, zero because k and -k cancel. [minor]
- 4 holds if the start is alike everywhere and X starts anywhere; argued, no order counted by me. [minor]
- 5: the exact part holds. "Zero only if places are alike" should be "zero if". "Harmless only if the two agree" is necessary, not sufficient: here they agree and it harms. "From the first order at which pairs err" is plausible, unchecked. [minor]
- 6 fair.

## Choices
| free | forced? |
|---|---|
| waves k² <= 5, two dimensions; stirring on k² <= 2, equal, white | nothing; the stirring isn't in the lines |
| viscosities 2, .7, .25 | nothing. Even .25 is mild (pairs on u 6% off), so "strong exchange" wasn't reached |
| factor 2 in the line; largest miss, set by sizes holding .03 to 1.2% of the energy | nothing; at ratio 5 the factor doesn't matter |
| zero mean; Gaussian start; box average or particle | nothing (the last is owned) |
Dependence on a result: none seen. But the program first appears in the same commit as the results, so "set before any closure ran" rests on the author's word.

## May be claimed
- "In a small two-dimensional flow stirred at random (20 numbers, k² <= 5), random-coupling pair equations written from one fluid particle leave the unstirred sizes about 30% short of energy at viscosities .7 and .25; ordinary pairs miss by about 6%. The stopping line set beforehand is crossed; a second program agrees."
- "A uniform ride drops out exactly, by hand."
- "The loss is about what an unrelated uniform ride of the same strength does to ordinary pairs, and is the same if the frame moves backwards."
## May not be claimed
- "Any frame", "any closure on pairs", three dimensions, shear, walls, strong exchange, or a flow with a large slow swirl.
- "Pairs count it three times over" as measured. "Small swirls get a third too little" without "unstirred, in this flow".
- "Converged" or "logged" for the page's own rows, until they are.

## Not checked
The author's logs (absent); the order count in 4 and 5; prior art beyond memory; the author's own draws rerun; step 6's cost; the uniform ride by program. My runs: scripts and logs in this folder, nothing committed.
