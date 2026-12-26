# Plan: form 1c on a plane channel, coarse first (Emmeline, 2026-12-26)
> **Judge: FROZEN WITH CONDITIONS** (Lorcan, `judge/push_bench_gate.md` on the coordinator's branch, ruling on commit 610d5881). The six conditions stand below word for word, marked *(condition n)*; they replace what stood there.
Equations, interface and method: [bench.md](bench.md). **Form 1c has not been solved for any wall flow when this is pushed**; only the time of single evaluations on made-up averages has been measured (7 x 7 waves, 28 wall-normal modes: about 14 s; 11 x 11, 36: about 50 s).
**Question.** Does form 1c have a steady state with swirls between two walls, and can a program find it? Not: is it right. Its answer is not compared with version 1, with any benchmark row, or with data in a verdict.

## 1. Flow and sizes
Plane channel, smooth walls, Re_tau 150 (asked of `tools/b1d_row_guard.py` before and after each solve). Periodic box pi x pi/2 half gaps: a **choice**, not part of the equation, so the first answer is "in this box".

| Run | Waves up to (kx, kz) | Wall-normal modes | Ages | Start |
|---|---|---|---|---|
| A1, A2 | 7, 7 | 28 | ratio 1.15 | strong; weak-but-finite (below) |
| A3 | A1's end state | 28 | ratio 1.07, first age halved | |
| A4 | see condition 2 below | 28 | 1.15 | A1's end state |
| B1 | 11, 11 | 36 | 1.15 | A1's end state |
| B2 | 7, 7 in a box 1.5 times as long and wide with 11, 11 | 28 | 1.15 | A1's end state |
| N | as A1, **no cap** | 28 | 1.15 | strong |
| W | see condition 4 below | 28 | even, 0.02 | A1's settled state |
| R | Re_tau 80 and 40 as A1 (asked of the guard) | 28 | 1.15 | A1's end state |

*(Definitions, added 26 December after a second reader's questions: waves "up to 7" are indices 0 to 7; energy is half the integral of tr R from -1 to 1, summed over all waves; more in `definitions.md`.)*
Starts, both made up and fixed now: profile 16(1 - y^8) (scaled with Re_tau^0 for all runs); R = the linear response to smooth stirring in all waves with a loss of 5 (of the amplitude, 10 of the energy: `definitions.md`, Q8); energy 6 (strong) and 1 (weak-but-finite). A weak start may fall back to laminar flow without counting: laminar flow is stable here.

*(condition 1)* Ages: first 0.01, ratio 1.15, last 1.5; A3: first 0.005, ratio 1.07, last 3. Pseudo step at most 0.05; half of it where 'half step' is asked. Stirring: in each block and wave exp(-e/e5) in the motions of the viscous operator, e its eigenvalues, e5 the fifth smallest, the same strength in all waves. Energy: `Channel.total(R)`. The plane-average swirl (0,0) is left out, a choice in a finite box. The search loop, the starts, W and the program that gives the word are committed, with the log of C1 to C9 and a stop-and-resume shown bit-identical, before A1 starts; their numbers are those of this page.

*(condition 2, row A4)* A1's end state with border 1e-5 and 1e-7; and with border 1e-6 after adding 1e-5 of the largest eigenvalue of each block and wave, times the unit matrix, to that block and wave. All three within 2% of A1, or A1 is called 'depends on the border' and nothing is said about the equation.

*(condition 4, row W)* A1's settled state, settled once more on even ages of 0.02, then marched twice in real time for 3 units with its past kept, R at the start times 1.05 and times 0.95. *Lasts for 3 units:* the energies of the two differ less at the end than at the start, and both are within 5% of A1's. *Doesn't last:* they differ by more than at the start. Else no answer. C9 must hold with this program. Longer times and other disturbances stay unsaid.

## 2. Checks before any of it (made-up averages or stirring given by hand; no turbulent flow)
| # | Check | Line |
|---|---|---|
| C1 | Partner sums F, S and fading h against plain sums over all pairs written without transforms or symmetry | 1e-10 |
| C2 | Energy of the exchange at each age; h not negative | 1e-12; -1e-12 |
| C3 | Laminar flow is a solution; the linear operator against the published least stable wave (Orszag 1971: Re 10000, wave 1, c = 0.23752649 + 0.00373967 i) | 1e-10; 1e-6 |
| C4 | Equal energy in all motions, no viscosity, no mean flow: exchange zero (rate closure) | 1e-12 |
| C5 | **First user:** a closure with exact linear motion and one loss rate put in by hand, stirred by a given force, with its mean flow, at low speed: steady state against a second program written by somebody who sees only the equations | bulk velocity and energy 0.5% |
| C6 | The same with the exchange off: linear response, by a third way (closed sum over decaying motions) | 1e-6 |
| C7 | Form 1c under the same given stirring: two starts, two pseudo steps, same end | 0.1% |
| C8 | The cap: certificate of every map; G R G^H <= R after it | border x 1e-3 |
| C9 | Real-time marching of C5's closure ends in the same state as the bench | 0.5% |

If C1 to C4, C6 or C8 miss, nothing of section 1 starts. If C5, C7 or C9 miss, the judge or Ada decides first.

## 3. What a run is called *(condition 3)*
Residuals are taken with the memory recomputed from the state itself.

Read at the end of a run, first line that fits:
 - **Didn't count:** a map without certificate, or a linear solve missing 1e-6, in the last evaluation.
 - **Died:** |<uv>| below 1% of the wall stress at all heights and the energy fell in each of the last 20 rounds. Means: this search ended without swirls.
 - **Settled:** the sizes of all eigenvalues of dR/dt, summed over blocks and waves, below 1% of the production; work of the driving = loss to 0.5%; nu U' - <uv> + y below 0.005 of the wall stress at all heights; no negative average. Then all these residuals are made ten times smaller. For this step the momentum residual is the mean flow's own: the largest size over y, from -1 to 1, of the integral from y = -1 of sum_n phi_n (dU/dt)_n, with (dU/dt)_n = drive(R)_n - nu mu_n U_n taken from the same state, below 0.0005 of the wall stress. The point-by-point miss stays below 0.005; it is printed, with its floor (the same miss with U put at the steady state of the state's own R). The numbers move by at most 0.5%, or it isn't settled. This holds for every run. Each run also reports the word under the wording of 610d5881's gate; where they differ, both stand in the same sentence.
   *(changed 26 December, 06:28 UTC, while A1 ran without a word; ruling by Aldous, `judge/push_bench_momentum_line.md`. The frozen wording was: "Then all these residuals are made ten times smaller; the numbers move by at most 0.5%, or it isn't settled." Reason: the old line mixes settling with resolution, so it can fail a state that has settled.)*
 - **Settled but negative:** the same, but an eigenvalue of R lies below -1e-4 of the largest of all R, or below -1e-2 of the largest of its own block and wave where that wave holds over 1e-4 of the energy. It is a result about form 1c's steady equation only if it is found again with border 1e-7, with A4's added energy, with A3's ages and on B1's net.
 - **Didn't settle:** everything else, after 400 evaluations, at energy above 1e4 or at the clock. Negative values on the way are reported and say nothing about form 1c.

## 4. What each outcome would mean
| Outcome | Reading |
|---|---|
| A1 settled, A3 and A4 within 2% of it (bulk velocity, energy, peak of -<uv>) | form 1c has a steady state with swirls in this box at this net. Nothing about its rightness. Goes on to B1, B2, W |
| B1, B2 within 2% as well | that state is converged in net and box, and may be quoted as form 1c's answer at Re_tau 150 |
| B1 or B2 further off | **screen-grade**: "a coarse answer", with the size of the change |
| W drifts away from it | a steady state that doesn't last: said so, both halves |
| A1 dies *(condition 6)* | If A1 dies, B1 and B2 start from the strong start. |
| Settled but negative | as in condition 3, with its four repeats |
| Didn't settle | the exact quantity that keeps moving, and the best residual; nothing about the equation |

*(condition 5)* Bulk velocity, friction, mean profile, the profile of <uv>, Re_b and loss in wall units are neither printed, plotted nor committed, at any Re_tau and any resolution, saved states included (hash and size only); between runs only their change in per cent is printed. The row guard writes to a closed file; the log says 'clear' or 'stopped by the guard', and after a stop the run gives no further output and the coordinator decides. Printed: the word, residuals, budgets in per cent, energy, share of <uv>, uu, vv, ww by wave and height each scaled to its own maximum (<uv> by wave only), number of cuts, lowest averages. With A3, A4, B1 and B2 all within 2%: 'form 1c has a steady state with swirls at Re_tau 150, settled in net, ages, border and box, found by one program'. With anything missing: screen-grade. R says 'lives', 'dies' or 'no answer' only, screen-grade.

*(condition 6, order and clock)* Order: A1, A2, A4, A3, B1, W, B2, N, R. No run starts after 27 December 05:00 UTC; at 07:30 whatever runs is saved and reported as 'not finished'. Runs left out are named 'not run'. State saved after every round, copied to a second place at least every 30 minutes.

**N is a control:** without the cap the eighth form is expected to go negative. If N settles without negative values the cap isn't needed here, and that is said.
**What stays unsaid in every case:** whether the friction or the profile is right; whether the state is the only one; anything about waves spaced by ratio, higher speed, other flows; the sixteen choices of the form.

**Predictions, written now.** A1 settles or goes negative, about even odds; it doesn't die. The energy sits too high and the profile too flat, because in small boxes 1c carried two to two and a half times the exact momentum. N goes negative. 30 to 100 evaluations.

**Search of our own work** (words: channel solve, Re_tau 150, fifth form channel, steady state form 1c, seventh form wall): the only plan for a wall solve of a pair closure is the fifth form's ([v2_first_channel_plan.md](../../ideas/v2_first_channel_plan.md)), judged, held, never run. No solved wall state of any form is on file.
**My reading where the wording leaves room.** Everything the search does is in `src/turbmom/v2_bench_run.py`: plain steps that move the state by about a tenth, never above 0.05, then mixing of the last eight rounds (Anderson) at 0.05. If the numbers move by more than 0.5% while the residuals fall tenfold, the word is *didn't settle*. A state goes to another net by linear interpolation in kx and kz and by its values in y.
**Cost.** At the timed speeds A1 to A4 and N take one to three hours together, B1 and B2 about as long each. Everything saves its state after each round and goes through `tools/run_resumable.sh`.

**Note, 2026-12-26 06:15 UTC, with A1 under way and no word yet.** Fitzwilliam reports (round field; and one made-up wall state without cap) that a renewal that holds F and S removes only 1 to 7% of the error a round, so a small residual can come long before the answer. A1 keeps the frozen loop and lines. His `renew_together` and his ratio-spaced net are **not** used in it.
Proposed, not yet allowed: after A1's word, the same state carried on with `renew_together` on the same even net, as an added test of whether it had really arrived. The ratio-spaced net is another setting (no box, energy to 0.3% and not 1e-12) and needs its own lines.

**How both words are given (program, 2026-12-26).** A run goes on until the word under the changed line is given. If the old line could still be met there (floor below 0.0005), it goes on until that one is met too, or to 400 evaluations; if it can't, the old word is "didn't settle". A1 was stopped after a saved round and continued with the changed program; its log names the round. The two programs differ in this line only.

**Departure in order, 2026-12-26 07:16 UTC, made after A1's word was known, decided by Ada.** A1 didn't settle (400 evaluations, both momentum lines), so A4 and A3, which start from its settled state, wait. A2 is paused at a saved round; V-A1, the second attempt of [arrival.md](arrival.md), runs first, exactly as that page says; then A2 goes on to its frozen end, then N. No line, word or setting changes. If V-A1 ends without an answer or with negative averages it isn't tuned.
