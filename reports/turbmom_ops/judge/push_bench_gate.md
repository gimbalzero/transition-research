JUDGE REPORT  mode=GATE  item=push/bench/plan.md, bench.md, v2_bench.py, v2_bench_cap.py  commit=610d5881  (Lorcan, 2026-12-26)
**VERDICT: FROZEN WITH CONDITIONS.** Checks C1 to C9 may start now. No run of section 1 starts before conditions 1 to 6 are in the plan, word for word.
The coded equation is form 1c. But the search loop isn't written, two rules can give the wrong word, and the arithmetic border alone can make averages negative.

## 1. Is it form 1c? Yes, for the steady equation
By reading: (E1) to (E3) follow from equation.md (2) to (5) and walls.md section 1. The partial integrations in h leave nothing at the walls. The factors 2, 4 and 1/2 are right. h sums over pairs whose third wave lies outside the net, as the form says. M is the judged map, spare choice for singular survivors included. C1 and C2 replayed: they hold; the plain h there solves the pressure another way.
| Added or simplified | Kind |
|---|---|
| Evenly spaced waves up to K, wall-normal modes, age net, last age, cap once per age step | numerics, must settle (A3, B1) |
| Border for nearly empty motions | numerics only if shown; **finding 1** |
| Pseudo time, linear solver, cap tolerance | numerics; the end state must not depend on them |
| Box pi x pi/2 | choice until B2 agrees |
| **Plane-average swirl (0,0) set to zero, in R and in h** | **choice in a finite box; not named in plan.md or bench.md** |
| Mirror and left-right symmetry imposed | restriction: other states aren't seen |
| Steady memory during the search | the search path is **not** form 1c's motion in time |

## 2. Findings
1. [decides] **The border makes averages negative and can hold motions empty.** Left-out motions have no memory, so f.X f = 0: the exchange gives them nothing directly, only cross terms. One evaluation on a made-up state (3 x 3 waves, 20 modes, Re_tau 150), wave (0,1) of the net, one step of 0.01, lowest value over that wave's largest:

   | Border | 1e-4 | 1e-6 | 1e-9 | no cap |
   |---|---|---|---|---|
   | Energy given to the weakest motion | 0 | 0 | 7.5e-4 | 7.7e-4 |
   | Lowest value | **-2.8e-3** | **-7.1e-5** | +7.3e-5 | +7.0e-5 |

   All three waves looked at change sign the same way. So "negative" can be the program's doing, and a settled state can rest on motions that never got back in. The plan tests the border only after A1 has settled, and half step and finer ages don't test it. (At 1e-9, 9 of 384 maps had no certificate.)
2. [decides] **The search loop isn't in the commit.** `renew()` is named in a docstring only. Missing: pseudo step, first and last age, shape of the stirring, what "energy 6" measures, the program that gives the word, W's program.
3. [decides] **"Negative averages" is claimed as a result about form 1c even on the way through pseudo time.** That path isn't form 1c's motion. Nor does the plan say which word wins when two fit, or when "still there" is read.
4. [decides] **W can't show instability.** Marched from its own steady state without a disturbance, an unstable state stays put but for small errors. "Drifts away" has no line.
5. [decides] **The row guard prints Re_b, so it gives the bulk velocity away** (tried with made-up numbers). At Re_tau 150 it says "can't tell" before the solve and stops for U_b+ near 19 (open-channel row 17, Re_b 2850). Channel row 0 is at Re_tau 186: a converged U_b+ at 150 would give both rows to a few per cent.
6. [decides] If A1 dies, B1 "from A1's end state" starts from nothing; the plan's own reading needs B1 from the strong start.
7. [limits] No momentum line. The slowest viscous layer needs about 60 time units, so 0.1% per unit can still mean several per cent of bulk velocity. Traces can cancel within a wave.
8. [limits] A map without certificate is used and only counted. Negative values are measured against the largest wave, so a weak wave could be wholly negative unseen.
9. [limits] Worst case 400 evaluations: A and N about 14 h, B1 and B2 about 11 h. All of it doesn't fit before 27 December 09:00. Timing log not committed; the timed speeds are plausible (I find 18 s for one capped memory on 2 cores, 950 maps), but heavier cutting can be several times slower.
10. [minor] Run R has no line in the outcome table. No resume test is named.

## 3. Checks
C1 to C9 suffice for the parts: energy, laminar flow, linear response, equal energy, cap, two starts, a second program. C3 and C6 cover the laminar and linear limits. Missing: momentum, the border, all in the conditions. No second program solves form 1c itself; that limits the claim.

