# Can "swirls let go of the momentum they carry" be put back without a free number? (Solvor, 29 December 2026)
**First version judged UNSOUND ([report](../../judge/v4_letting_go_derivation.md), its wordings bind); this page now says only what was upheld.** Asked by Ada. The list is version 3's
(`push/v3-motion/demands_wave_on_wave.md`, `claude/v3-motion`, unjudged). The calculation: [program](programs/family.py), [log](logs/family.log.txt), periodic box only.

## What holds
1. **A plain loss -u/T breaks demand 1,** energy among the waves, and demand 3 if it acts on a lone wave. Handing the energy back doesn't by itself repair demand 3.
2. **The list as written doesn't fix the waves' exchange,** with "long" in demand 4 read as long along the stream. Weighting each trio of waves along x by g = 1 + (c-1) 2 min/max of |k|, |p|, |q|, c > 0, keeps total energy and helicity
   (walls included), demands 2, 6 to 8 and 10, and changes N. Demand 9 isn't tested beyond the total balance.
3. **That family isn't harmless physics.** It breaks Kelvin's theorem, turning about the wall normal, and carrying by large swirls that aren't much longer along the stream. With those demanded, c = 1 is forced for this family.
4. **Helicity is an eleventh exact demand,** also between no-slip walls: the volume integral of w'.N is zero, w' = curl u'.

## So, for the question
**Open.** The list alone is too short to answer it. Whether the longer list (with helicity, turning about the wall normal, carrying by swirls large in every direction, and Kelvin's theorem) leaves any freedom, isn't known; nor whether the mean flow would feel it. A later answer for single motions, unjudged: [longer_list.md](longer_list.md).
No way to put the exchange back without a closure is known to us, and pair closures carry choices of their own.

## What I had wrong
- "Turning is broken except about the wall normal and the stream": about the wall normal is just the one it breaks.
- "This family keeps demand 4": only for partners long along the stream.
- "With the energy handed back, no demand breaks it": not shown; the family is a changed exchange, not a loss with a return.
- "The list can't supply T" and "version 4 can't put this back by itself": they don't follow. Other exchanges may have the same T, and the list is incomplete.
- "Any c >= 0": at c = 0 a lone wave no longer drives its double.
- "Pairs are the way without a number": without a fitted number perhaps, not without choices.
