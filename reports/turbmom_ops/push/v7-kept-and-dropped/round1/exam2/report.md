EXAMINER REPORT  round=v7-1  part=2  commit=a62edb7  (Oddlaug)

STATUS 21:18 UTC: finished; nothing running. Numbers screen-grade.

## Verdict on S2's claim: CAN'T TELL
- **As registered (reading 1 of the W clock), every sea cell has noise n of .13 to .75 against the line's .03.** No state count can be read (r3 = 48, "never"). CAN'T TELL.
- **With more draws and a second reading of the clock** (both after seeing the noise), the counts that can be read **do not grow**: W 20 to 36 unknowns 28 to 27.5;
  R 8 to 16 swirls 11-12 to 16 (noise differs, see below). The lines also need W at 60 and R at 32, which were not reached. Still CAN'T TELL, not NOT STOPPED.
- The claim is not STOPPED anywhere. The band claim was not tested as written; a stand-in does not count against it.

## Positive control (run first): passes
Exact formula, checked by Heun steps (.001): difference under 4e-4, same r3. n = 0, error with no states 1.0.
r3 at N = 8, 16, 32: seed 0: 8, 15, 29; seed 1: 8, 15, 28; seed 2: 8, 16, 27. r3(32)/r3(8) = 3.4 to 3.6 (needed 2.5). Horizon 5 kept.
Added after (noisy.log.txt): with made-up white noise .01 to .029 on both halves it gives the same counts within 2. So the counting rule is sound there.

## Faults in the lines and the set-up, each with what it would have given
1. **The control has no noise,** so it never tested whether 10000 draws can meet n <= .03. In the seas they cannot (n .13 to .75). As written: CAN'T TELL.
2. **"rms rate 1" does not say which rate.** Reading 1 = rms of the nonlinear push over rms of u (as comp.py for R): .15-.18 in the page's units.
   Reading 2 = rms vorticity: 1.0 (1.6 at 4x). Reading 2 makes the prods and futures about six times shorter in real time; n falls from .42 to .07 at W 20.
3. **STOPPED cannot be reached in W.** r3(20) is about 28, so STOPPED needs r3(60) >= 56, with 48 pasts and "r3 >= 30: CAN'T TELL". As written: CAN'T TELL.
4. **The counter check (trio) fails as a check:** the unstirred swirls die, the counter reads r3 = 48 with n = .12 (error with no states .99, agreement .17; seed 0, steps .05 and .025).
5. **Heun at .05 blows up in W** (stiffness, not physics). Reading 1: 36 and 60 at .0125, 20 at .025 and .0125. Not run under reading 1 (NaN): W 60 seed 1, W 4x at 36 and 60.
6. **In the seas the count depends on the noise left:** R 8 seed 0 reads 16 states at n .032 and 12 at .023. Compare sizes only at matched n.

## Reading 1 (registered), 10000 draws a half. r3 = 48 everywhere. Per cell, error with no states, n, agreement: tables1.log.txt, cells.log.txt
| cell | seeds | n | error, no states | halves |H1-H2|/|H2| |
|---|---|---|---|---|
| R 8 / 16 / 32 | 0,1,2 | .13-.19 / .13-.18 / .18-.23 | .97-.99 | .18-.33 |
| W 20 / 36 / 60 | 0,1,2 (60: 0,2) | .36-.44 / .62-.66 / .68-.75 | .66-.93 | .51-1.06 |
| W 4x 20 | 0,1,2 | .45-.55 | .84-.90 | .63-.78 |
Half step on R 8: n and error unchanged. Settled seas: energy per swirl 1.00 (R); W energy .43 at t=150 and 200 (4x: 1.17).
Couplings alone: x.N(x) = 0 to 1e-16; energy drift over 5 units 5e-4 at step .05, one eighth at .025.

