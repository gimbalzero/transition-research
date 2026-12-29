EXAMINER REPORT  round=v7-1  part=2  commit=a62edb7  (Oddlaug)

STATUS 20:01 UTC: reading-1 grid done (CAN'T TELL by noise); running more draws (R 8, 16) and W reading 2. Expected end about 20:50 UTC.

## Set-up choices, written before any sea is read (not fixed by lines.md)
- Start times of all prods: uniform on [-4,-.5] on a .05 grid, so a held operator ends by 0. Future times .25, .5, ..., 5. Overlapping operators add.
- Kick: a^2 = .3 <|u|^2> of the settled sea, along a fixed random unit b. Operators: random, scaled so <|Ku|^2>/<|u|^2> = 1 over the settled sea.
- Seed s of a size sets net (R), prods, outputs, pasts and noise. R: the rng [7,N,s] gives couplings, losses, then b, K, c, W in that order.
- R: spin-up 40 from the exact Gaussian; loss order shuffled. W: spin-up 200 in the page's units, then every rate divided by the measured
  rate r = sqrt(<|N(u)|^2>/<|u|^2>) (couplings, losses, noise variance), so prod times and horizon are in that unit.
- W forcing: the 8 real unknowns with |k|^2<=2, equal shares of energy input .02 (energy = sum of |u_k|^2 over half the waves). "4x" = four times the input rate on |k|^2=1.
- W outputs ("linear and quadratic pushes on the four longest waves", waves (0,1),(1,0),(1,1),(1,-1)): each a fixed random phase of the push on that wave.
  Quadratic = the whole nonlinear push (at 36+ short-only pairs would do, but at 20 they give zero on two waves). Linear = its ties long x short, the long
  factor held at a reference of rms size and random phase. Also reported: linear = the four waves' own amplitudes; ties alone; pushes alone.
- Each output scaled by its rms over (H1+H2)/2. Noise n and agreement |H1-H2|/|H2| as fractions of |H2|. "r3 swapped" = halves exchanged.
- Band claim: the sea cut to the r3 waves of largest energy (their couplings, forcing and prods only; same noise), error against the full run; also half as many waves.
- Kernel: C, 32-bit, Heun; noise drawn per block of 16 draws and shared by the prodded and unprodded runs.

## Added after the first pilot sea cells (R N=8, 32; W 20), before the grid
- W seas at 36 and 60 unknowns run at .0125 (all three 60-unknown seeds tried at .025 blew up). W seas run at Heun step .025, not .05: at .05 a few draws blow up to NaN under the held operators (20 real, seed 0). Half-step check on W 20 is at .0125. R stays at .05, checked at .025.

## Second reading of the W clock, declared 20:03 UTC, after the noise was seen and before any state count below 48 had been acted on
The lines say "time unit set to the measured rms rate 1" without saying which rate. Reading 1 (above, registered) = rms nonlinear rate, .15-.18.
Reading 2 = rms vorticity, about 1.0, so the same 4 units of past and 5 of future are six times less real time. One cell seen at writing
(W 20, seed 0, 10000 draws): noise .066 against .42, r3 48, r10 19. Reading 2 is run at all three sizes, three seeds, with draws added in blocks of 10000.

## Positive control (read first): PASSES
Exact formula, checked by Heun steps (.001) of the same prods: difference under 4e-4, same r3. n = 0 (noise cancels).
| seed | r3 at N=8 | 16 | 32 | r3(32)/r3(8) |
|---|---|---|---|---|
| 0 | 8 | 15 | 29 | 3.6 |
| 1 | 8 | 15 | 28 | 3.5 |
| 2 | 8 | 16 | 27 | 3.4 |
Error with no states 1.0. Needed 2.5: met, horizon 5 kept. Note: 29 is one under the 30 at which the lines call CAN'T TELL.

## Counter check (trio), and couplings
- Trio as sea (check.py.txt): the unstirred swirls are exactly dead in the settled sea; counter reads r3 = 48, error with no states .99, n .12 (> .03),
  agreement .17, at both steps .05 and .025, seed 0, 10000 draws. So the line's own rule says CAN'T TELL on it: the operator prods act on a sea whose
  mean is zero, and the strongly damped kicks leave little at times .25-5. It is not a counter failure that can be fixed by the lines' set-up.
- Couplings alone: x.N(x) = 0 to 1e-16; energy drift over 5 time units 5e-4 (R) and 1e-4 (W) at step .05, one eighth of it at .025.
