# What I have seen: the deductible, both rounds

Noemi. Drawn from the two committed scripts and from a search of this session's transcript (every command and its output, scratch scripts included). No new solve.

## Read first: one more case not reported before
The **edge-stress stand-in** (second round, `F3e-edge`, script and card section 6) returns the edge stress before the pipe's area factor is applied. It has **no acting pipe term**, and it was run as a pipe at 181, 550 and 1000 in every second-round run after the first. It is still in the committed script, which I have not touched.

## (a) Forms run as a pipe at 181, 550 or 1000 with no acting pipe term
In each, the profile at y+ 5 to 40 is that of a channel at the same Re_tau. Only the bulk average differs.

| form | where | pipes run | quantity compared with pipe data |
|---|---|---|---|
| F1, local lots | round 1, committed script (3 runs) and scratch | 181, 361, 550 | rise of S+ |
| exp path L = 16, 20, 24, "nofac", mean speed and mean stress | round 1 scratch | 181, 361, 550 | rise |
| exp path L = 0.5y, 1y, 2y and 0.5, 1, 2 times the lot number, "nofac" | round 1 scratch | 181, 361, 550 | rise |
| exp path L = 0.5y, 0.7y, 1y, both averages, "nofac" | round 1 scratch | 181, 361, 550 | rise |
| one birth height at 1.5y and 2y, "nofac" | round 1 scratch | 181, 361, 550 | rise |
| birth index 2, both averages, "nofac" | round 1 scratch | 181, 361, 550 | rise |
| F3e with spreading power 0 | round 2, first full runs | 181, 550, 1000 (and 361) | l+ at y+ 5 to 40, rise |
| F3e minus the idea (v = 1) | round 2, first full runs | 181, 550, 1000 (and 361) | l+, rise |
| F3g minus the idea | round 2, one run | 181, 550, 1000 (and 361) | l+, rise |
| edge-stress stand-in | round 2, every full run after the first crash | 181, 550, 1000 (and 361) | l+, rise |
| the starter's control (not mine) | round 2, every full run | 181, 550, 1000 (and 361) | l+, rise; quoted in my card |

Every other pipe form had a term that changed the lot size, the lot count or the velocity gained: F2, F2b, F3, F3b, F3c (all), F3d, F4, "count thinning", the other scratch variants, and in round 2 F3e, F3f, F3g, fixed floor 40, no floor, floor at one deductible.

## (b) Conditions

Forms are named as sets:
- **R1** = round-1 committed: F1, F2, F2b, F3, F3b, F3c (exp, Pareto, no floor), F3d (floor 35, 40, 45), F4.
- **R1s** = round-1 scratch, about 70 variants: birth index 1 to 4 with floors 0, 9, 30, 60; path lengths 16 to 100 and proportional ones; single birth heights; count thinning; floors h0 = A, 0, 30, 40, 45 with both size distributions.
- **R2** = round 2: F3e (spreading 0, 1/4, 1/2, 1), floor at one deductible, fixed 40, no floor, edge stand-in, F3f, F3e and F3g minus the idea, F3g (spreading 1/4, 1/2, fixed 40), starter's control.