## Reading 2 and extra draws (read.log.txt). r3 [error with no states, n, |H1-H2|/|H2|]. 3% counts only where n <= .03
| sea | seed 0 | seed 1 | seed 2 | median r3 |
|---|---|---|---|---|
| W 20 | 28 [1.00, .024, .034] | 28 [1.00, .025, .035] | 30 [1.00, .027, .038] (30 = the cap) | 28 |
| W 36 | 27 [1.00, .023, .033] | not read (n .06, step .025) | 28 [1.00, .026, .036] | 27.5 |
| W 60 | not read (n .06) | not run | not read (n .07) | - |
| R 8 (320000) | 12 [1.00, .023, .033] | not read (n .038) | 11 [1.00, .024, .034] | 11.5 |
| R 16 (220000) | 16 [1.00, .028, .040] | not run | not run | 16 |
| R 32 | not read (n .20, 10000) | not run | not run | - |
| W 4x 20 | 29 [1.00, .024, .034] | 29 [1.00, .026, .037] | 31 [1.00, .027, .038] (over the cap) | 29 |
| W 4x 36 | 32 [1.00, .028, .040] (over the cap) | not run | not run | 32 (over the cap) |
Draws per half: W 20 80000, W 36 150000, W 60 30000 to 60000, W 4x 20 80000, W 4x 36 120000. Halves exchanged gives the same r3 within 1.
- **W flat:** 28 at 20 unknowns, 27.5 at 36 (ratio .98). The 4x uneven ride: 29 at 20, 32 at 36 (ratio 1.1, one seed at 36).
- **R:** at matched noise there is no visible growth: R 8 seed 0 also reads 16 at n .032, against 16 for R 16 at .028. At n .023-.028 the raw ratio is 1.4. One seed at 16.
- **Second output set** (the four waves' own amplitudes in place of the ties), a sensitivity: r3 = 18, 17, 18 (20 unknowns) and 16, 17 (36); 4x: 19, 18, 19 and 17. Also flat.

## Errors of 10% (not a line; readable where n < .1): states needed
R: 8 swirls 7, 9, 6; 16 swirls 9. W reading 2: 20 unknowns 17, 18, 19; 36: 15, 18, 17; 60: 17, -, 17 (n .06-.07). W 4x: 20: 18, 18, 19; 36: 16. Second output set: 11,11,12; 10,11,10; 11,-,9.

## Band claim
Lines: error of the r3 largest-energy sea waves at 60. No r3 at 60, so not applied. Stand-in (reading 2, 60 unknowns, seed 0, sea cut to those waves and their couplings,
same draws, not re-settled): 17 of 30 waves (about the 10% count) error .67; 24 of 30 error .38 (bandclock.py.txt, band.log.txt). Far above 10%: "no band does it" is not counted against.

## What the numbers do not say
- At 20 real unknowns the sea needs about 28 states at 3%, more than it has unknowns. So the count is set by the test (strong prods, 8 outputs, 48 pasts) as much as by the sea;
  with the cap at 30 there is little room to see growth. A real test needs more pasts than 48 and a noise method better than plain averaging.
- Under reading 2 the memory window is short (4 vorticity times); longer memory is untested. All states here are fitted to the run: a diagnosis, never a rule.

## Set-up choices, pushed before any sea was read (not fixed by lines.md)
- Prod start times uniform on [-4,-.5] (.05 grid), so a held operator ends by 0; futures .25, .5, ..., 5; overlapping operators add.
- Kick: a^2 = .3 <|u|^2> of the settled sea, random unit b. Operators random, scaled so <|Ku|^2>/<|u|^2> = 1 over the settled sea.
- Seed s sets net (R), prods, outputs, pasts, noise; R rng [7,N,s] gives couplings, shuffled losses, then b, K, c, W. R spin-up 40; W spin-up 200 in page units, then all rates divided by r.
- W forcing: the 8 real unknowns with |k|^2<=2, equal shares of input .02 (energy = sum |u_k|^2 over half the waves). 4x = four times the input on |k|^2=1.
- W outputs: waves (0,1),(1,0),(1,1),(1,-1), each a fixed random phase. Quadratic = the whole nonlinear push on it; linear = its ties long x short, long factor at a reference of rms size.
- Each output scaled by its rms over (H1+H2)/2. n and agreement as fractions of |H2|. C kernel, 32-bit, Heun; noise shared by prodded and unprodded runs.
## Added later (after noise or blow-ups were seen)
W step refinements; reading 2 (declared 20:03 UTC with one cell seen: n .066, r10 19, r3 48); extra draws for R and W; reading 2 runs R's and W's kernel at .05 (W 36 seed 1 at .025).
Extra draws are the lines' own remedy for CAN'T TELL. Not done: half step under reading 2; W 4x at 60; W 36 at 4x for seeds 1, 2; R at more clocks; W 60 to n .03 (would need about 250000 draws).

## Files
exam.py.txt, kernel.c.txt, check.py.txt, clock.py.txt, read.py.txt, bandclock.py.txt, noisy.py.txt, run*.sh.txt and the .log.txt files beside them.
No wall flow solved, no closed or scored file opened, nothing outside this folder changed.
