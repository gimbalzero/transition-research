# Case B (Re_tau 150, to t = 1): first program RT1 (step 0.02) and RT2 (0.01) against the second (218c55a9)
**Line that applies:** both steps exist, so distance (1% energy, 2% <uv>; disagree over 3%, 6%) plus the shrinking gap (gap at 0.01 at most 0.7 of the gap at 0.02, or under 0.2%).
**WORD: agree at t = 0.4, 0.6, 0.8, 1. t = 0.2: open** (<uv> gap line), and by the page it doesn't count: the second's budget at 0.01 misses 1.24% there.
**Overall: agree on the times that count (0.4 to 1). If t = 0.2 is counted: open.** (If one failing time voids a whole run: no word.)

| t | distance energy, <uv> % | gap 0.02 to 0.01, energy % | gap 0.02 to 0.01, <uv> % | word |
|---|---|---|---|---|
| 0.2 | 0, 0.242 | 0.761 to 0.253 | 0.176 to 0.226 | open (not counted) |
| 0.4 | 0, 0.268 | 1.126 to 0.330 | 0.573 to 0.060 | agree |
| 0.6 | 0, 0.256 | 1.092 to 0.298 | 0.713 to 0.016 | agree |
| 0.8 | 0, 0.224 | 0.949 to 0.245 | 0.603 to 0.019 | agree |
| 1 | 0.003, 0.067 | 0.788 to 0.193 | 0.633 to 0.107 | agree |

- At step 0.02 alone (plain difference) t = 0.4 and 0.6 would be open (energy 1.13%, 1.09%).
- <uv> points: RT1/RT2 take the 48 Gauss points directly (program's heights for N = 28 are those 48). The second interpolates from 50 heights to 48 points, as in the small cases; at t = 0 it reads 0.017% low (1.479770 against 1.480028).
- t = 0.2 hangs on that: 0.226% against a 0.2% line. A reading error of 0.03% there would turn it to agree; its size at t = 0.2 isn't measured.
- Interval widths: energy 0.45 to 0.82%, <uv> 0.92 to 1.27%. The page's width line stands in the small-case column and I didn't apply it; applied here it would make times open.
- Lowest average (no line): RT1, RT2 slightly below zero at some times (deepest -3.6e-07 of the largest, -6.2e-07 of own wave, RT1 t = 0.2); second above zero at all.
- Can't say: the second's step zero rests on second order from two steps only; border and net untested; nothing after t = 1; nothing about the equation.
- Read: rows t <= 1 of RT1.csv and RT2.csv (filtered in the command), no RT log, status or closed file. I didn't check which commit produced them. Numbers: judged_B.csv (script judgeB.py).
