# Follow-ups on the y1 = 60 nets (Eudoxie, 26 December)
Unjudged. Only the made-up state r* and made-up fields; nothing renewed, no slope or stress of form 1c formed or printed.

## 1. One evaluation at B = 100 on r* (`timing_one.py`), 4-core machine, 15 GB
| Net | path | workers | h, one repetition | march with cap | gain + loss | peak |
|---|---|---|---|---|---|---|
| coarse | old | 1 | 225 to 265 s | 81 s | 159 s | 9.2 GB (h) |
| coarse | old | 4 | out of memory | | | over 15 GB |
| coarse | `low` | 4 | 81 s | 81 s | 48 s | 7.1 GB |
| fine | `low` | 2 | 507 s | 620 to 631 s | gain 310 s, **loss out of memory** | 12.7 GB (h), 13.5 GB (gain) |

- h from nothing: `program.md` had 13 repetitions to 6e-4; here the old coarse run was at 0.16 after 5. At 12 repetitions one coarse evaluation from nothing is about 55 min old, about 20 min with `low` and 4 workers. The old-path march and exchange used h after 5 repetitions.
- The fine march on h after **one** repetition (far from settled) gave 180 cap problems without certificate; coarse, after 5 and 6, gave none.
- **Target for fine (under 14 GB with 2 workers) not met:** loss needs about 15 GB. What is left is inside the sums over partners (`Pairs.trios`, `right`), a few GB a worker; not rewritten.

## 2. Where the memory went (`memory_where.py`, `memory_where.log`)
8.9 GB at one line of `Memory.fading`: the mix over ages (`einsum` copies the age tables of the largest waves and turns them to double). `Pairs.fading` itself peaked at 4.8 GB including what is held.

## The option `low` (`Exchange(..., low=True)`, default off)
Ages mixed one at a time in single precision (also in `tick`); h one lab part at a time with transforms in single precision; age tables filled in place; gain, then loss (sums over partners done twice). Mirror symmetry only for h.
`low_test.py`, `low_test.log`, small net:
- off: h, G, F, S, Y equal to the file before the change, to the bit;
- on: h differs by 2e-7; gain and loss on the same G by 8e-7;
- on, whole chain: G by 6e-5, Y by 6e-5 (worst direction 1.4e-4, **above the 1e-4 asked**). The old path alone with h moved at random by 2e-7 gives the same (G 7e-5, Y 7e-5, worst 1.0e-4): it is the march with the cap that is this sensitive (some 300 times). Worth knowing for "two resolutions" later.
- K5 coarse with and without `low`: every printed number equal; peak 6.2 and 3.8 GB.

## 3. K4: G and viscous loss at y1 = 60 (`y60/G_*.log`, `visc_*.log`, `trios.log`)
Hold: G 0.98% coarse, 0.92% fine at ky 7.9 (the test's window, see result.md), 0.08% or less at 15.9 and 16.9; viscous loss 6e-8 or less. Gain, loss, h: 0.21% or less.

## 4. K5 (line 1%)
Coarse: left over / moved 6.2e-3. **Holds.** Fine: not run (time).

## 5. K3 (line 1e-3): **misses** (`y60/k3_*.log`, `k3_e.py` = `k3.py` on the nets of B = 100, lowest partner at the lowest row)
Ratio of what is left to the gain, part (a), partners below p y = 0.03 / 0.01 / 0.003:
| Coarse net, y1 = 60 | 0.03 | 0.01 | 0.003 |
|---|---|---|---|
| cut 3 y0 as asked | 1.1e-1 | 2.0e-1 | 2.3e-1 |
| no cut | 6.9e-3 | 5.7e-3 | 9.2e-3 |
| no cut, dp 0.05 in place of 0.1 | 6.0e-3 | 2.8e-3 | 1.4e-3 |

- **With the cut the check doesn't test what it names:** c = 0.03 removes the very partners below p y = 0.03 that stand for a slip (their gain falls from 256 to 11), and what is left is the cut's own range. I'd run K3 without the cut, and leave the cut to K5.
- Without the cut the partner step is part of it (0.003: 9.2e-3 to 1.4e-3), not all: at 0.03 it hardly moves. Other settings weren't varied. The old y1 = 25 net gave 6.7e-3 at 0.03 too (`../k3.log`), and its finer step was never run at 0.03.
- Part (b), loss on a slip against loss on a slope (no line set): 0.01 to 0.2 at ky = 0.03 and 0.06, up to 1.5 at 0.24.
- Fine net not run (about 50 min).
