# The judge's conditions on the shape files, for Linnea

Copied by Flora from the gate of 2026-12-25 on 8944af8b. The full report holds estimates of what a choice does to the drag, so the writer of the files doesn't open it; whoever checks does. **Graphite passes. The other five pass once these are in. No other change.**

**Sand**
- (a) One wall radius in `datum`, `cylinder` and script. Now `datum` puts the wall at r + 0.261 k, `cylinder` wraps on radius r, and the log's circumferences use r.
- (b) r counted to the grain tops: listed as an alternative, or dropped with a reason that answers this finding: *the listed diameters lose 1.04, 1.08 and 0.35 k of radius per k. One layer's volume gives 0.26, and 0.55 at coverage 0.82. A loss near 1 k is what r counted to the grain tops gives. The trend is weak: without each tube's largest grain it is 0.36, 0.50, 0.57.*
- (c) Coverage labelled "assumed, from a photograph not shown to be a wall".
- (d) Stated in the file as a rule for whoever solves: all alternatives solved with the same choice in all five pipes, and coverages 0.32 and 0.82 each with every radius reading.
- Also asked by the coordinator: carry the range, coverage 0.32 to 0.82 and the wall from r to r + k.

**G24**
- (a) The origin of y for the comparison, an average over 0.2 to 0.3 H, and the smooth run's half height, both stated. The origin must come from the shape or from the source's definitions of its lengths, **not from any displacement height**; the source uses one to read its own profile, and it may not enter the model. If two origins are defensible, one is nominal and the other an alternative.
- (b) Slope printed as 0.40-0.41 against 0.43.
- (c) Three twins per grid, mean and spread printed.

**Grit:** rows labelled "2017 map, assumed the same".

**Barros p05 and p15**
- (a) "No reading meets p05" and the like limited to "with a sharp filter". *With a Gaussian line filter the judge gets, for the ring reading with the tile as longest wave: p05 12.2 µm below 1 mm (source 12.1), slope 0.122 (0.13); p15 6.4 µm (7.0).*
- (b) The ring reading built with four tiles for both, as an alternative to be solved.
- (c) Stated in the files: the source chose its 1 mm length by a comparison with drag; only height statistics are used here, but they select the reading and p15's longest wave.
- (d) p15 also with k_rms 30.4, as an alternative to be solved.

**For the README** (minor findings): of the 47 passes, 24 are G24 heights imposed by construction and 5 are sand coverage against its own target; the rest is 18 pass, 11 miss. The coverage rule and the outlines came in one commit, so the history doesn't show that the rule came first. The diameters came from Flora, who had seen the pipe values, with a remark on the first choice of the
radius; so blindness isn't claimed there.