## 4. Can it miss a state or invent one? Both
*Miss:* states that swing, break a symmetry, or need another start; R = 0 attracts. *Invent:* by the border, by too coarse a net, or as a steady state that doesn't last. The conditions catch the invented ones; the missed ones only limit the wording.

## 5. Conditions: replacement wording
**1. Section 1, after the starts:** "Ages: first 0.01, ratio 1.15, last 1.5; A3: first 0.005, ratio 1.07, last 3. Pseudo step at most 0.05; half of it where 'half step' is asked. Stirring: in each block and wave exp(-e/e5) in the motions of the viscous operator, e its eigenvalues, e5 the fifth smallest, the same strength in all waves. Energy: `Channel.total(R)`. The plane-average swirl (0,0) is left out, a choice in a finite box. The search loop, the starts, W and the program that gives the word are committed, with the log of C1 to C9 and a stop-and-resume shown bit-identical, before A1 starts; their numbers are those of this page."
**2. Section 1, row A4:** "A1's end state with border 1e-5 and 1e-7; and with border 1e-6 after adding 1e-5 of the largest eigenvalue of each block and wave, times the unit matrix, to that block and wave. All three within 2% of A1, or A1 is called 'depends on the border' and nothing is said about the equation."
**3. Section 3, the four words, replaced by:** "Read at the end of a run, first line that fits:
 - **Didn't count:** a map without certificate, or a linear solve missing 1e-6, in the last evaluation.
 - **Died:** |<uv>| below 1% of the wall stress at all heights and the energy fell in each of the last 20 rounds. Means: this search ended without swirls.
 - **Settled:** the sizes of all eigenvalues of dR/dt, summed over blocks and waves, below 1% of the production; work of the driving = loss to 0.5%; nu U' - <uv> + y below 0.005 of the wall stress at all heights; no negative average. Then all these residuals are made ten times smaller; the numbers move by at most 0.5%, or it isn't settled.
 - **Settled but negative:** the same, but an eigenvalue of R lies below -1e-4 of the largest of all R, or below -1e-2 of the largest of its own block and wave where that wave holds over 1e-4 of the energy. It is a result about form 1c's steady equation only if it is found again with border 1e-7, with A4's added energy, with A3's ages and on B1's net.
 - **Didn't settle:** everything else, after 400 evaluations, at energy above 1e4 or at the clock. Negative values on the way are reported and say nothing about form 1c."
**4. Section 1, row W:** "A1's settled state, settled once more on even ages of 0.02, then marched twice in real time for 3 units with its past kept, R at the start times 1.05 and times 0.95. *Lasts for 3 units:* the energies of the two differ less at the end than at the start, and both are within 5% of A1's. *Doesn't last:* they differ by more than at the start. Else no answer. C9 must hold with this program. Longer times and other disturbances stay unsaid."
**5. Section 4, printing:** "Bulk velocity, friction, mean profile, the profile of <uv>, Re_b and loss in wall units are neither printed, plotted nor committed, at any Re_tau and any resolution, saved states included (hash and size only); between runs only their change in per cent is printed. The row guard writes to a closed file; the log says 'clear' or 'stopped by the guard', and after a stop the run gives no further output and the coordinator decides. Printed: the word, residuals, budgets in per cent, energy, share of <uv>, uu, vv, ww by wave and height each scaled to its own maximum (<uv> by wave only), number of cuts, lowest averages. With A3, A4, B1 and B2 all within 2%: 'form 1c has a steady state with swirls at Re_tau 150, settled in net, ages, border and box, found by one program'. With anything missing: screen-grade. R says 'lives', 'dies' or 'no answer' only, screen-grade."
**6. Section 4, row 'A1 dies', and Cost:** "If A1 dies, B1 and B2 start from the strong start. Order: A1, A2, A4, A3, B1, W, B2, N, R. No run starts after 27 December 05:00 UTC; at 07:30 whatever runs is saved and reported as 'not finished'. Runs left out are named 'not run'. State saved after every round, copied to a second place at least every 30 minutes."

## 6. May be claimed, once the lines above are met
The sentences in condition 5; "dies from these starts in these boxes in this search"; "settled but negative" with its four repeats.
**May not be claimed:** that form 1c is right, wrong, alive in general, or without a steady state; that a state lasts beyond 3 units; anything about friction, slope, version 1, a row, or other speeds; that failing to settle says something about the equation.
**Clock:** a first answer (A1, A2, A4) can end by 27 December 09:00; the full table only if runs settle in about 100 evaluations. The predictions and "nothing solved" are declared; the history shows no solve, which can't prove it.
**Not checked:** C3 to C9 (not written yet); correctness of the linear solver beyond reading; an exact proof of the cap's certificate; the papers. Nothing was solved: single evaluations on made-up averages only. My 5% and 1e-2 lines are choices.
