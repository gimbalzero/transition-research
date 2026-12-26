# Plan: form 1c on a plane channel, coarse first (Emmeline, 2026-12-26)
Equations, interface and method: [bench.md](bench.md). **Form 1c has not been solved for any wall flow when this is pushed**; only the time of single evaluations on made-up averages has been measured (7 x 7 waves, 28 wall-normal modes: about 14 s; 11 x 11, 36: about 50 s).
**Question.** Does form 1c have a steady state with swirls between two walls, and can a program find it? Not: is it right. Its answer is not compared with version 1, with any benchmark row, or with data in a verdict.

## 1. Flow and sizes
Plane channel, smooth walls, Re_tau 150 (asked of `tools/b1d_row_guard.py` before and after each solve). Periodic box pi x pi/2 half gaps: a **choice**, not part of the equation, so the first answer is "in this box".

| Run | Waves up to (kx, kz) | Wall-normal modes | Ages | Start |
|---|---|---|---|---|
| A1, A2 | 7, 7 | 28 | ratio 1.15 | strong; weak-but-finite (below) |
| A3 | A1's end state | 28 | ratio 1.07, first age halved | |
| A4 | A1's end state | 28, cap border 1e-5 and 1e-7 | 1.15 | |
| B1 | 11, 11 | 36 | 1.15 | A1's end state |
| B2 | 7, 7 in a box 1.5 times as long and wide with 11, 11 | 28 | 1.15 | A1's end state |
| N | as A1, **no cap** | 28 | 1.15 | strong |
| W | A1's end state, marched in **real time** with its memory carried, 3 time units | 28 | even step | shows whether it lasts |
| R | Re_tau 80 and 40 as A1 (asked of the guard) | 28 | 1.15 | A1's end state |

Starts, both made up and fixed now: profile 16(1 - y^8) (scaled with Re_tau^0 for all runs); R = the linear response to smooth stirring in all waves with a loss of 5; energy 6 (strong) and 1 (weak-but-finite). A weak start may fall back to laminar flow without counting: laminar flow is stable here.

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

## 3. What a run is called: four words, fixed now
Residuals are taken with the memory recomputed from the state itself, not from the one before.
- **Settled:** dR/dt summed as |energy rate| over all blocks and waves is below 1% of the production of energy, the rate of the bulk velocity below 0.1% per time unit, the two-way energy balance (work of the driving = loss) closes to 0.5%, **and** no average is negative by the next line. Anything called settled is then pushed ten times further to see that the numbers don't move by more than 0.5%.
- **Negative averages:** an eigenvalue of some R below -1e-4 of the largest eigenvalue of all R, still there with half the pseudo step and with the finer ages. Smaller negative values are printed with the state, never clipped.
- **Died:** the stress <uv> carries less than 1% of the total stress everywhere and the energy falls in the last 20 rounds.
- **Didn't settle:** none of these after 400 evaluations, or energy above 1e4. The report says what was still moving, and where.

If the averages go negative on the way and come back, the word is decided at the end; the excursion is reported.

## 4. What each outcome would mean
| Outcome | Reading |
|---|---|
| A1 settled, A3 and A4 within 2% of it (bulk velocity, energy, peak of -<uv>) | form 1c has a steady state with swirls in this box at this net. Nothing about its rightness. Goes on to B1, B2, W |
| B1, B2 within 2% as well | that state is converged in net and box, and may be quoted as form 1c's answer at Re_tau 150 |
| B1 or B2 further off | **screen-grade**: "a coarse answer", with the size of the change |
| W drifts away from it | a steady state that doesn't last: said so, both halves |
| A1 dies from both starts | nothing about the equation until B1 from the strong start dies too; then "dies from these starts in these boxes" |
| Negative averages | first place, wave and height where it happens, with N beside it. The cap was meant to prevent it, so this is a result about form 1c, once it survives half step and finer ages |
| Didn't settle | the exact quantity that keeps moving, and the best residual; nothing about the equation |

**N is a control:** without the cap the eighth form is expected to go negative. If N settles without negative values the cap isn't needed here, and that is said.
**What stays unsaid in every case:** whether the friction or the profile is right; whether the state is the only one; anything about waves spaced by ratio, higher speed, other flows; the sixteen choices of the form.

**Predictions, written now.** A1 settles or goes negative, about even odds; it doesn't die. The energy sits too high and the profile too flat, because in small boxes 1c carried two to two and a half times the exact momentum. N goes negative. 30 to 100 evaluations.

**Search of our own work** (words: channel solve, Re_tau 150, fifth form channel, steady state form 1c, seventh form wall): the only plan for a wall solve of a pair closure is the fifth form's ([v2_first_channel_plan.md](../../ideas/v2_first_channel_plan.md)), judged, held, never run. No solved wall state of any form is on file.
**Cost.** At the timed speeds A1 to A4 and N take one to three hours together, B1 and B2 about as long each. Everything saves its state after each round and goes through `tools/run_resumable.sh`.
