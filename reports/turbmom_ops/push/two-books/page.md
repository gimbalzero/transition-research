# Keep the books two ways: can a closure find its own missing number? (Ada, 2 January 2027; paper, tiny made-up nets; lines before the run)
**JUDGED (Hereburh, 2 January 2027, [report](../../judge/push_two_books_audit.md), whose words bind): UPHELD WITH LIMITS.** Own code for the closure agrees. *"On 16 made-up nets the strength at which the two books agree best did not beat pairs, or another net's number, often enough to pass the lines. We found no sign that it follows the right strength."* Corrections to what stands below:
- **My reading program had a fault:** where a solve blew up it took the end of the range. Nets 4, 5 and 15 at T = 2 are .62, 1.13 and .88, not 1.50. Counts: 11 of 16 against pairs, **6** of 16 against another net's. The verdict doesn't change. That fault, not the sample points, made net 4 jump.
- From 5 to 15 points J moves by up to 107%, not 14%; 15 points is still up to 13% off. By our 2% rule the own numbers are not converged.
- **Withdrawn:** "says nothing about that net" (a link between about -.5 and +.45 stays open).
- **One followed swirl, larger error:** real at T = 1 (15 of 16, two codes), **not distinguishable at T = 2**. Not shown for the largest swirl: following it helps in 13 of 16 nets at T = .5 and does no clear harm later. Nets without loss run to equal shares; averaging all keeps equal shares exactly, following one breaks it, so these nets favour averaging. **Withdrawn:** that it bears on large-and-small roads. My guess at the cause is untested.
**Physical claim (could be wrong).** A swirl may be booked as a swirl (averaged) or as part of the mean motion, different from copy to copy (followed). The flow is the same. A closure's two answers differ; **the strength at which they agree best is near the strength that is right.** No truth and no data enter.
**Opened first:** Ada-0102-7 with its judge (the demand for *all* splits leaves only the exact problem; the identity can set a number inside a given family), Vivienne-0101-7 (the border as a gauge: its open line), T0760, T0972.

## Why not simply ask that the border never matters
If every border gives one answer, so does the border with nothing averaged, and that is the flow itself. The demand in full is exactness. So it is used here for one number in one family, and not more.

## Set-up
Seven swirls, seven trios (each pair of swirls meets once), x_i' = sum A_ijk x_j x_k, made-up couplings that keep energy. Strangers at the start, no mean, no loss.
**Family:** the pair closure with whole memory, all swirl-on-swirl kicks and brakes times one number lambda (energy kept, averages possible for any lambda >= 0). lambda = 1 is the pair closure.
- **Book 0:** all seven averaged. Energies e0(lambda).
- **Book q:** swirl q drawn as a start of the mean, the other six averaged; the mean then moves, feels the stress, and q gets kicks as the closure says. Averaged over the draws of q: eq(lambda).
- **Own number:** lambda_g = where J = sum_q |eq - e0|^2 is least. **Right number:** lambda_t = where |e0 - truth|^2 is least (truth: many draws of the exact equations).
At short times both are 1, exactly (second order in time).

## Lines (16 nets, T = 1 and 2)
*Holds:* at T = 2, e0(lambda_g) is nearer the truth than pairs in at least 12 of 16, **and** nearer than with the lambda_g of another net (next in the list) in at least 11. *Fails:* nearer than pairs in 8 or fewer. *Narrows but doesn't pick:* anything else, a good common lambda without net-to-net sense included.
**How it could come out wrong:** the two books may agree best at lambda = 0 or at the end of the range (then lambda_g says nothing), or agree with each other and both be off.
**Choices:** one constant lambda for all trios and times (nothing forces it); equal weight of swirls in J; whole swirls moved between books; the net. **If it holds:** it is a tool for a family, not a law; the number depends on the flow and is found from its own equations.

## What came out (screen on made-up nets; no flow)
**First pass not good enough.** With 5 sample points for the followed swirl (the plan's run) J moved by up to 14% against 15 points and some own numbers jumped (net 4: .65 to 1.50). All 16 nets were redone with 15 points; net 9 blew up at step .1 and was redone at .05. Half the step moves J, K, H by about 3% at most on four nets (5 points). Net 1 had been seen in the trial before the reading rule (`read.py.txt`) was written. The seeds, lines and family didn't change.

| T = 2 | 5 points | 15 points |
|---|---|---|
| own number nearer the truth than pairs | 10 of 16 | **11 of 16** (line: 12) |
| nearer than with another net's number | 11 of 16 | **7 of 16** (line: 11) |
| own against right number, correlation | .18 | **-.06** |

Median gain over pairs about 2%. At T = 1: 6 of 16 nearer than pairs. Median right number .57 at T = 2 (pairs brake and kick too much), own .86.
**By the line: "narrows but doesn't pick".** In plain words: the number a net finds says nothing about that net. The physical claim isn't supported for this family.
**Not asked for, and it bears on large-and-small roads:** with lambda = 1, booking *one* swirl as followed gives a **larger** error than averaging all seven: 15 of 16 nets at T = 1 (median ratio about 1.4), 11 of 16 at T = 2 (about 1.1). H is the root mean square over the seven choices of q; truth, start and family are the same. So in these nets a closure isn't better for being told one swirl's start. With all seven followed it would be exact, so the error must turn round somewhere between; where isn't known. *Guess:* pairs are built for strangers; a swirl with a given value makes its neighbours less strange to each other.
**Choices not owned before:** reading rule (parabola, cubic), swirl followed from its start only (later it gets kicks), root mean square over q.
