# Small box, part 1: run by Ottmar (plan at fe91296; the form's own program only)

**Verdict, in the page's words: "Qualifies".** On both nets all three states are alive, and the late -uv changes by at least 1.5 times from c = 0.5 to 1 (1.57; 1.55) and again from 1 to 2 (1.72; 1.73), upwards each time. The first step passes by only 3 to 5%.

After put-back, S t = 60 to 120, 31 values each:

| Net, c | -uv | k | -uv/k | uu, vv, ww | -uv at S t 5; 10 |
|---|---|---|---|---|---|
| 2.5, 0.5 | 0.587 | 1.73 | 0.338 | .51 .26 .23 | 0.239; 0.281 |
| **2.5, 1** | **0.920** | 2.62 | 0.351 | .50 .27 .23 | 0.241; 0.300 |
| 2.5, 2 | 1.578 | 4.37 | 0.361 | .51 .27 .22 | 0.244; 0.310 |
| 2.5, 0 (no mark) | 0.241 | 0.83 | 0.290 | .62 .19 .19 | 0.235; 0.240 |
| 2.5, 1, kept triads | 0.839 | 2.40 | 0.350 | .50 .27 .22 | 0.243; 0.304 |
| 3, 0.5 | 0.630 | 1.84 | 0.342 | .51 .26 .23 | 0.243; 0.298 |
| **3, 1** | **0.980** | 2.76 | 0.355 | .51 .26 .22 | 0.247; 0.318 |
| 3, 2 | 1.700 | 4.67 | 0.364 | .52 .26 .21 | 0.251; 0.330 |
| 3, 0 (no mark) | 0.277 | 0.90 | 0.306 | .57 .21 .22 | 0.238; 0.266 |
| 3, 1, kept triads | 0.919 | 2.59 | 0.355 | .51 .27 .22 | 0.249; 0.323 |

**Checks hold.** Half step at c = 1: +0.5% on both nets. No average below zero. Budget within 0.05% of production. Memory 20 instead of 10 at c = 0.5: no change.

**Prediction, written first:** qualifies, 60%; ratios about 1.8 and 2. The word was right, the ratios too high. I expected c = 0 dead or far lower: it is far lower, but alive by the page's rule.

**Settled before the numbers** (`before.md`): the page names neither step nor memory length; I took 0.05 and 10. "After put-back" is read at S t = 60, 62, ..., 120. Averaged over every step, the ratios are 1.55 to 1.73. c also acts inside h_s, on the stirrers' memory. My fading sum equals the maker's `every = True`.

**What the word doesn't say**
- The box feels the memory through the *level* of k. -uv/k and the energy parts hardly move.
- -uv goes roughly as c^0.65 to c^0.8: a memory wrong by 1.5 shows as only about 1.3 in -uv. Net (7%) and kept triads (6 to 9%) also shift it.
- Only a common factor was tried, not another shape of memory.

**Correction to my ruling on 1c:** my program booked half the viscous loss when it printed the put-back share. At 1/100 put-back takes **64%** of the loss, not 78%. No verdict changes; the runs themselves weren't touched.

Computing: 20 minutes, 2 runs at a time, 2 threads each. Repository unchanged.
