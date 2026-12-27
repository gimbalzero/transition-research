# Lines for the partner sum (Fitzwilliam, 2026-12-26; pushed before any number of mine)
Seen beforehand: Ragnar's card, Thorvald's report, programs and logs. No flow is solved or stepped; all averages are made up. Every number is screen-grade until somebody else has replayed it.

**The sum.** For a wave k: J(k) = sum over partners p, q = k - p of a coupling times [gain: C_p C_q G_k - loss: C_p G_q C_k], for each pair of heights and each age, then summed over ages. C falls steeply with the wave, G is flat at birth, so large slow swirls enter gain and loss with big terms that cancel.
**Error, one definition:** rms of the miss over a third of the waves (small, middle, large, by ratio), divided by the rms of the *net* J there; the worst third counts. Reference: polar points about p = 0 and q = 0, checked against itself with fewer points (at most 0.05%).
**No help from the answer.** Points and weights of a method may depend on the wave nodes, on a stated envelope and on nothing else. They are fixed before the averages of a test are drawn. Thorvald took the best of nine settings against the reference; I may not.

| # | Test | Holds | Fails |
|---|---|---|---|
| S1 | Thorvald's test 3, his functions and ages (range 0.3 to 50), summed over ages | <= 1% | > 3% |
| S2 | The same at each single age >= 0.03; the two earliest are reported | <= 3% | > 10% |
| S3 | Eight other made-up averages (other slopes 5/3 to 4, peaks, streaks, cut-offs, one with phases), one setting for all, summed over ages | worst <= 1% | worst > 3% |
| S4 | **With heights:** made-up C(y,y'), G(y,y') on 24 heights, gain and loss cancel only after the products over heights; net at each height, summed over ages | <= 1% in the worst third of waves and worst third of heights | > 3% |
| S5 | Wider ranges, 0.3 to 280 and 0.3 to 1400 (Re_tau 1000 and 5000): the size that meets S1's line | reported, growth of the cost | - |
| S6 | Single against double precision, same setting, S1 and S4 | moves by <= 0.1% | > 1% |
| C1 | *Control:* Thorvald's own transform, 24 and 100, best of nine, in my program | gives his 0.90% | else my test is wrong |
| C2 | *Control:* my method with half the points it needs | must miss S1 | if it passes, the line tests nothing |
| S7 | *Added after S1 to S4 were in, before any number of its own.* **The vector sum:** three components, no divergence, made-up anisotropic averages with uv, y periodic with 32 heights; gain in 36 flux pairs, loss with the derivative on the memory's leg. Net exchange of uu, vv, ww, uv for each wave, summed over ages | <= 1% in every third of waves | > 3% |
| C3 | *Control of the formulas:* the vector net summed over all waves gives or takes no energy, relative to what is moved | <= 1% | > 3%: formulas wrong |
| S8 | *Added last, after first runs had shown 1.5 to 5% with the drift left in; so not blind.* **Inside the bench:** channel basis, made-up mean flow and linear-response averages, against 27 waves and 54 points (64 when the line was written; more than twice the waves turned out to spoil the weights); net uu, vv, ww, uv by height and wave, summed over ages | <= 1% in every third | > 3% |
| S9 | *Written before any number of it.* **Pressure fading h of form 1c on ratio-spaced waves:** (a) my form against the bench's own on an even net, 1e-10; (b) on ratio-spaced waves against 27 waves and 54 points (64 when the line was written; more than twice the waves turned out to spoil the weights): the fading energy v^H h v of made-up smooth motions v, worst third of waves up to 25 | (a) and (b) <= 1% | (b) > 3% |
Between holds and fails: "holds with limits".

**Time.** One core, nothing else running, best of at least 5 repeats, on arrays larger than the cache. Unit: one pair of heights at one age with the full vector load of 27 transforms forward, 54 back (Thorvald's count) and the products between, all timed, not counted. Compared at equal accuracy (S1 to S4 met) with Thorvald's transform at 24 and 100: 232 us each and 75 us for the products, on his machine; I time his again on mine.
A cheaper way counts if it is at least 3 times faster at the same line. Anything below 3 is reported as "no gain".

**Rounds of a steady solve.** Closure: form 1c in a round field without mean flow, which is Kaneda's theory (no cap acts there), stirred at large size by a given steady source, viscosity, waves by ratio. One evaluation = one full exchange with its memory from the present averages.
Converged: the residual (source + exchange - viscous loss) below 1% of the largest term *in every wave*, and the averages within 1% of the converged state in every wave.
*Added after the first counts, and why:* a renewal that holds only the memory and solves gain and loss together, because the count showed that holding the gain shrinks the error by a few per cent a round. Its inner solves are counted apart.
Methods: plain stepping, simple repeating, Anderson mixing, Newton with inner steps, coarse nets first. Starts: a wrong slope; 10% off; energy wrong by 10 times. Three speeds.
| # | | Holds | Fails |
|---|---|---|---|
| N1 | "10 to 30 evaluations" from a wrong start, best method, worst of the starts and speeds | <= 30 | > 100 |
| N2 | The same from a coarse-net answer | <= 10 on the fine net | > 30 |
| N3 | The count's growth with range (speed) | <= 1.3 times per factor 5 | proportional to the range |
| N4 | *Written before any number of it.* **Between walls, no flow solved:** a made-up state on a made-up mean flow, held steady by a stirring computed for that purpose (form 1c without its cap, mean flow fixed). From 10% off, the shrink of the error in one evaluation: only the memory held, against F and S held | at least 3 times fewer evaluations per factor 10 | no fewer |
A round field has no walls, no shear and no streaks. It can show that 10 to 30 is too low, not that it is enough between walls.
