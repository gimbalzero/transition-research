# Case D (Re_tau 60, energy 1, unstirred): first program against the second (06f7d9a), small-case lines
**WORD: agree** at t = 0.2, 0.4, 1, 1.5, 2, every quantity (44 of 44), with the width line on energy and <uv> only, and also on single waves. Same result with the first program at border 1e-8.

| t | distance % energy / <uv> / worst wave (lines 0.2 / 0.4 / 0.5) | widest interval % energy / <uv> / wave |
|---|---|---|
| 0.2 | 0.000 / 0.212 / 0.013 | 0.012 / 0.015 / 0.021 |
| 0.4 | 0.000 / 0.321 / 0.030 | 0.022 / 0.105 / 0.043 |
| 1 | 0.046 / 0.059 / 0.210 | 0.030 / 0.003 / 0.087 |
| 1.5 | 0.054 / 0.000 / 0.235 | 0.030 / 0.004 / 0.117 |
| 2 | 0.058 / 0.040 / 0.127 | 0.027 / 0.003 / 0.088 |

- Second's reading of <uv> (not corrected): at t = 0 it reads 0.098% above the first on the same start; its note says +0.10% there, 0.03% or less later. Margin at t = 0.4 is 0.08%.
- Budget at t = 2: second 0.003% (step 0.01); first at most 0.006% per unit (0.02), 0.002% (0.01). All maps certified in both.
- Lowest average (no line): second never negative; first down to -1.6e-8 of the largest at border 1e-6, never negative at 1e-8.

**What S, N, D and B together don't cover**
- Times after t = 2 (B: after 1). Births older than 1.5 are dropped in both: form 1c with full memory isn't compared.
- One box shape (pi x pi/2), one span of functions per case, three Re_tau (20, 60, 150); whether the net is fine enough isn't tested. Both assume the same mirrored statistics.
- B: two steps only, one border, energy and <uv> only. Stirring: only S. Mean flow and friction aren't compared directly.
- No run without cap or without fading, no exchange of one given state, no check that the equation is right.
- Script judgeD.py, numbers judged_D.csv. No cause was looked for (nothing differed by the lines).
