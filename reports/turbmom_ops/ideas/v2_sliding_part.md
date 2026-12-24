# Which part of the near-wall motion only slides (screen-grade, version 2, 2026-12-24)

Script and log `validation/turbmom_v2_sliding_part.*`; derivation and lines are in it, each written before the numbers it judges. **Exploration, never evidence.** No fitted, tuned or borrowed number.

**Exact limit.** A motion much larger and slower than the wall layer only changes the friction the layer feels, by strength (1 + e) and direction. Everything near the wall follows it. Averaging gives, for example, the added streamwise energy: **<e²>(U + y dU/dy)²**, plus small terms (all in the script; the total stress stays exactly constant).
**The one assumption:** what a faster flow adds near the wall is only more of such motions. **One input per case remains:** their strength, read at the wall itself. It is not predicted yet.

| Line: change within 30% of the simulation, y⁺ 5 to 30 | Result |
|---|---|
| Channels 547 and 934 from 2004: uu | 15% and 9%: met |
| ... ww | missed by up to 364% |
| ... vv | missed, 85%: it gives a seventh to a half of the change |
| **uu, flows read only after that:** pipes 2000, 1140, 500 from 6000 | met, met, **missed (35%)** |
| ... plates 2000, 1000, 670 from 4060 | met, met, met |
| ... Couette 507, 260, 171 from 986 | met, met, met |

The first line as written needed uu, ww and vv, so **as a whole it failed**; uu went on alone, and that choice was made after seeing the channels. The rival with the same wall value, U², misses every one of the nine (up to a factor 4.2).
Channel 182 from 2004 (shown only: its total stress falls fast) is 45% to 52% too strong at y⁺ 10 to 20.

**Reading**
- The streamwise energy a faster flow adds near the wall is mostly sliding. That is the energy that spoiled [the streak length](v2_streak_length.md) and which [the working energy](v2_working_energy.md) tried to remove with a borrowed law; here it comes out without one.
- Across the stream the assumption breaks: large sideways motions there aren't slow or thick enough for the layer to follow. The formula is several times too strong.
- <vv>, the part that carries momentum, is mostly *not* explained by sliding. Its change with speed is real work, still open.

The state is read from a simulation, so this is a relation between flows, not a rule. Known relative: quasi-steady theory (Chernyshenko and co-workers), from memory; novelty not claimed, not searched. By rule 6 somebody else has to test it. Count: 3 channels × 4 quantities and 9 other cases, 21.
