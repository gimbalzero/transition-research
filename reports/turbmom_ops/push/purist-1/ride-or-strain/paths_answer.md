# Does version 2.2, read along paths, hold the crossed straining term? (Ada, 31 December 2026)
**JUDGED with limits (Berengaria, 1 January 2027, [report](../../../judge/purist_1_straining_and_paths_audit.md); it binds where the page says more).** **WRONG YARDSTICK (my mistake).** Version 2.2 follows a moved particle's velocity, c = 8, not the swirl's own, c = 6. The tables below compare two different things and may not be quoted as 2.2. Right, for a steady strain imposed from outside: exact at second order; at t = .5 .37 against .60. Nothing on a fluid follows, and the crossed term isn't the main part of the gap.
Asked by Vivienne ([page](page.md)). **By hand, with one check by program ([paths_whole.py.txt](paths_whole.py.txt)). Unjudged. No line was set beforehand; screen-grade.**

**No. It replaces the three pairings by one formula of its own, and forgets too fast in this limit.**

1. In 2.2 (Kaneda's equation) a swirl's memory C along the path obeys dC/dt = -h(t) C, where h(t) is the time integral of the partners' memories. h takes only C at the same moment and the same wave, so it knows nothing of the order in which two long motions acted.
2. For long partners that stay steady h = c2 t, exact at second order (c2 = 6, as in strain.txt). So C = exp(-c2 t^2/2), whose t^4 term is **c4 = 3 c2^2 = 108**. Exact is **426** (260 + 36 + 130). The ride has all three pairings equal, hence 3 c2^2 is exact there; straining doesn't.
3. **The whole curve**, not only its start (300,000 random steady gradients, two steps agree to four digits):

| t | exact C | 2.2 | energy of the small swirl |
|---|---|---|---|
| .1 | .971 | .970 | 1.04 |
| .3 | .815 | .763 | 1.35 |
| .5 | .651 | .472 | 1.99 |
| .8 | .451 | .147 | 4.06 |
| 1.0 | .339 | .050 | 6.99 |

```mermaid
flowchart LR
  A["one steady long motion<br/>strains a small swirl"] --> B["true: the same push again and again;<br/>some swirls are stretched and grow,<br/>and stay in line for long"]
  A --> C["path theory: one average fading<br/>for all, exp of minus t squared"]
```

## What it doesn't say
- **Growth is mixed in.** Divided by its own size each draw's memory (`<cos>`) is .54 at t = .5 and .18 at 1.0: nearer to 2.2, still above it. So part of the gap is growth, part forgetting; this split isn't unique.
- Steady gradients are the worst case. Real ones change within about the time in which they strain, which weakens the gap; by how much isn't known.
- In the stirred box without shear the *answer to a nudge* had the theory's length within 15%, and a swirl's own *average* was shorter, not longer (`judge/push_memory_measured_singles_audit.md`). **So the gap here can't simply be carried over to a flow; there the net sign was the other way.** Any claim has to explain that first.
- T0948 (first order, no shear): following paths doesn't make up the missing loop. The same direction, another flow.

**Free choices:** as in page.md; the time range.
