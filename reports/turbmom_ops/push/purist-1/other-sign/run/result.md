# The flow of 21 variables at negative g: what came out

g = -sqrt(g^2) wherever g appears; g^2 f and g^2 v1 unchanged. f = 2, v1 = .05, RK4, drop 15/g^2, average 80/g^2 per copy.
Errors are one standard error from the scatter of the copies (ratios: jackknife over copies). No prediction or earlier result was seen.

| | g^2 = 1e-4 (g = -0.01) | g^2 = 3e-4 (g = -0.01732) | g^2 = 3e-4, half step |
|---|---|---|---|
| copies, dt | 64, .005 | 32, .005 | 32, .0025 |
| `<m>` | 0.7785 +- 0.0061 | 0.8319 +- 0.0085 | 0.8266 +- 0.0086 |
| `<m^2>` | 1.043 +- 0.013 | 1.186 +- 0.018 | 1.161 +- 0.018 |
| `<E_0>` | 0.3713 +- 0.0022 | 0.3953 +- 0.0030 | 0.3933 +- 0.0033 |
| `<E_1>` | 0.1988 +- 0.0014 | 0.2104 +- 0.0020 | 0.2072 +- 0.0021 |
| `<E_2>` | 0.10056 +- 0.00077 | 0.1074 +- 0.0011 | 0.10600 +- 0.00093 |
| `<E_3>` | 0.05387 +- 0.00048 | 0.05784 +- 0.00065 | 0.05783 +- 0.00067 |
| `<E_1>/<E_0>` | 0.5353 +- 0.0024 | 0.5322 +- 0.0030 | 0.5269 +- 0.0031 |
| `<E_0^2>/<E_0>^2` | 1.384 +- 0.005 | 1.394 +- 0.007 | 1.399 +- 0.007 |
| injection g^2 f `<m>` | (1.557 +- 0.012)e-4 | (4.99 +- 0.05)e-4 | (4.96 +- 0.05)e-4 |
| loss g^2 v1 sum k^2 5 `<E_n>` | (1.556 +- 0.012)e-4 | (4.99 +- 0.05)e-4 | (4.96 +- 0.05)e-4 |
| injection - loss, per copy | (1.1 +- 1.9)e-7 | (-0.6 +- 9.7)e-7 | (-5.3 +- 9.2)e-7 |
| numerical dH/dt | -4.1e-9 | -5.8e-9 | -1.6e-10 |
| drift / loss | -2.6e-5 | -1.2e-5 | -3.2e-7 |

Halves of the averaging window (second minus first), 1e-4 / 3e-4 / half step:
`<m>` +0.011(13) / +0.023(21) / +0.021(18); `E_0` +0.0029(40) / +0.0077(75) / -0.0001(80); `E_1` +0.0027(26) / +0.0061(44) / +0.0048(43). All within 1.5 errors.
Half step against full step at 3e-4: all eight quantities agree within 1.2 combined errors.

## Checks of the program
- Sign +1: `run` (raw, means and checkpoint files), `cons` and `point` output bit-identical to the original program on short runs.
- Right-hand side written separately in Python from the equations (`check_rhs.py.txt`): C and Python agree to 5e-13 or better after up to 400
  steps at both signs; C with the other sign differs by 6e-4 after one step and about 1 after 400.
- f = v1 = 0, T = 2000, largest relative energy error over 8 copies, sign - (sign +):

| g^2 | dt .005 | dt .0025 |
|---|---|---|
| 1e-4 | 1.45e-3 (1.6e-4) | 1.4e-5 (1.4e-5) |
| 3e-4 | 2.3e-4 (2.3e-4) | 1.3e-5 (4.0e-6) |
| 3e-3 | 9.9e-4 (9.8e-4) | 2.6e-5 (2.1e-5) |
| .3 | 1.0e-3 (9.8e-4) | 3.4e-5 (3.3e-5) |

  The largest single value is 9 times the + sign's (1e-4, dt .005); it drops by 100 on halving the step. In the production runs the drift is as above.

## A scatter between sets at 1e-4, and an added check
The 64 copies at 1e-4 are two processes of 32 (the program holds at most 32). Their `<m>` differ: 0.7618 +- 0.0062 (seed 90210001) and
0.7952 +- 0.0097 (seed 90210002), 2.9 combined errors. I then ran four more sets of 32 (seeds 90210005 to 90210008), not in the task:
0.769, 0.752, 0.773, 0.768. So the second set is high. Correlation between successive blocks of one copy is near zero (0.00, -0.03, -0.05)
and the halves agree, so I see no slow memory; I take it as a chance outlier, which is not proved (chi^2 of the six set means 18 on 5).

| 1e-4, dt .005 | the task's 64 copies | four added sets, 128 | all 192 |
|---|---|---|---|
| `<m>` | 0.7785(61) | 0.7657(36) | 0.7700(32) |
| `<m^2>` | 1.043(13) | 1.022(7) | 1.029(7) |
| `<E_0>` | 0.3713(22) | 0.3711(17) | 0.3712(13) |
| `<E_1>` | 0.1988(14) | 0.1962(8) | 0.1971(7) |
| `<E_2>` | 0.1006(8) | 0.0990(5) | 0.0995(4) |
| `<E_3>` | 0.0539(5) | 0.0529(3) | 0.0532(2) |
| `<E_1>/<E_0>` | 0.5353(24) | 0.5286(17) | 0.5309(14) |
| `<E_0^2>/<E_0>^2` | 1.384(5) | 1.380(3) | 1.381(3) |

The error of one set of 32 is itself uncertain (per-copy spread .035 to .055 between sets), so read single-set errors with that in mind.

## Choices
- Sign given as an optional last argument (+1 if absent); a minus run adds one header line to the raw file.
- 64 copies as two processes of 32 rather than a changed array size. `analyse.py.txt` is an unchanged copy of `../../few-parts/run/analyse.py.txt`.
- Seeds 90210001 (1e-4, a), 90210002 (1e-4, b), 90210003 (3e-4), 90210004 (3e-4, half step), 90210005-8 (added).
- "80/g^2 per copy": program argument 2560 (total for 32 copies).

## Not run, not met
- No half step at 1e-4 in the long average (the task asks for it at 3e-4 only). No positive-g runs.
- The relative error of `<m>` at 3e-4 is 1.02% and 1.04% (the 1% aim of the positive-g task); the times were as this task set them.

## Files
`fewparts_sign.c.txt`; `means_*.txt` (per copy), `raw_*.txt` (per copy and block): g1e-4 = g1e-4a + g1e-4b (copies renumbered), g3e-4, g3e-4h,
x5 to x8 (added); `analyse.py.txt`, `checks.py.txt` (block table, half-step comparison), `check_rhs.py.txt` (needs `y0.txt`, the binary `fp`).
Build: `gcc -O3 -march=native -x c fewparts_sign.c.txt -o fp -lm`; run: `fp run 1e-4 .005 4 2560 raw means ckpt 90210001 -1`.
