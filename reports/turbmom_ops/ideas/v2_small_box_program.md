# Small box, exact side: program written, nothing stepped (Perpetua)

`box.py`, `checks.py`, `checks.log`, `time.log`; `form/` only for comparison. Without a permission file `run` and the stepping routine refuse. It is JSON: `models: ["exact_small_box"]`, `out`, and the hashes:
- `program` b2c70e244f7698079b9fffaa526abcacc42d1c19f082472ea49e76225124b6a6
- `checks` 398a4968502c973936aa02bb0a685a56315aa2a2f363c8ebdcf3309498cdf8b7
- `form` 85b91be06842c02d932ce2ef5d254a190c99c6110f991ece720363387ddfe150

**Changed after the judge:** below half living only the one word; otherwise Stop needs both ratios, one side, both nets.
Late step check by the 99% interval of per-draw differences; failed: ratios, no mark, no rerun. Three hashes checked.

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

Two waves of net 3 have exactly zero exchange: held to 1e-12 absolute, not to 3 errors (changed after seeing it fail).

**Never executed:** the Runge-Kutta loop (only its table is checked), linear motion to 1e-6, step halving, resuming real steps: `run` does these first and stops on a failure. Nor the budget, nor refusing wrong hashes.

## Time
2.1 core hours; 0.5 to 0.9 hours on 4 processes.

## Open in the plan, with my choice
2. **Check C** names no number of draws. With 256 the factor's standard error is 1.9%, too wide for 2%; I use 20000 with other seeds.
4. Failed budget: no mark either.
5. Exact average at or below zero: ratio endless, counts as above 2.
6. Living interval: living draws resampled alone.
7. Start energy: the nominal 1.
8. Linear check and 1e-4 check: over one S t = 2, before put-back, velocity norm.
9. Budget: summed over draws, relative to work.
10. Three hours: wall time extrapolated from 4 draws.
11. Sealed means mode 0600, outside any checkout, hash beside it; **not encrypted**: never push them.
12. The ratio with the published form value gives late -uv back.


