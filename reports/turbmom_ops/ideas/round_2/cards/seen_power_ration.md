# What Astrid has seen (power ration, both rounds)

Drawn from the two card scripts and a search of the session transcript (every command and its output). No new solves. "Ration" = P = t g(y),
g from channel 5186. Heights are y+. "Compared" = a formula's number set beside data or the brief. "Fitted" = a constant set there.
"Looked" = seen, no formula of mine set beside it. Forms: F1, F1b, F3 (pointwise), F2k (band 10-40), F2n (same on a Nikuradse length),
F2w (weights 1/y over 10-100 or g, and in the first scan a 0-40 band), F4
(clock sqrt(k)/L, never solved), F2e (band 5.9-36), F2y (0-17.7), F2a (pipe area weight), Ky (wall length alone, no ration), Nik
(Nikuradse length alone, no ration), held (F2k or F2n with lambda kept), ctl (`starter.control()`).

## (a) Forms run as a pipe at Re_tau 181, 550 or 1000 with no acting pipe term

**All of them. No form of mine ever had an acting pipe term.** Where a pipe was run, only the bulk average used the pipe's area.

| form | 181 | 550 | 1000 | what was produced |
|---|---|---|---|---|
| ration against pipe data (seed, F0) | x | x | x | P/t, ceiling |
| F2n; F2w on the Nikuradse length (1/y, g) | x | x | x | bulk velocity; shear |
| Nik, Ky (controls of round 1) | x | x | | bulk velocity |
| F2k; F2w on the wall length (1/y) | x | x | x | bulk velocity; shear; lambda |
| F2k held, F2n held | x | x | x | shear, bulk velocity |
| F2k second code | x | | | lambda, bulk velocity |
| F2e, F2y | x | x | x | shear, lambda, bulk velocity, "no root" |
| F2a (area weight changes lambda by 0.4% or less, so it does not act) | x | x | x | lambda |
| ctl | x | x | x | shear, bulk velocity |

F1, F1b, F3 and the low-Re and residual checks used t = 1 - y/181 with no flow named; they are channel 181 as much as pipe 181.

## (b) Every condition

### Conditions at or near benchmark rows (channel 181-186, 550, 1000, and their pipe runs)

| flow, Re_tau | quantity | heights | what |
|---|---|---|---|
| channel 181 (t = 1 - y/181) | lambda and band residual, F2k, F2w (g, 0-40, 1/y) | 0-100 | compared with the brief's shortening 0.24 (pipe 181's) |
| channel 181 | S rise 10-40 and S at 5, 10, 20, 40: F2n, F2w, F2k, Nik, Ky | 5-40 | **compared** with the brief's 0.057 (F2n 0.056; F2k 0.075; 1/y 0.116) |
| channel 181 | bulk velocity: the same forms | whole | printed; no data beside it |
| channel 181 | S, ceiling, flat stretch: F1, F1b, F3 | 0-40 | formula only |
| channel 550 | S rise and S at 5-40, lambda, bulk velocity: F2n, F2w, F2k, Nik, Ky | 5-40 | **compared** with the brief's "about 0" |
| channel 1000 | the same, without Nik and Ky | 5-40 | printed; no number beside it |
| channel 1000 (Lee & Moser files) | production minus dissipation, its zeros, export summed from the wall | 0-150 | **looked** (data only, round 2); not used in a law |
| channel 182-186, 543-550 (brief) | S rise | 10-40 means | looked; compared as above |
| channel 184, 186, 2004 (packet, seeds) | -uv, vv, P, P/t | 10-40, one point at 20 | looked |

No channel file at 180, 550, 950, 2000 or 4200 was opened (the data folders were only listed). The brief's channel heights at 5186 are its own.
Pipe 495-550 rise (brief +0.016 to +0.021) was compared with my pipe 550.

### Conditions free for a formula

