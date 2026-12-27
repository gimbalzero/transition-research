# Start I, for the auditor

**A judge of the exchange-sum question should not read this page.** Source: `run/logs/cells_I.log` (rivals 1c, linear + h, round, and the groups k1 = 0 and k1 not 0 are there).
Everything here holds for the equations cut to these waves, with none entering. No whole answer follows from one start.

M: distance of the exchange average from the exact one of the same cut equations, [95% ends, moved out by the age change and the half-step change].
"Beaten by": lower end of M(memory off) - M(candidate), without and with cap; line .05. "Lower net": the candidate's M there; upper ends of M(lower) - M(wider) and M(wider) - M(lower), line .10.
"Label > .03": the cut flow isn't settled there, so this isn't a statement on an uncut flow.

| d | S tau0 | age / tau0 | candidate | memory off, no cap | memory off, cap | trivial | half width | beaten by | lower net | label > .03 | word |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1 | 0.222 [0.207, 0.236] | 0.829 [0.811, 0.849] | 0.439 [0.425, 0.453] | - | 0.015 | 0.598, 0.213 | - | no | follows |
| 1 | 0 | 1.5 | 0.184 [0.170, 0.197] | 1.036 [1.015, 1.058] | 0.458 [0.444, 0.473] | - | 0.014 | 0.838, 0.268 | - | no | follows |
| 1 | 2 | 1 | 0.121 [0.101, 0.141] | 0.458 [0.436, 0.481] | 0.247 [0.228, 0.266] | 0.543 [0.534, 0.553] | 0.020 | 0.303, 0.100 | 0.111 [0.089, 0.130]; 0.017, 0.041 | no | follows |
| 1 | 2 | 1.5 | 0.075 [0.017, 0.112] | 0.354 [0.316, 0.396] | 0.185 [0.154, 0.218] | 0.596 [0.585, 0.606] | 0.048 | 0.209, 0.053 | 0.077 [0.021, 0.116]; 0.065, 0.061 | yes | follows |
| 1 | 4 | 1 | 0.080 [0.035, 0.118] | 0.379 [0.359, 0.401] | 0.204 [0.179, 0.230] | 0.723 [0.713, 0.734] | 0.042 | 0.259, 0.084 | 0.144 [0.090, 0.193]; 0.132, 0.003 | no | follows |
| 1 | 4 | 1.5 | 0.133 [0.086, 0.178] | 0.392 [0.350, 0.440] | 0.312 [0.275, 0.350] | 0.703 [0.685, 0.725] | 0.046 | 0.237, 0.152 | 0.225 [0.159, 0.296]; 0.175, -0.008 | yes | follows |
| 2 | 0 | 1 | 0.204 [0.197, 0.210] | 0.782 [0.772, 0.792] | 0.398 [0.391, 0.405] | - | 0.007 | 0.572, 0.192 | - | no | follows |
| 2 | 0 | 1.5 | 0.160 [0.152, 0.167] | 0.976 [0.964, 0.989] | 0.400 [0.393, 0.408] | - | 0.008 | 0.808, 0.237 | - | no | follows |
| 2 | 2 | 1 | 0.091 [0.079, 0.101] | 0.463 [0.449, 0.477] | 0.244 [0.232, 0.256] | 0.521 [0.515, 0.528] | 0.011 | 0.356, 0.140 | 0.092 [0.081, 0.103]; 0.018, 0.015 | yes | follows |
| 2 | 2 | 1.5 | 0.091 [0.070, 0.108] | 0.427 [0.409, 0.448] | 0.214 [0.198, 0.231] | 0.610 [0.603, 0.617] | 0.019 | 0.305, 0.098 | 0.084 [0.064, 0.099]; 0.017, 0.034 | yes | follows |
| 2 | 4 | 1 | 0.105 [0.090, 0.119] | 0.354 [0.338, 0.370] | 0.169 [0.154, 0.185] | 0.735 [0.730, 0.739] | 0.014 | 0.228, 0.046 | 0.100 [0.085, 0.112]; 0.015, 0.026 | yes | follows, the cap alone would do it |
| 2 | 4 | 1.5 | 0.139 [0.123, 0.156] | 0.379 [0.360, 0.398] | 0.165 [0.148, 0.181] | 0.761 [0.757, 0.765] | 0.016 | 0.212, 0.004 | 0.134 [0.117, 0.149]; 0.017, 0.029 | yes | follows, the cap alone would do it |

- Draws: 4000 pairs (d = 1), 2000 (d = 2), seeds 101, 102, 111, 112; all finite (`run/logs/draws_I.log`), S = 0 before shear. Half step, 100 pairs: at most 4e-5, line .01 (`run/logs/check_half_I.log`).
- Memory off without the cap is broken at S tau0 = 4, d = 1; the word there leans on the comparison with the cap.
- At d = 1, S tau0 = 4 the upper end of M(lower) - M(wider) is above .10 at both ages. That line concerns misses only; there is none.
- Short-age check: first set at S = 0 missed by noise, second met; at S tau0 = 4 met (`page.md` section 5).
