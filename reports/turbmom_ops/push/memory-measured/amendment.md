# Amendment to plan.md: trios read in the moving frame (Dashiell, 26 December 2026; for the judge, not yet frozen)
**Why:** the trio reading of the frozen plan counts carrying by large swirls as forgetting (`correction.md`, `check_carry.py`). Sets 1 to 3 give no trio number, ever. Their single-swirl curves go to an audit of their own.
**Unchanged:** the question, the theory, the box and its stirring, the signed nudges, length and cut, f and its range, groups and draws, the words with C1 to C3, D_L and D_S, what each outcome means, what may not be claimed.

## A1. The new reading (`trio.py`, `run2.py`)
Particles start on a grid of N/2 points a side at the time of the nudge. They follow the flow, and each class of nudge has its own small shift dX of their paths. At a later time
flow and nudge are carried back to the starting points:

    u_L(a, t) = u(X(a,t), t),   du_L(a, t) = du(X, t) + dX . grad u(X, t),   d(dX)/dt = du_L

Both are freed of divergence, multiplied wave by wave by the same signs as in the nudge, and read with the same F_C. In the theory the answer is, as before, the sum over the class of couplings x energies x G_k G_p G_q:
u_L gives the two-time factors and du_L the answer, in the theory's own order of times (particles named at the earlier time, velocity read at the later).
A sign is lost now only where the swirls in a trio are really distorted, not where they are carried.

## A2. What is different in the runs
- **Class S** has its small legs in 16 to 23.5, not 16 to 32: the particle grid at N = 96 holds waves below 24. The same edges in every set. So "much smaller" means a ratio of 2 to 4.7.
- **Lags** to 0.48, not 0.72, in 20 steps, all sets alike. The theory's longest trio curve (L) passes the 5% cut near lag 0.45 in set 1, so the cut stays inside.
- No single-swirl nudge. **New seeds and new spin-ups:** 41 to 44, 51 to 54, 61 to 64. No state or window of sets 1 to 3 is used.

| Set | N, viscosity | Step | Windows | Use, as set |
|---|---|---|---|---|
| 4 | 96, 0.0169 | 0.006 | @W4@ | 1 |
| 5 | 128, 0.0118 | 0.004 | @W5@ | 2 |
| 6 | 128, 0.0169 | 0.004 | @W6@ | 3, resolution of set 4 |

Order 4, 6, 5, for the reason in the plan. Number of windows fixed now, from a scatter trial (`trial2.log`: @TRIAL@). None is added later. @HOURS@

## A3. The gate, passed or dropped before any window (`check_trio.py`, lines pushed in 74e0c17 before its first run; `check_trio.log`)
@GATE@
A class that missed a line would have been dropped, not repaired. The gate has no self-made turbulence: V is one steady flow of one size, so it shows that carrying is out and that forgetting by viscosity is seen, not that every distortion by many sizes is read rightly.
`check_analyse2.py`: made-up windows with a known factor 0.6: @AN@

## A4. What I know already, so that nobody takes it for a blind prediction
Set 1 gave the single swirls in the moving frame: answers near the theory (f 0.94, 0.95, 0.95, 0.82), two-time averages shorter (f 0.77, 0.63, 0.45, 0.28). A trio holds one answer and two averages. If memories simply multiply,
the lengths would be 0.81, 0.81, 0.79 and 0.72 of the theory's for L, M, E and S (`set1.log`; legs of S to 32 there). So I expect "too short". Open is whether trios follow the product, forget faster or slower than it, and whether like-sized ones differ.
The product is printed beside each trio, from the single curves of set 1 for sets 4 and 6 and of set 2 for set 5. It carries no word.

**One more outcome than in section 6 of the plan:** all classes fail alike AND the product line lies in each interval of rho: the trios' shortness is that of the two-time averages; the theory's error is then that it takes average and answer for equal, not the product of three.
