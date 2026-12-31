# R3, weak shear on the 50 waves (Eleonora, examiner, 2026-12-25)

**Reading: UNDECIDED.** F/X runs from 0.59 to 0.98, on both sides of the two limits. X is never near zero. The setup is well defined: the set is one of labels, so no wave leaves it.

| Sigma_box, stirrers | a t | X any | F | F/X any | linear | Gaussian |
|---|---|---|---|---|---|---|
| steady | 1 | 0.325 | 0.317 | 0.976 | 0.974 | 0.973 |
| | 2 | 0.465 | 0.376 | 0.809 | 0.805 | 0.806 |
| | 3 | 0.490 | 0.287 | **0.587** | 0.586 | 0.586 |
| new every 2 | 3 | 0.565 | 0.481 | 0.851 | 0.843 | 0.849 |
| new every 1 | 2 | 0.506 | 0.474 | 0.938 | 0.936 | 0.934 |
| | 3 | 0.594 | 0.547 | 0.920 | 0.917 | 0.918 |

Times not listed equal the steady case. Sampling error of F/X: at most 0.002.

## Controls
- F is my own program. Stirrers off: F = X to 8e-8. S = 0: F gives 0.870; X equals my first program draw by draw (2e-14).
- X against a separate solution: 8e-6. Halved steps: X 0.002%, F 0.05%.
- Two seeds of 16000 draws: at most 0.7% apart. S = ±0.025: X within 0.6%, F within 0.3%.
- Stirrers a tenth as strong: what stirring takes from Sigma agrees between F and X to 0.5 to 1.2%.

## What can be seen, unmarked
- **F is low everywhere, more so the longer the same stirrers act.** Miss at a t = 3: 41% steady, 15 and 8% renewed every 2 and 1.
- **Polarisation hardly matters:** F/X differs by at most 1%, unlike in the emptied wave.
- F also grows too fast (g at a t = 3: 0.872 against 0.746). That explains only part: without dividing by energy the ratio is still 0.67.
- My prediction: undecided (right); at least 0.75 at a t = 3 steady (wrong).

## Beside it, unmarked: emptied wave, fading over kept triads only
Miss against exact (any polarisation), maker's programs, step 0.025.

| Loaded pair, a t | Total: no cap | 1c | Loaded: no cap | 1c |
|---|---|---|---|---|
| (1,1,0), 3 | +9% | -7% | +45% | -19% |
| 6 | +13% | -6% | -15% | -37% |
| (1,1,1), 3 | +17% | +0% | +198% | +75% |
| 6 | +20% | 0% | -15% | -34% |
| (2,0,0), 3 | +16% | -5% | negative (-0.174) | -85% |
| 6 | +18% | -4% | -60% | -78% |
| (2,1,0), 3 | +15% | 0% | -48% | -59% |
| 6 | +18% | 0% | -16% | -31% |

- Averages without cap go to -0.010 to -0.076, for all four pairs and at both steps. 1c: none.
- **Totals without cap go from about 20% low to 13 to 20% high at a t = 6:** the low totals came from fading through missing waves.
- **Loaded energies stay wrong:** with 1c 31 to 78% low at a t = 6.

## What it doesn't say
- That the fault carries over, or that it doesn't. It depends on how long real swirls keep acting unchanged, which this test doesn't give.
- Which choice is at fault (W and B weren't run), or anything about mutual action, other viscosities or larger sets.
