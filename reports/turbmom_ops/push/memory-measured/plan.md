# Does the theory's memory hold, by size of partner? Plan (Dashiell, 2026-12-26; frozen with conditions, `judge/push_memory_measured_gate.md`; C1 to C3 are in the text)
**Runs:** the exact equations in a steady stirred box without mean flow, with exact small nudges and fluid particles. **Decides:** whether trios forget as Kaneda's theory says (in round, steady turbulence that is form 1c), and equally well for like-sized partners and for partners of very different size.
**Can't say:** anything on shear, walls, high Reynolds number, or how to repair the theory. No measured time enters any equation.

## 1. Known from published measurements
- *Single swirls, moving with the fluid.* Gotoh, Rogallo, Herring & Kraichnan (1993; the 1992 Kyoto report read in part): two-time averages by size decay slower than at fixed points; the theory's one-point average agrees with a steady simulation at R_lambda 46, less well in decay. Their steady comparison rescales time by the total enstrophy.
- *Answers to nudges, moving with the fluid.* Matsumoto, Otsuki, Ooshida & Goto (2021, JFM 919, A9; arXiv 2204.13435, read in part): first and only one found, R_lambda 70 to 210. Times go as k^(-2/3); the answer lasts longer than the two-time average, so the two are not equal, as the theory says they are. **But with the other order of times** (particles named late, velocity measured early). They write that the theory's own order needs particle tracking and is left to do.
- *By size of partner, or for whole trios:* nothing found in five searches (not a proof of absence).

## 2. What the theory says, on the same waves
G_k = what is left of a nudge to swirl k after a time t, moving with the fluid; U_p = measured energy of wave p; m = cosine between k and p.

    dG_k/dt = -[nu k² + sum_p k² p² (1-m²)²/|k+p|² U_p int_0^t G_p] G_k          sum over the box's own waves
    a trio's memory = G_k G_p G_q, whatever the three sizes                       (the claim under test)

`theory.py`, `tri.cpp`. Input: the run's own spectrum, so an error in the theory's spectrum can't pass for one in its memory. Beside it, without a mark: the theory's own settled state with the same stirring (`own_state.py`).

## 3. How a trio's memory is measured
**Signed nudge.** Every wave gets a random sign z (same for k and -k). At one moment add du = z N_C(z u, z u), N_C the exact exchange of one class of trios; later read the energy that class hands on, with the same signs.
- A trio's own sign appears twice and drops out. Energy changes, and effects of one trio on another, carry odd signs and average to zero. *Why it matters:* without signs a nudge changes the energies, and in the theory itself that shortens the curve from 0.50 to 0.19 at one lag. It would have been read as memory.
- For the theory the answer is then exactly sum over the class of (couplings x energies) x G_k G_p G_q.
- Three waves of a trio are read at one time, so uniform carrying cancels. No moving frame is needed.
- Nudges obey the linearised equations, so they have no size to choose.

| Class | Two legs | Third leg | Reading: energy into |
|---|---|---|---|
| **L**, partner much larger | 5 to 12.7 | 1 to 2.5 | 8 to 12.7 |
| **M**, between | 5 to 12.7 | 2.5 to 5 | 8 to 12.7 |
| **E**, like-sized | 5 to 12.7 | 5 to 12.7 | 8 to 12.7 |
| **S**, partners much smaller | 16 to 32 | 5 to 8 | 16 to 32 |

**Single swirls.** One more nudge, random and independent for every wave. Particles start on a grid at the time of the nudge; u and du are read along the nudged paths and freed of divergence, in the theory's order of times. Two-time averages from the same particles. Also printed: answer with paths not nudged, and both curves at fixed points.

## 4. Runs
Stirring white in time, round, power 1, on |k| <= 2.5; so it adds nothing to either curve on average. All waves up to N/3. Windows follow each other; four seeds, one per core. Lags: 20 equal steps to T; by then the theory's trio curves are at 1% or less.

| Set | N, viscosity | R_lambda | T | step | Windows | Use | Hours on 4 cores |
|---|---|---|---|---|---|---|---|
| 1 | 96, 0.0169 | about 45 | 0.72 | 0.006 | 120 | main | 3 |
| 2 | 128, 0.0118 | about 50 to 60 | 0.60 | 0.005 | 80 | main, second speed | 5 |
| 3 | 128, 0.0169 | as set 1 | 0.72 | 0.0045 | 40 | resolution of set 1 | 3 |

Number of windows fixed now, from the scatter of a trial (3 windows, other seeds; averages not printed): half widths of 0.03 to 0.12 in ln length there, so about 0.03 or better expected. None is added later. Trial windows aren't used. Log of the trial: `trial.log`; an earlier print of scatter with the whole window as cut, and the script behind the 0.50 to 0.19 of section 3, weren't kept.

