# Can the smallest rings be kept true and the longer ones scrambled? (Solvor, 30 December 2026, asked by Ada)
**Unjudged; counting by one program ([log](logs/sizes_free.log.txt)), no run.**

**No.** Take all closed sets of four trios and ask which signs on the trios leave every one of them true. Signs that only turn waves change nothing and are left out.

| waves | trios | independent closed sets | of these made from fours | signs left free | trios that sit in no four | signs left free on all other trios |
|---|---|---|---|---|---|---|
| 20 | 44 | 26 | 24 | 2 | 2 | **0** |
| 50 | 234 | 186 | 178 | 8 | 8 | **0** |
| 94 | 774 | 682 | 642 | 40 | 40 | **0** |
| 192 | 3292 | 3102 | 3064 | 38 | 38 | **0** |

The count is linear algebra over 0 and 1: a sign pattern is a vector, a closed set a condition on it. Only the trios that sit in no four stay free (5% of the strength at 94 waves with equal energies; the ones I looked at lie at the net's edge). For all others, the sign product of every closed set, however long, is a product of fours' signs. So "fours true, the rest scrambled" is the flow itself but for those few trios, on every net here, not only on the small ones. **The question can't be asked that way.** Stopped, as Ada asked.

**What follows, and what doesn't.** On these nets the signs of the fours hold all that signs can tell, but for those few trios. It doesn't follow that the fours carry the gap by themselves: the stress may hang on products of many of them. Nor that a closure built on fours is good.

**A way that still can be asked:** give each trio a small chance of a random sign, and read from the curve whether single fours are enough or products of them (sixes and more) are needed: [sizes_lines.md](sizes_lines.md), at the gate. It keeps no ring true and needs no such sign sets. Its runs wait for Ada's word.
