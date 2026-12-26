EXAMINER REPORT  mode=LINE  commit=4dc2ae7   (Thorvald, 2026-12-26; written before any program of mine existed or ran)

Known to me beforehand, so not blind: Ragnar's card, his logs, the archive's logs (cuts 0 to 21, 1.4-2 s a map), his 3-15 hours.
Seen while reading, before computing: the archive's `least` already searches few columns (n x p), it is not a full-size solve; and
Ragnar's solver takes only (motions where S exceeds R) + 3 columns, while the archive's state A cut up to 7 more than that.
Speed is timed on one core with nothing else running. No flow is solved or stepped; averages, shear and fading are made up.

## Test 1. Fast map on the archive's one-wave S and R
States: archive's C and A, p = 2, 4, both waves, 98 unknowns, ages 1 to 10, borders 1e-4, 1e-6, 1e-8 of R's largest energy. My loop makes S
and R as the archive does. Fast = Ragnar's `solve`, untouched, tolerance 1e-3 of the border. If not certified: once more with 12 extra columns and
300 rounds (numerics only); total time counts; both counts printed. Old = the archive's `least`, untouched, same matrices.
Certificate is mine: (a) lowest eigenvalue of R - MSM and the price times the room, both within 1e-3 of the border;
(b) the gap between the value reached and the dual value of a feasible dual point, relative to the value.
Third check: full barrier solve (n^2 unknowns) on a few small cases.
| Mark | Holds | Fails | Else |
|---|---|---|---|
| 1a certified at 1e-4 and 1e-6, state C | all maps with a cut | under 80% | limits |
| 1b same M: energy taken, uv, and survivors against old, relative | <= 1e-3 | > 1e-2 | limits |
| 1c time at 98 unknowns, mean over the ten ages, 1e-6 | <= 0.2 s (0.045 x (98/64)^3 = 0.16, rounded up) | > 0.8 s | limits |
| 1d worst age (Ragnar's own line) | <= 0.5 s | > 2 s | limits |
| 1e one parity (N = 49), what the count uses: mean per map, ages without cut included | <= 0.045 s | > 0.15 s | limits |
| 1f border 1e-8 | certified, and energy taken moves <= 1% from 1e-6 | not certified in half | limits |
| 1g cuts at first age, 48 -> 96 -> 144 heights | grows <= 1.3 times per step | proportional to heights or more | limits |
A miss of 1a-1f hits the method; of 1g the growth claim. State A is reported as a warning, as in the archive.
1h (asked by the count: "30 ages"): the cap acts at every moment, so the step must be refined. State C: steps 10, 20, 40, 80 up to age 1/d; error of survivors' energy and
probe against 80. Holds: at most 1% at <= 30 steps. Fails: more than 60 needed.
*Would these kill something known to work?* The archive's own method would fail 1c by time only, not 1a or 1b: right.

## Test 2. Compressed heights
Made-up R for (u,v) at heights in one half channel; unknowns N = 64, 213, 656 (Ragnar's N) for Re_tau 180, 1000, 5000. R = sum over log-spaced
centres c of structures of size ~c with random complex amplitudes (scale-similar, positive). S = G R G^H, G = lift-up with rate ~1/y plus decay ~1/y plus a little scale-similar
smoothing, over an age proportional to height ("all": cuts at every height) or fixed ("one age"). Reference: uncompressed, border 1e-6, certified.
Two compressed forms: (H) blocks by distance, each cut to low rank at a tolerance relative to that block; (I) values at Ragnar's number of (log height, log distance) points, interpolated.
Compressed R, S -> map -> M_c. Judged with the TRUE R, S.
| Mark | Holds | Fails |
|---|---|---|
| 2a demand: largest x.McSMc.x / x.R.x over motions of R above 1e-4 of local energy | <= 1.01 | > 1.05 at every setting whose store is within 3 times the count's |
| 2b answer: survivors' -uv(y) and energy taken(y), rms over log y in worst third of heights, relative to rms of the reference | <= 1% | > 5%, same condition |
| 2c response: M acting on smooth forcing of motions (not taken from R), relative energy norm | <= 1% | > 5% |
| 2d store that meets 2b, against the count's pairs (650, 1150, 1800; times 3) | within 1x | > 3x or growing faster than Re^0.6 |
| 2e motions cut per height decade as size grows | steady within 1.3 | grows with N |
| 2f time of a map at 213 and 656 unknowns, full matrices | reported; compare with 0.045 (N/64)^3 | |
Else: limits. If 2a misses and 2b and 2c hold, compression is numerics that spoils only motions without weight: "holds with limits".
Controls: tolerance 1e-10 must pass all; tolerance 0.3 must miss 2b. If a control misbehaves: undecided.
A miss kills the form of compression (which: H or I), not the claim, unless both miss for the same reason.

## Test 3. By hand
List every factor and every missing term. The three-leg phase: worked out for all terms of the exchange, then random numbers.
One factor carries the exchange and was never tested: the separable transform on log-spaced waves with 2.1 n points across. Test: gain minus loss of a pair sum with an
exponential memory, made-up R, range 0.3 to 50; band error as in his check B. Holds: <= 1% at n = 19 waves and r = 2.1 n points. Fails: needs r > 4 n or n > 28.
Also timed: that transform's real speed, against the 2.65e9 a second he assumed.
Verdict on the total: holds if my corrected middle at 180, timed, lies in 3 to 15; with limits up to 45; fails above.
"10 to 30 evaluations": no steady solve allowed, so it can only be holds-by-argument or undecided. Undecided unless a contraction rate is on file.

## Test 4. The line
Recommend only. A rule counts if it could be written without knowing any form's cost: I state it, then apply it. The marks already hold one: "an estimate within three times of the line is timed on ten steps before anything is decided".

## Note added after a first run of test 2 (t2_a.log), lines unchanged
The first made-up setting barely used the cap: 1 to 4 cuts, all in the top height decade, 0.1% of the survivors' energy taken (archive's first age: 8%). It can't test what was asked: its
relative "taken" error divides by almost nothing. I add carrying by U(y) (phases) and stronger lift-up and unequal structures. The setting is chosen by looking at the UNCOMPRESSED
reference only: cuts in at least three height decades at 5000 and 3 to 20% taken. The first run is kept and reported.
