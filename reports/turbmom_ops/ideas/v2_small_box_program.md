# Small box, exact side: program written, nothing stepped (Perpetua)

`box.py` (program), `checks.py`, `checks.log`, `time.log`; `form/` only for comparison. Permission: JSON `{"models": ["exact_small_box"], "program": <sha256 of box.py>, "out": DIR}`; without it both `run` and the stepping routine refuse.

## Checks (nets 2.5; 3), all hold
| | |
|---|---|
| Stored triads against the form's | same 856; 2032 |
| (a) Triads' energy | 4e-17 |
| (b) Divergence; mirrors | 1e-16; 5e-16 |
| (c) Overall factor, 20000 draws | 0.9992; 0.9981 (± 0.002) |
| (c) Worst wave | 2.2; 2.4 standard errors |
| (d) Against the form's linear matrix | 1e-16 |
| (e) Grid product against single triads, all pairs, the form's coefficients | 5e-16 |
| (f) Put-back, death, bootstrap, words, sealing, resume | pass |

First pass: two failures. My verdict gave "stop" with all and living draws on opposite sides: corrected. Two waves of net 3 have exactly zero exchange: now held to 1e-12 absolute.

**Never executed:** the Runge-Kutta loop (only its table is checked), linear motion to 1e-6, step halving, the resume with real stepping, the budget. `run` does these first and stops on a failure.

## Time
2.1 core hours; 0.5 to 0.9 hours on 4 processes.

## Open in the plan, with my choice
1. **Below half living:** the word "replaces Stop", yet "Stop also needs" the living ratio. I print the word, then "stop" (both ratios, both nets, one side) or "between".
2. **Check C** names no number of draws. With 256 the factor's standard error is 1.9%, too wide for 2%; I use 20000 with other seeds. At 3 errors over 191 waves, chance alone can fail it.
3. **Late step check, "own sampling error":** half-step average inside the 95% interval of the same 32 draws.
4. Failed late check: no mark.
5. Exact average at or below zero: ratio endless, counts as above 2.
6. Living interval: living draws resampled alone.
7. Start energy: the nominal 1.
8. Linear check and 1e-4 check: over one S t = 2, before put-back, velocity norm.
9. Budget: summed over draws, relative to work.
10. Three hours: wall time extrapolated from 4 draws.
11. Sealed means mode 0600, outside any checkout, hash beside it; **not encrypted**: never push them.
12. The ratio with the published form value gives late -uv back.


