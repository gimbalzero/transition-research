# RT1 of form 1c with its memory cut at 1.5 units: the reading (Emmeline, 26 December, read 14:10 UTC)
> **RT2 ended 18:48 UTC and holds, so RT1 counts. Judged: upheld with limits,** [audit_real_time.md](audit_real_time.md).
> **The reader wasn't blind:** before reading RT1 I had read the log, csv and memory figures of RT3, a run the row guard then turned out not to have cleared. RT3 is dropped and nothing of it is used.

**Word: "lives for 20 units"** (log 7c3c7cc7 on `claude/push-rt1`, run from 9cfa4c5, whose program is that of c2c689e7; row guard clear).
| Line of real_time.md section 3 | Value | Fires? |
|---|---|---|
| Didn't count: budget 1% a unit, 2% in the first; maps | at most 0.03%; all certified | no |
| Blew up | energy at most 6; lowest -4.0e-4, at t = 0.02 | no |
| Averages went negative, after t = 1 | -1.9e-8 of the largest, -8.6e-8 of their own wave's | no |
| Died | largest <uv> never under 0.40 (0.403 at about t = 1.2; I first wrote 0.41) | no |
| Came to rest, 0.5% over the last 5 units | energy moves 1.4%, <uv> 1.8% | no |
| Lives: <uv> over 10% from t = 10; slopes within 0.01 | 0.64 to 0.66; +0.0016 and +0.0019 a unit | **yes** |

| Condition | State |
|---|---|
| RT4, window 3, from t = 2 to 5 | within 5%: at most 1.8% in energy, 2.2% in <uv> |
| RT5, border 1e-8, t = 1 to 5 | within 5%: at most 0.05% |
| RT2, step 0.01, t = 1 to 8 | within 5%: at most 1.3% in energy, 1.7% in <uv>; row guard clear |
| Cdead | "no answer" at 20, "died" at 22.08: the word stands |
| C-exact (Cressida, 6830ff18 on `claude/push-exact-control`) | "lives for 20 units", three runs, 128 draws, all alive |
| RT4x, window 3, t = 2 to 20 | ended 22:31 UTC, "lives for 20 units"; within 5%: at most 3.0% in energy, 2.8% in <uv> at any time ([audit_window3.md](audit_window3.md), judged: upheld with limits) |
| RT6; P, Q, K | read: RT1 off by up to 8.9% in largest <uv>, line 5%, missed ([audit_whole_memory.md](audit_whole_memory.md)); not opened, waiting for the owner |

**What may be said, and what not: the judge's wording in [audit_real_time.md](audit_real_time.md)** (upheld with limits). It replaces what stood here.
**Prediction,** made before the runs, after A1 and V-A1: RT1 lives, and its energy swings for the first 5 to 10 units. The predicted swings in the first 5 to 10 units are there: energy 1.6 at t = 1, 3.8 at 3, 3.7 at 8, 4.2 at 10.