| flow, Re_tau | quantity | heights | formulas: compared, fitted or looked at |
|---|---|---|---|
| channel 5186 | bulk velocity | whole | **fitted**: A of every form (R1, R1s floor scan, R2) |
| channel 5186 | S+ | y+ 5 to 200 | compared: R1, the floor scans, F3e, F3g. Reference of every ratio: all forms |
| channel 5186 | l+ | 5 to 40 | reference of every length ratio |
| channel 5186 | U+ at the last point | centre | looked at (26.575), no formula |
| channel 5186 | -uv and l+/y+ from the packet | 5 to 200 | looked at |
| channel 109 | rise of S+ | 10 to 40 | compared: R1, R1s, R2. Used to choose forms |
| channel 109 | l+ shortening | 5 to 40 | compared: F3, floor scans, F3d, R2. Used to choose forms |
| channel 109 | S+ and l+ ratios by height (packet table) | 5 to 40 | looked at and compared (R2) |
| channel 109 | bulk velocity | whole | computed for F3, F3b, F3d, F3e, F3g; no data seen |
| channel 150 | as channel 109 | | as channel 109 (except F3f, stopped by the guard) |
| channel 130 | rise, l+ (10 and 30), bulk | | F3d evaluated as a prediction; no data |
| channel 165, 200 | l+ | 5 to 40 | F3e evaluated (pipe against channel), set beside the packet's 4 to 8% at 181; no data at these Re |
| channel 1400 | S+ | 15, 25 | F3e, F3g, fixed 40, edge stand-in: reference for E3; no data |
| forced E1, E2, E3 | S+ | 10 to 40; 15, 25 | the same forms; no data |
| pipe 181 | rise of S+ | 10 to 40 | compared: R1, R1s, R2. Used to choose forms and the spreading power |
| pipe 181 | l+ shortening | 5 to 40 | compared: F3, floor scans, F3d, R2. Used to choose |
| pipe 181 | -uv and lot speed against pipe 1000 | 10 to 40 | compared: F3 (brief's 0.21 and 0.45) |
| pipe 181 | bulk velocity | whole | compared: F3, F3b, F3d, F3e, F3g |
| pipe 181, 361, 550, 1000 | mean shortening, power in 1/Re_tau | 5 to 40 | compared: F3e |
| pipe 361 | rise, l+, bulk | 10 to 40; 5 to 40 | compared, as pipe 181 (l+ by R2) |
| pipe 550 | rise, l+, bulk | as above | compared, as pipe 361 |
| pipe 1000 | l+ and rise | 5 to 40 | compared: R2, F3 (-uv) |
| pipe 1000 | bulk velocity | whole | compared: F3, F3b, F3d, F3e, F3g |
| plate 252 | rise, l+ | 10 to 40; 5 to 40 | compared: R1, R1s (rise), R2 (F3e, fixed 40, edge, F3g) |
| plate 252 | U+ at delta99 | edge | compared: F3, F3b, F3d, F3e, F3g |
| plate 359 | rise, l+, U+ at delta99 | as plate 252 | compared, as plate 252 |
| plates 252, 359 | stress profile tau(y) | whole layer | input to the forms; printed at y+ 25 to 150 |
| annular row 28 (near channel 150) | my F3f's outcome, Re_b 2527 | bulk | **seen** in the guard's stop message; no data |
| open-channel row 22 (near channel 5186) | a fit search point, Re_b 147665 | bulk | **seen** in the guard's stop message; no data |

### Looked at only, no formula evaluated
| what | where it came from |
|---|---|
| channel 182 to 186: rise +0.057; vv+ and -uv+ against 2004 | packet |
| channel 543 to 550: rise about 0; pipe 495 to 550: +0.016 to +0.021 | packet |
| pipe 181 against channel 181: l+ 4 to 8% shorter; fits "divide Re_tau by 1.13 to 1.33" | packet, second-round page |
| pipe 181 and 1000: vv+ and -uv+ falls | packet |
| table by height of S+ and l+ ratios, all free conditions, y+ 5 to 40 | packet, second round |
| one thin-cylinder sentence (radius 21 and 43, mixing length y+ 15 to 30, against channel 182) | packet, second round |
| plane Couette: no fall of the length at Re_tau 93 to 260 | packet |
| pipe experiments, U+ and profiles, R+ 3327 to 530000 | round-1 data pack |
| plates Re_tau 359, 1271, 1989: U+, S+, uu, vv, ww, -uv profiles | round-1 data pack |
| uniform shear, grid decay, round wake tables | round-1 data pack |
| first lines of pipe_180.dat (y+ below 3) and vel_0670 (y+ below 10); headers of the LM 5186 files | data files |
| other cards: their results and the simulated values they quote at channel 109, 150, pipes 181 to 1000, plates, 5186 (l+, S+, vv, -uv/S, bulk speed, Phi) | second round: lent from above (whole), book, rest places, passengers, power ration (parts) |
| the earlier edge law's bulk errors at channel 109, 150, pipe 181, 361 | second-round page |

I opened no data file of a data-only condition. I listed the file names.

## (c) What I am not sure about
- **Pointwise evaluations.** Most scratch scans evaluated S+ at y+ 10 to 40 without solving a profile and without the guard. I count them as comparisons.
- **Whether "pipe term acting" is met by a term that acts weakly** (F3c with no floor, the thinning of counts). I list them as acting.
- **Other cards** contain many numbers. I have listed them by kind, not one by one; some may sit at data-only conditions that I did not notice.
- **Output I saw only in part** (long outputs cut off by the tool): the chooser and insurance seed file in round 1. They hold no measured numbers as far as I saw.
- **Scratch counts** (about 70 variants, about 600 comparisons) are read from the scripts, not logged one by one. The transcript shows each scratch table; it does not show the fit iterations.
- The plate data pack's Re_tau 359 layer is the same condition as the free plate 359, possibly the same file.
