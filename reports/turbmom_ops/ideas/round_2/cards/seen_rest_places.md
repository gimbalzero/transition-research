# What "rest_places" has been run on and looked at (both rounds)

Kwame, 2026-12-23. Drawn from `rest_places.py`, `rest_places_v2.py`, the scratch scripts of round 1 (`a.py`, `b.py`, `fit.py`, `fit2.py`, `second.py`, `dbg.py`; not committed) and a search of this session's transcript. No new solves. Listed too widely on purpose.

"pipe 181/361/550/1000" means the files at Re_tau 181.1, 361.2, 550.1, 999.0. "Ran" means the formula was evaluated, whether by a solve or point by point.

## (a) Forms run as a pipe at 181, 550 or 1000 with no acting pipe term

By Ada's ruling these were the channel there. Every one below has pipe = channel at equal stress.

| form | where it ran as a pipe |
|---|---|
| **F1s** (handed in) | 181, 550, 1000: complete law, both scripts, `second.py` (181, 1000; unguarded), `dbg.py` re-ran `rest_places.py` |
| **off** (F1s with t = 0; "minus the idea") | 181, 550, 1000 (complete law) |
| F1s-N (Nikuradse busy length), with t = 100 and t = 0 | 181 |
| F6 (breaking clock) | 181, 550, 1000 |
| F8 (heavy tail), t = 100 and refitted t | 181, 550, 1000 |
| F5 (carried, flat: equals F1s) | as F1s |
| F0, F1, F1f, F1s (table form), F2, F2b, F3, F4 | 181, 550, 1000: fitted on the four pipes (`rest_places.py` section 4) |
| scratch forms, each with two busy laws (`tauS`, `ml`): unif, exp, expfl, life | 181, 550, 1000: fitted (`fit.py`) |
| scratch: one, oneclip, F2b (two busy laws); F3 with beta free and beta about 1 | 181, 550, 1000: fitted (`fit2.py`) |
| scratch: share = (mean over pipes of share × R)/R | 181, 550 (`b.py`; 361 too) |
| F1s±, F1s-L | equal F1s in a pipe; not run separately there |

**With an acting pipe term** (not in the list above): F1p (g = push; fitted on pipes 181, 550, 1000), F5p (round-pipe carried form; 181, 550, 1000).

## (b) Flow by flow

Heights are y+. "F" = fitted to it; "C" = formula compared with it; "R" = formula run, no comparison; "L" = data only looked at.

