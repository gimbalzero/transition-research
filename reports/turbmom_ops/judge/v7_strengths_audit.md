JUDGE REPORT  mode=AUDIT  item=v7 strengths, page section 8  commit=284342caed7ed48e2d0647fd8a8ad75bc919b540

VERDICT: UPHELD WITH LIMITS. The runs replay and "OPEN" is correct, but the measured ratio does not decide the question asked: the dropped average carries as much as before when partners grow. Claim 6 is not upheld as worded.
(Judge: Gudrid. Own programs and logs: `push/v7-kept-and-dropped/judge2/`.)

## Claim by claim
1. **Counting: holds as a per-entry estimate, leading order, short times; not as a statement of what may be dropped** (decides).
   - Re-derived by hand. Every three a trio: a chain of three couplings with two free inner swirls gives N e^3, e ~ 1/N, so k5/(R T) ~ 1/N. One trio a pair: ~ 1/n. Since there n is about N/2, both are 1/N in the number of swirls.
   - It does not follow that step 2 becomes the set without fives (page line 150, and the FALLS consequence). In d<u_a^2 u_b^2>/dt, k5 is summed over swirl b's n trios with their couplings, and it carries their sign. Every three a trio: n . n^(-1/2) . n^(-1) = n^(-1/2) ~ 1/N, the same order as the covariance of two strengths itself. Entries of order 1/N in an N x N table also act at order one on collective directions.
2. **Upheld with limits.** "The set without fives sets it to zero" is so by definition. "Phase patterns keep it from step 1 on" means only that the average can be formed from what is kept; its accuracy at step 1 is shown nowhere, and with 4B's independent strengths it is zero there. The nets run have real swirls and no phases, so nothing about the phase split was tested (limits).
3. **Program and logs: upheld, with one mislabel.**
   - All four strengths logs and the slope log replay byte for byte (detached worktree at 284342c). Energy and half-step checks are as stated (limits: none).
   - Products of independent halves, medians and slopes are as described. The formulas for c are those printed. But c is not the fifth cumulant k5 named above them: in all-trio nets, pair averages between different swirls (times T) and other two-times-three splits remain, of the same order 1/N for onlookers. Removing them moves the ratio by up to .2 at N = 6 to 12 and by .06 or less from N = 24 (`full.log.txt`). Does not change OPEN (limits).
   - `strengths.py.txt` was first committed with its first result, not with the lines. The lines commit (15:15:36) precedes that result by 139 s; the run takes 89 s on four cores here. Consistent; git cannot show no earlier trial (minor).
4. **Both OPEN: upheld.** Slopes -.34, -.44, -.50, -.62 and -.26, -.25, -.37, -.64 recomputed; neither FALLS nor STAYS is met.
5. **Upheld with limits.** At N = 48: members .45 (t = 1) and .55 (t = 2), onlookers .26 and .25. So "members .55" is the later time only. "Slower than counted": the count names no onset and six nets leave slopes uncertain by .1 to .3, so these data neither bear it out nor refute it. "At 253 trios a swirl it is still .4 to .7" (page line 161): the medians are .32 to .71 (minor).
6. **Not upheld as worded** (limits).
   - "Step 2 drops them" is right in the phase split: five different waves need three trios.
   - "As large as what is kept": no program computes it. Entry by entry a five with five different swirls is of the same order (e^3) as k5(a,a,b,j,k), which the same paragraph calls small. It is large only in its sum over many, and by that measure k5(a,a; b,j,k) is not small either. The page uses two measures.

## The open questions
**Is the rms over all pairs or trios a fair measure? No** (decides). I computed what k5 carries of the rate of the strength covariances, d cov(u_a^2,u_b^2)/dt = G + G^T, G_ab = 2 sum over b's trios A (<u_a^2 X> - R_a T). The formula agrees with a finite difference to 2e-4 (`fd.log.txt`). rms of the k5 part over rms of the whole rate; all-trio nets, three nets a size, t = 1 and 2:

| N | 6 | 12 | 24 | 36 | 48 |
|---|---|---|---|---|---|
| a != b, t=1 | 1.73 | 1.53 | 1.98 | 1.71 | 1.58 |
| a != b, t=2 | 1.55 | 1.41 | 1.41 | 1.36 | 1.24 |
| a = b, t=1 | .19 | .09 | .04 | .03 | .02 |
| a = b, t=2 | .45 | .29 | .20 | .15 | .28 |
| spectral norm, t=1 | .62 | .23 | .37 | .34 | .20 |

Between different swirls the fifth cumulant is larger than the whole rate (1.2 to 2.9 times the rest of it, not falling with N), so it opposes the rest. On a swirl's own strength its share falls, at t = 1 clearly. What this does to energies or stress is **not** measured, by the page or by me: k5 reaches them only through the fours.

**Can a few strong swirls carry the rms?** The largest tenth of entries holds most of it (.56 to .87 for members and onlookers at N = 12, both times, and at N = 24, t = 1; over 1 at N = 24, t = 2, where the rest is noise). Dividing every entry by its swirls' sizes leaves the ratios at N = 24 nearly the same (.55 to .58, .71 to .70, .32 to .34, .40 to .40), though not at N = 12 members t = 1 (.80 to 1.85) (`fair.log.txt`).

**Do all-trio nets say anything about waves?** Little. I ran nets where two swirls share exactly one trio (random couplings, not waves; three nets, N = 9, 15, 27, 45). Members' ratio does not fall up to 22 trios a swirl (t = 1: .77, .65, 1.17, .87); onlookers' goes .46, .33, .30, .29. The k5 share between different swirls is 1.4 to 2.9 (`one.log.txt`). Screen only.

**Was the second run fair?** As a declared second look, yes; as a fresh test, no. The window N = 24 to 48 was chosen after seeing that the fall was steeper there, and it reuses the N = 24 nets already read. That choice favoured FALLS. It came out OPEN, so no claim gains from it. Had it said FALLS, it could not have overruled the first run (limits).

WHAT THE RESULT MAY CLAIM: in made-up lossless nets of real swirls, up to N = 48, the rms ratio of this strength-exchange cumulant to R T is still about .25 to .65; by the lines fixed, both runs are open. A per-entry hand count says it falls as 1/N far enough out.

WHAT IT MAY NOT CLAIM: that with many partners keeping strengths buys nothing, or that step 2 becomes the set without fives (not even if the ratio falls as counted); that the ratio's size says what dropping it does to energies or stress; anything about phase patterns, waves, losses, stirring or shear; that five-open fives were shown to be large; that keeping strengths cures the fault.

NOT CHECKED: energies and stress under the two sets; real waves or complex phases; losses, stirring, shear; N above 48; any fifth cumulant of five different swirls; the edge-of-the-possible runs (read only). My tables use three nets a size, neglect mean velocities (largest |<u>| .15 at N = 6 to 12, .08 from 24) in k5, and have no half-step run. No wall flow solved; no closed file opened.