**Order: 1, 3, 2.** Decided before the start: without set 3 no number carries a word, so a stop after 1 and 2 would leave nothing to say; a stop after 1 and 3 leaves the words of one speed. State saved after every window, resume shown bit for bit.

## 5. Readings and marks
**Length** = area under the curve divided by its start, taken from 0 to the lag where *the theory's* curve is at 5% (T if it never is). Same lags and same cut for fluid and theory. The largest rho possible without eddy forgetting is printed for each class and size. The cut was chosen after the trial showed that late lags are noise; only scatter had been printed. rho = length in the fluid / length in the theory.
Viscosity is exact in both curves, so words are given on the eddy part. For each class and size, f is the factor by which the theory's eddy forgetting must be slowed for its length to equal the fluid's: G_k(t) = exp(-nu k² t) g_k(t/f), with g_k = the theory's G_k without its viscous factor, the same f for all legs, same lags and same cut. f is sought from 1/4 to 4; a length outside what this range gives counts as the end it passes. Intervals of f come from the same draws. D_X = ln f(E) - ln f(X); if the intervals of both reach an end, D_X is undecided. rho is printed beside f, with the rho of no eddy forgetting at all, and carries no word.

 95% intervals by resampling groups of three successive windows, 2000 times.

| Word | Rule, for each class and each size |
|---|---|
| **holds** | whole interval of f within 0.87 to 1.15 |
| **fails** | whole interval outside 0.87 to 1.15 |
| **fails badly** | whole interval outside 0.67 to 1.5 |
| **undecided** | all else |

**Alike?** D_X = ln f(E) - ln f(X), X = L and S. *Alike:* whole interval inside +-0.14. *Not alike:* wholly outside. Else undecided. **The main answer is D_L and D_S.**
**A word counts only if sets 1 and 2 give the same one.** If they differ, both are told and there is no joint word. The strongest word that applies is the word. 'Fails' and 'fails badly' carry a side, too long or too short; the same side in both sets is needed, and 'fails' with 'fails badly' gives 'fails'. The same holds for the sign of 'not alike'. A pattern without a row in section 6 is told class by class, without a reading. If the work stops early, only finished sets are shown: without set 2 there is no joint word; without set 3 all numbers are 'resolution not checked' and carry no word.
**Why 15%.** The spread of the measured energy constant is 10%, and it goes as memory to the power -2/3: 15% in memory. **Why 1.5:** form 1c misses in weak shear and in the small box by factors of 1.8 to 2.5; a memory wrong by less than 1.5 could not be the main cause.
**Shape** (no mark, printed): both curves at every second lag.
Words on single swirls are given to two curves, both moving with the fluid: the answer (paths nudged) and the two-time average; the other three are printed without a word. A trio's answer is one leg's answer times the two-time averages of the other two. *Do memories multiply?* (no mark): the trio sum again with each nudged leg stretched to the measured answer and the other two to the measured two-time average.

## 6. What each outcome would mean
| Outcome | Reading |
|---|---|
| All classes and sizes hold | the memory isn't what fails in form 1c for round flow; look at the source, the cap or shear |
| Like-sized fail, L and S hold | the product of three memories breaks where nothing is small: rings or shared pushes, as the theory book suspects |
| L fails, others hold | the pull of large swirls is treated wrongly, not like-sized ones: against our present lean |
| All fail alike | the clock is off by a common factor; partner size isn't the matter |
| Answers and two-time averages both hold at all sizes, trios fail | memories don't multiply. If answers and averages differ, no such reading is made from the words. |
| Singles fail, trios hold | errors cancel |
| Undecided | said so; no more windows |

**What else could fake it.** (a) Stirring acts on the third leg of L, in the fluid only through noise that averages out. (b) At these speeds the sizes 5 to 12.7 feel viscosity; it is exact in both curves. Set 2 has less. (c) The fluid's start isn't that of a Gaussian field: start ratio printed; only lengths are marked. (d) S has trios with size ratio 2 to 6 and L 2 to 13: "very different" is modest. (e) Slow late tails lie beyond the cut: not seen, and not claimed. (f) The signs average to zero only over many trios and draws; new signs for every window and class.

## 7. Checks
*Done* (`check_box.py`, `check_run.py`, `check_theory.py`): energy trio by trio, first-order readings against differences, tangent step against twins, order in time, stirring power, particle answer against twins (3.5e-3), resume. The theory's sum at lag 0 against the simulation's own operators on Gaussian fields. The theory's damping against the published integral, 1e-3. Logs beside the scripts.
*In production:* dissipation / stirring within 10% of 1 (else the set isn't steady: no word); k_max eta at least 1.4; set 3 against set 1: ln f of every class and size differs by less than 0.10 or its interval holds 0, else set 1 gives no word; step halved on set 1 for 4 windows with the same start, same nudges and stirring off: every curve moves by at most 1% of its start.