| flow, Re_tau | quantity | heights | what |
|---|---|---|---|
| channel 5186 | S, -uv, P, dissipation, transport terms, k, balance | 0-5186 | looked; **source of g** |
| channel 5186 | bulk velocity 24.077 | whole | **fitted: A**, for F2k, F2n, each F2w, F2e, F2y, Nik, Ky (round 1: A 29.11, 29.03, 23.19, 23.24, 23.51, 23.14, 29.53; round 2: 28.89, 34.65) |
| channel 5186 | where P = dissipation (5.9, 36.0) | 0-100 | **chosen on it: the F2e band**; 17.7: the F2y band |
| channel 109 | S rise, S at 5-40, lambda, bulk velocity: F1 to F3, F2k, F2n, F2w, F2e, F2y, Nik, Ky, held, ctl | 0-109 | compared with the brief's 0.140 and 0.34 |
| channel 109 (packet table) | S and l ratios; P/t = l² S³ | 5-40 | compared with the ration over five bands (round 2) |
| channel 150 | as channel 109 | 0-150 | compared with 0.073, 0.20, and the table |
| channel 361 | S rise, lambda, bulk velocity | 0-361 | printed; no data |
| channel 1400 | F2k, with and without a dip (E3) | 15, 25 | formula only |
| pipe 181 (El Khoury) | S, -uv, P, dissipation, k, t, l | 5-100 | **compared** with the ration (P/t, ceiling) and with F2k's length and shear profile |
| pipe 181 | bulk velocity 14.64 | whole | compared (F2k, F2n, F2w, controls); F2k chosen over F2n partly on it |
| pipe 181 | rise 0.110, shortening 0.24; table ratios | 5-40 | compared |
| pipe 181 | k against channel 5186, beside P/t: the F4 test (k at 361-1000 and the plate printed with it) | 5-30 | compared |
| pipe 361 | the same quantities as pipe 181 | 5-100 | compared (ration, shear profile, bulk 16.20, rise 0.034, length) |
| pipe 550 | the same | 5-100 | compared (ration, shear profile, bulk 17.27, rise, length) |
| pipe 1000 | S, -uv, P, dissipation, k; bulk 18.87 | 5-100 | compared (ration, bulk); shear profile looked |
| pipe 3327, 19 778, 127 920 (superpipe) | friction as bulk velocity | whole | compared with F2k |
| pipe 3327, 19 778, 127 920 | mean velocity profiles | y/R 0.003-0.73 | looked |
| pipe 6617, 8536, 14 849, 32 870, 54 530, 216 980, 284 260, 530 030 | bulk and centre velocity | whole | looked (data page) |
| plate 252, 359 | S, -uv, t, P, P/t, k | 5-100 | compared with the ration (round 1) |
| plate 252, 359 | rise over 10-40 | 10-40 | compared with F2k (lambda from the file's stress) |
| plate, Re_tau 359, 1272, 1990 (data page) | U, S, uu, vv, ww, -uv | 1-2400 | looked |
| plate 252, 359 (packet table) | S and l ratios | 5-40 | looked |

### Without data

Channel-like t at Re_tau 45-109 (low-Re roots, ceiling); t = 1 + y/181 and 1 + y/109; E1, E2; thin cylinder R+ 21 and 43 (compared with the
packet's one sentence on a cylinder).

### Seen and never used

Homogeneous shear runs and tunnels, grid-decay exponents, disk and round wake (round 1 data page). Other cards' first 45 lines, among them
Viktor's table of -uv/S ratios at channel 109, 150, pipe 181-1000, plate 252, 359, and others' laws and rises. The second-round page: what a
y/h-only law (Cess) gives at channel 109, pipe 181 and the plate, and facts on pipe against channel near 181. The other five picks in
`chooser.md`, the other seeds in `measurements.md` (numbers at channel 109-186, pipe 181-522, 2004, 5186).

## (c) What I am not sure about

- Whether numbers I computed but that scrolled past in a long output count as "compared". I have listed them as compared wherever the brief's
  number for that condition was in front of me.
- F2w with weight g has no root at channel 109. On the wall length I saw only its roots (109-550); on the Nikuradse length also its
  shear and bulk velocity (150-1000).
- "Near 181": my formula runs are at 181.0; the brief's channel figure spans 182-186.
- Whether the other cards' and the second-round page's numbers shaped round 2 choices. I know of none; the bands F2e and F2y came from the
  channel 5186 budget.
- Counts of evaluations on the cards are estimates; this list is by condition and does not count them.
- Tool output can be cut short in the transcript's display; I searched the stored transcript, but did not re-run anything to confirm it is whole.