| flow, Re_tau | quantity | heights | what |
|---|---|---|---|
| channel 5186 | bulk velocity | whole | F (the constant A: F1s, F1s-N, off) |
| channel 5186 | S+, -uv (file), l+ | 5 to 80; 0 to 40 in card | reference and source of the busy shear table in every sketch, fit and inversion (F) |
| channel 5186 | S+ profile of the law | 5 to 80 | C (dbg, A-shape); R (reference in every ln ratio) |
| channel 109 | rise, mean of ln S ratio | 10 to 40 | C: every form in (a) and F1p, F0 to F4; all complete laws |
| channel 109 | -ln l ratio, mean | 5 to 40 (and 10 to 40 printed in `fit.py`) | C: same forms |
| channel 109 | S+ and l+ ratios by height (round 2 table) | 5 to 40 | C: F1s, F8; inversion (share × Re_tau, no formula); F F1s, F8 t-refit printed its rise (not fitted to it) |
| channel 109 | bulk velocity of the law | whole | R (no data) |
| channel 150 | the same four lines | same | as channel 109; F8 solve stopped by the guard, no value seen |
| channel 181 | S+ (rise 10 to 40), mixing length not computed | 10 to 40 | R: off (-0.074), F1s-N t = 100 (+0.203) and t = 0 (+0.046), plane solves, early run; compared with no channel data |
| channel 181 (slope 1/181) | rest life of F6 and of F2b, no profile | — | R, F6 printed; F2b by hand |
| channel 361 | rise; bulk velocity | 10 to 40 | R: off (complete law), F1s (`second.py`) |
| channel 1000 (slope 1/1000) | share at y+ 10 = 0.04 | 10 | R, **by hand**, F1s; written as a prediction on the first card. A data-only condition |
| channel 1400 | S+ | 15, 25 | R: off, F1s, F6, F8 (E3 reference) |
| channel 5 | largest -uv, centre share | whole | R: F1s limit |
| channel Re_tau about 20 to 140 | laminar-limit and share estimates | — | R, by hand, while building |
| forced E1, E2 (h+ 140), E3 (h+ 1400) | S+ | 10 to 40; 15, 25 | R: off, F1s, F6, F8 |
| forced, channel 150, force above y+ 60 | S+ | 10 to 40 | R: F1s (first card's prediction) |
| pipe 181, 361, 550, 1000 | S+ (ln ratio), -uv, l+ | 5 to 80 | F: forms in (a), F1p; C: complete laws, F5p; inversions |
| pipe 181, 361, 550, 1000 | bulk velocity (friction) | whole | C: F1s, off, F6, F8, F5p against the file's |
| pipe 181 | 4 to 8% longer length turned into share | 5 to 40 | inversion, no law |
| plate 252, 359 | U+ | 100 (and y ≤ delta integrated) | C: F1s, F1s-L |
| plate 252, 359 | S+, -uv, l+, momentum balance | 5 to 80 | C: F1s, F1s-L, scratch forms of `fit.py`, `fit2.py`; inversions |
| tau = 1 + y/181 (made-up layer, h+ 181) | ln S against constant stress | 10 to 40 | R: off, F1s, F1s± |
| cylinder, R+ 21 and 43 | l against constant stress | 15, 20, 30 | C with the packet's judged fact: F1s, F5c, off (formula points, no solve) |
| plane Couette, Re_tau 93 to 260 | length | 5 to 15 | C in words only (slope 0); not run |

### Looked at, no formula of mine

| flow | what | where |
|---|---|---|
| channel 182 to 186, 543 to 550 | rise; channel 186 against 2004 (vv, -uv) | packet |
| channel 182 | pipe-against-channel 4 to 8%, ratio 1.13 to 1.33 | packet, common pages |
| pipe 495 | rise (packet) | packet |
| experimental pipes, R+ 3327 to 530 000 | U_b+ table; profiles at 3327, 19778, 127920 | round 1 `datapack.txt`, first 150 lines |
| plates Re_tau 359, 1272, 1990 | U+, S+, stresses | the same |
| uniform shear | first lines of the table | the same |
| channel 5186 | A profile quoted to y+ 200 | packet |
| channel 109, 150, 181 and pipe, plate conditions | other growers' laws and their numbers, including friction of pipes 3327, 19778, 127920 | the five other first cards |
| benchmark row conditions (names and Reynolds numbers only: channel 186 and 547, open channels, an annulus) | from the guard's log lines and one listing of its row list | session output; no target or score |

Not opened: the channel 1000 files, `data/channel_dns*`, `data/pipe_dns`, plates above Re_theta 1000 other than in the data pack, librarian pages.

## (c) What I am not sure about

- **By-hand estimates.** While building I did rough arithmetic with the share formula at several Re_tau that no script records. Those I can find: 5, 20, 65, 105, 140, 150, 181 (life of F2b), 361, 1000 (channel, above). The transcript may not hold all of my reasoning.
- **Early runs that crashed or were repeated** (`rest_places.py`, about six runs; `rest_places_v2.py`, several): the first stopped after channel 109 and 150; later ones had solved pipe 181 before stopping. All their forms are in (a).
- **Heights.** Fits used 5 to 40; arrays were evaluated to 80; complete laws were solved wall to centre, so any height of those profiles existed in memory, printed or not.
- **The reference.** Every ratio used the law or the file at channel 5186, so that condition is used in all of them.
- **Counts** on the cards (about 260 comparisons; 151 solves in the last run) are approximate.
- Whether "pipe 181" results should also burn the open-channel twins of 186 is the ruling's matter; the channel solves at 181.1 above are within 2.9% of the channel row at 186.3.
