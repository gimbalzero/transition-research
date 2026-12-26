JUDGE REPORT  mode=GATE  item=push/memory-measured/plan.md  commit=c8dccb6  (Benedetta)

**VERDICT: FROZEN WITH CONDITIONS.** The measurement is sound and the program does it. The marks as written can't say what they claim: viscosity, exact in both curves, hides much of any error in the theory's memory.
**The run may start once C1 to C3 are pushed in plan.md.** They change words and `analyse.py` only, no window. `analyse.py` must carry them, pushed, before it reads a production window.

## Findings
1. [decides] **The marks are blunt, and blunt unevenly by class.** I kept viscosity and changed only the theory's eddy forgetting (their `theory.py`, their cut; my model spectrum, dissipation 1, E 2.25). rho would be:

| Set 1 | L | M | E | S | sizes 2.5-5 | 5-8 | 8-12.7 | 16-32 |
|---|---|---|---|---|---|---|---|---|
| no eddy forgetting at all | 1.50 | 1.48 | 1.43 | **1.13** | 1.36 | 1.51 | 1.52 | 1.15 |
| 2 x slower | 1.31 | 1.31 | 1.28 | 1.09 | 1.24 | 1.32 | 1.32 | 1.11 |
| 1.5 x slower | 1.21 | 1.20 | 1.18 | 1.06 | 1.16 | 1.21 | 1.21 | 1.07 |
| 1.5 x faster | 0.77 | 0.77 | 0.78 | 0.89 | 0.81 | 0.77 | 0.78 | 0.88 |
| 2 x faster | 0.61 | 0.62 | 0.63 | 0.79 | 0.67 | 0.62 | 0.63 | 0.78 |

 - S "holds" even if swirls never forgot by eddies at all: that line can't fail on the slow side.
 - "Fails badly" (above 1.5) can't be reached on the slow side in E or S, hardly in L. "About 2 if it never faded" (section 5) holds only without viscosity.
 - One common error reads as a difference by partner: eddies 2 x faster give D_S = -0.23, "not alike". A common factor 1.5 slower reads "alike", with S "holds" and E "fails".
 - At set 2's viscosity (stand-in on 96^3 waves) still so: no eddy forgetting gives L 1.67, E 1.57, S 1.22. "Set 2 has less" doesn't cure it.
2. [decides] **A trio's answer isn't three answers.** By my rederivation the signed reading is one leg's *answer to a nudge* times the *two-time averages* of the other two. In the theory these are equal. The plan itself quotes that in a fluid they aren't. So "singles hold, trios fail: memories don't multiply" doesn't follow if "singles" means answers. `analyse.py` stretches all three legs by the answer (GL) alone. Nor does the plan say which of its five single-swirl curves get words.
3. [decides] **Forks in the outcomes.** "Fails badly" is also "fails"; no rule says which counts when two sets are compared. Set 1 too short and set 2 too long would be "the same word". Many patterns have no row (S alone, M alone). Nothing says what a stop before set 3 allows, though set 1's word depends on set 3.
4. [limits] **"Seen so far":** no trial log is committed, nor a script for "0.50 to 0.19". The file's title says no result was looked at; the only trace is its own sentence that scatter alone was printed. The scatter bore on the number of windows and on the cut, not on 0.87 / 1.15 / 1.5. Declared, not checkable.
5. [limits] Intervals: groups of 2.2 time units, about one energy turnover (E/dissipation about 2); 40, 28 and 16 groups. New signs in each window make most scatter independent, but slow swings of the large swirls are partly missed. The theory's curve isn't resampled. A word won by less than about 0.03 is weak.
6. [limits] The resolution check also passes when set 3 is merely noisy ("or its interval holds 0"). It changes grid, step and cut-off together: a check of the whole, not of one.
7. [limits] Fluid energies swing between windows and strong windows weigh more; the theory gets the mean spectrum. My estimate is a few per cent, towards shorter fluid memory. The fluid's answer also holds what a trio feeds back to itself; that is part of the question, not a fault.
8. [minor] The 16-32 size is 16-23.5 in set 1 and 16-31.5 in set 2. The halved-step check has no script yet. That 1.5 separates "the main cause" from the rest is an argument, not a result.

