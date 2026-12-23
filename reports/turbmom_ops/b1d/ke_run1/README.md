# k-epsilon run d8ae3b63de5f: how to read it

The page ([../ke_score.md](../ke_score.md), [page.md](page.md)) stays as published. The judge's audit of commit a6c1c38b
reads **upheld with limits**, and 16 of 110 was reproduced from the sealed records. What follows comes from that audit.

## May be said

"Launder-Sharma k-epsilon, with published constants and no correction, passes 16 of 110 wall rows (12 of 112 under the
first edition). The 13 rough-wall rows cannot run and count as misses; injection/suction and free shear were not run."

"On the same rows S-A passes 26, k-omega 2006 25, SST 18 and version 1 29 (18 of those on its own 45 calibration rows).
On the 97 smooth-wall rows the counts are 20, 22, 15 and 29, against 16 for k-epsilon. No ranking is claimed on small
differences."

## Limits on the passes

- **The one rotation pass is a coincidence:** the unstable wall at Re_b 31600, Ro 0.45. The model has no rotation term
  and gives the same value at Ro 0.45, 0.9 and 1.2. It is 3.9% low without rotation, where rotation lowers this wall by
  4.0%. The same solve misses the other wall by 56%, and the other 26 rows miss by 11 to 360%.
- The two KKH CP1 passes are one test, so there are at most 15 independent passes.
- Weak passes by wide limits: Superpipe 18f and 21f, sink Re_theta at K 2.5e-6, annulus outer wall at 0.111, Corenflos
  Poiseuille-type fixed wall.
- The Corenflos intermediate fixed wall contradicts KKH by 4.7 limits.
- Annulus outer wall at 0.0244: the inner wall misses by 30%.
- Supersonic CH15B, P15B, P15C: probably cancelling errors (the judge's inference).
- Ordinary passes: pipe DNS at Re_tau 3027, 6008 and 12055.

## Counts

- The step from 12 to 16 between the editions comes only from wider limits.
- At w/2 and 2w: 11 and 22 of 110; first edition 9 and 19 of 112.
- The headline 15.4% averages family scores, and F6 (45.8%) supplies half of it; the judge's plain mean is 16.9% (not
  printed by the run's tables).
- `answers.json` is not byte-reproducible (key order); the answers are the same.
- What the 1974 model was calibrated on: unknown, the paper is not held.

## May not be said

Any success with rotation; better or worse than SST; best for supersonic flow; blind; complete.
