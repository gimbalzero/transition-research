EXAMINER REPORT  mode=LINE  commit=c963cf8f49ee213cfc877da7eb2916e50bcc4383

Card 4A, form C. Nothing computed; round.md, page.md, papers not opened. (m) = memory.

**Core:** finer motion acts on an eddy as strongly as it can bear and still exist. **Forms:** C', nu=lambda u y, kappa=lambda/(1-F); C'', U'=u/(kappa y), nu=kappa u y(1-g/u^2). Scalar viscosity, slip and "largest" belong to the form.

## 1. Cheap ways to end it (paper, under ten core minutes)
- **C' slope.** 0.6243 caps lambda, not kappa. F is unfixed, and one eddy's share varies with y, so U' is no logarithm. PARKED as a law unless F is derived as a constant.
- **C'' premise.** Its medium has structure at the eddy's height through g, and counts every other motion, larger ones too, as "finer". PARKED unless larger motions' stress at that height is shown small against u^2-g.
- **C'' posedness.** g>u^2 anywhere gives negative viscosity. FORM DEAD if the branch reaches g/u^2>0.99 before a fold. The published 0.81 peak (other medium) settles nothing.
- **Bound on kappa in C''.** Energy gives kappa^2 <= int(g/y) / int(y(1-g/u^2) 2s:s); thinning removes C's cap. Ten-minute check: that quotient on the roll optimum, amplitude raised to max g=u^2. If it grows without limit with the net, no energy ceiling exists; finite, it is one sample, NO DECISION. Neither kills.
- **Finite height.** Box width sets it; no paper objection for C'.
- **Published states** (Hwang & Cossu; Rawat 2015; Hwang, Willis & Cossu 2016; m): check existence and end under raised eddy viscosity. Their Smagorinsky medium is neither C' nor C'', so no number carries over. An eddy surviving clearly more than the real-drag viscosity at its height, in the same paper's numbers, counts against the core; otherwise NO DECISION.

## 2. Deadliest larger test
**Smaller problem first:** no fold, no box optimum. Time-step one minimal box at fixed kappa=0.45 (C'') and lambda=0.45 (C'), nu_molecular to 0.
- **Line:** motion persisting over hundreds of eddy times, two nets agreeing within 2%, g<u^2: eddies exist with room to spare against 0.36-0.45. FORM DEAD (both media: CORE in trouble, not yet dead, scalar viscosity untested). Decay: NO DECISION, persistence is not existence. C' needs no F if F>=0.
- **Control:** same code with molecular viscosity reproduces a published minimal-box state; any C' state at lambda>0.6243 is a bug.
- **Cost:** 1-10 core h each (my estimate, untimed), against 50-500 for the fold.
- **Then the fold:** kappa_found<=kappa*. Above 0.45: FORM DEAD. Below 0.36: NO DECISION, since a search cannot certify the largest and C'' has no ceiling.
- Expectation, not a result: Couette's first states sit six times above its energy Reynolds number (m); with Re going as 1/lambda^2, lambda* may be well under 0.41 and this kill may not fire.
- The card's band-drain test cannot isolate one eddy; not first.

## 3. Choices that would make the slope an input (>10%)
- **Scalar viscosity:** already near the line. D78's two operators cap at 0.6243 and 0.5643, 10% apart. Then repeat the fold with the second.
- **C' or C'':** kappa differs by 1/(1-F); any F>0.09 passes 10%. Read F from a published state, then two time runs.
- **Existence or persistence:** Couette analogue 127.7 against about 325 (m) is about 60% in lambda. Fold against where the time run dies; >10% apart: input.
- **Slip:** rerun the energy ceiling with no-slip, first cell to 1e-9 (seconds); then one state. >10% and not vanishing with the cell: input.
An input with nothing forcing it: PARKED (rule 11).

## 4. Go on, and what "alive" would not show
Go on only if, with choices fixed beforehand: converged interior-box fold in 0.36-0.45, g<u^2, no persistence above it, and each switch above moves it under 10% or is forced. Not shown even then: that it is the largest, that nature sits there, the wall join and intercept, u and y off a flat constant-stress wall, the spin height; and the owner's word. Persistence at 0.45: version 3 drops C. Fold low: park.

## Where knowing 0.41 could have steered
A read its height at the stress peak. C was built after A gave 0.26. "Largest over states" and "existence" both push kappa up from any single state; F in C' can absorb any shortfall; thinning in C'' raises it further. The 0.6243 (already D78's) bounds neither C'' nor kappa in C'.