## What stands
- **Signs.** z_k z_p z_q comes once in the nudge and once in the reading. For k+p+q=0 it squares to one only for the same trio or its mirror. Energy changes carry three signs, other trios an unpaired set: zero on average. Theory's answer = energies x couplings x G_k G_p G_q, gain and loss both: right, within finding 2.
- **Order of times:** labelled at the nudge, read later: the theory's. The paths' own shift is included. **Size of nudge:** none; linearised equations, white stirring drops out.
- **The theory's coefficient.** By hand, for one much larger partner, the exact short-time answer has the same factor, p²(1-m²)² U_p. The published short-time value is met: 0.528 against 0.530 C_K.
- **Program.** Bands, orderings and factors agree in `box.py`, `theory.py`, `tri.cpp`. Replayed: `check_box.py` (last 12 lines read), twins 3.5e-3, resume bit for bit: same as the logs.
- **Fairness.** Same waves, same cut-off N/3, the run's own spectrum; stirring adds nothing to either curve on average.
- **Time.** My replay: 1.4 and 3.9 s a step against 1.9 and 4.9 logged. 11 hours is fair, before the clock of 27 December 09:00.
- No number goes into an equation.

## Conditions (exact wording)
**C1. Section 5, after the definition of rho, add; the table's words and D_X then use f in place of rho, and so does the set 3 check in section 7:**
> "Viscosity is exact in both curves, so words are given on the eddy part. For each class and size, f is the factor by which the theory's eddy forgetting must be slowed for its length to equal the fluid's: G_k(t) = exp(-nu k² t) g_k(t/f), with g_k = the theory's G_k without its viscous factor, the same f for all legs, same lags and same cut. f is sought from 1/4 to 4; a length outside what this range gives counts as the end it passes. Intervals of f come from the same draws. D_X = ln f(E) - ln f(X); if the intervals of both reach an end, D_X is undecided. rho is printed beside f, with the rho of no eddy forgetting at all, and carries no word."

 And replace "So a fluid memory that never faded would show as rho of about 2, not more." by "The largest rho possible without eddy forgetting is printed for each class and size."
**C2. Section 5, last line, and section 6, row "Singles hold, trios fail", replace by:**
> "Words on single swirls are given to two curves, both moving with the fluid: the answer (paths nudged) and the two-time average; the other three are printed without a word. A trio's answer is one leg's answer times the two-time averages of the other two. *Do memories multiply?* (no mark): the trio sum again with each nudged leg stretched to the measured answer and the other two to the measured two-time average."
> "Answers and two-time averages both hold at all sizes, trios fail: memories don't multiply. If answers and averages differ, no such reading is made from the words."

**C3. Section 5, after "there is no joint word", add:**
> "The strongest word that applies is the word. 'Fails' and 'fails badly' carry a side, too long or too short; the same side in both sets is needed, and 'fails' with 'fails badly' gives 'fails'. The same holds for the sign of 'not alike'. A pattern without a row in section 6 is told class by class, without a reading. If the work stops early, only finished sets are shown: without set 2 there is no joint word; without set 3 all numbers are 'resolution not checked' and carry no word."

## May be claimed afterwards
"In steady, round, stirred turbulence at R_lambda 45 to 60, the eddy part of a trio's memory agrees (or not) with Kaneda's theory within 15%, for partners up to a few times larger or smaller."
## May not be claimed
- That form 1c is right or wrong: its cap, shear, source, walls and flatness (unequal directions) are untouched. "Holds" clears only the memory, in round flow, at this speed.
- Anything on truly distant partners (ratios here 2 to 13 and 2 to 6), on slow late tails, or on inertial sizes: 5 to 12.7 feel viscosity strongly.
- From D_S "undecided", that partners are alike. In S the scatter of ln f is several times that of ln rho; this outcome is likely.

NOT CHECKED: `check_theory.py` (read, not replayed); set 2 on its own 128^3 waves; the papers beyond our own notes; form 1c's misses of 1.8 to 2.5; the trial. My rho table uses a model spectrum, so its digits will shift a little; the pattern won't. Repository unchanged.
