sand: PASS WITH CONDITIONS
g24: PASS WITH CONDITIONS
graphite: PASS
grit: PASS WITH CONDITIONS (label only)
barros_p05: PASS WITH CONDITIONS
barros_p15: PASS WITH CONDITIONS

JUDGE REPORT  mode=GATE  item=data/rough_shapes  commit=8944af8b
VERDICT: FROZEN WITH LIMITS once the conditions are met; until then only graphite may be solved.
Reason: no drag enters and the log reproduces, but sand's radius and G24's comparison height still allow two readings.

FINDINGS
1. [decides, g24] **No comparison height.** SPEC section 12 wants the file to fix how height is "compared with the reference"; `g24.json` doesn't. SPEC section 4 averages over 0.2-0.3 H with "a model's wall at its zero-plane", which a shape doesn't supply. Counting 0.25 H from the trough or from the mean height (0.061 H) differs by ln(0.25/0.189)/0.4 = 0.70 in U+.
2. [decides, sand] **The file contradicts itself on the radius.** `datum` puts the wall at r + 0.261 k; `cylinder` says "wrapped on the wall of radius r", and the log's circumferences use r.
3. [decides, sand] **A reading of r is missing.** The listed diameters lose 1.04, 1.08 and 0.35 k of radius per k. One layer's volume gives 0.26, and only 0.55 at coverage 0.82. A loss near 1 k is what r counted to the grain tops gives; that is neither listed nor dropped. The trend is weak: without each tube's largest grain I get 0.36, 0.50, 0.57. If lambda goes as R^5, a wall at r, r + 0.261 k or r + k means 0, 9 or 38% at r/k 15, and 0, 0.5 or 2% at 252.
4. [limits, sand] **Coverage 0.39 is weak and probably low.** The photograph shows dark edges, blurred, overlapping grains and no visible wall. The clear outlines' short axes run from 55 to 165 px against a sieve window of 2.5% either side, so many aren't whole grains. If all 25 were as wide as the widest tenth, coverage would be 0.65. Counting scatter is about 0.09 (my estimate).
5. [limits, sand] The coverage rule and the outlines came in one commit (a8eeb81), so history doesn't show that the rule came first.
6. [limits, sand] **The radius change** has a geometric reason, committed (142c7d4) before the third run (541ae2a). But the writer declares knowing the pipe friction, and the diameters came from a colleague who had seen the five values, with a remark on the first choice. I found no sign that a result was used; blindness can't be claimed.
7. [limits, Barros] **The reading rests on an assumed filter shape.** With a standard Gaussian line filter, the ring reading with the tile as longest wave gives p05 12.2 um below 1 mm (source 12.1), slope 0.122 (0.13), and p15 6.4 um (7.0). "No reading meets p05" holds only for the sharp filter. The p05 fallback is geometric and declared, but was decided after the miss.
8. [limits, p15] k_rms 40.4 or 30.4: the source contradicts itself, a 33% range in height.
9. [limits, Barros] The source chose the 1 mm length by a comparison with drag (`sources.md` 6.4). Only height statistics are used, but they select the reading and p15's longest wave. The files don't say so.
10. [limits, g24] **Slope:** the nominal spectrum gives 0.411 analytically, 0.401-0.413 built; the ring reading 0.27. The reading is supported; a 4-7% deficit stays unexplained.
11. [minor] "47 pass" overstates: 24 are G24 heights imposed by rank order, 5 are sand coverage against its own target. The rest: 18 pass, 11 miss.
12. [minor, grit] That the 2018 map is the 2017 map is inferred.

THE 11 MISSES (none makes a shape inadmissible)
- Stated uncertainty: G24 slope (4), p05 height below 1 mm (1), p15 k_a (1), skewness (2, covered by the rank-mapped alternative).
- Irrelevant: p15 ring slope (1, not the nominal); k_t (2), about twice the source in both, since 2.6-2.8 k_rms can't be the full range of near-Gaussian 50 mm lines.

DRAG: no friction factor, roughness function, k_s, displacement or 8.5 in the six files, README or script. Indirect routes: findings 6 and 9.

TWO HONEST READERS would differ, most on sand. What matters most is coverage together with the plane of r: carry coverage 0.32-0.82 and the wall from r to r + k. Next: p15's k_rms, 30.4-40.4.

CONDITIONS (in the files before any solve on that surface)
- sand: (a) one wall radius in `datum`, `cylinder` and script; (b) r to the grain tops listed as an alternative, or dropped with a reason that answers finding 3; (c) coverage labelled "assumed, from a photograph not shown to be a wall"; (d) all alternatives solved with the same choice in all five pipes, and coverages 0.32 and 0.82 each with every radius reading.
- g24: (a) the origin of y for the 0.2-0.3 H average and the smooth run's half-height stated, without the reference's d in the model; (b) slope printed as 0.40-0.41 against 0.43; (c) three twins per grid, mean and spread printed.
- grit: rows labelled "2017 map, assumed the same".
- barros_p05, p15: (a) the claim on readings limited to "with a sharp filter"; (b) the ring reading solved with four tiles for both; (c) finding 9 stated in the files; (d) p15 also solved at 30.4.
These edits need a check against this list, not a new gate, unless a nominal changes.

MAY CLAIM: "solved from the published map" (graphite; grit with its label); "from random twins with the published statistics, except those listed" (G24, Barros); "from an assumed sand layer" (sand). A pass counts only if no alternative misses (SPEC section 12).
MAY NOT CLAIM: blindness; that Nikuradse's packing or radius is known; that sand's intercept follows from published geometry alone; that a miss on sand or p15 refutes a rule unless all alternatives miss.

RAN: the committed script on copied files, output identical to the committed log; own arithmetic in `c.py`.
SEEN: the k_s inputs in `rough_inputs.json` and d in SPEC section 4; no friction factor or roughness-function value.
NOT CHECKED: the papers (only the extract), so quotations are taken as given; `verify_logs.py`; how a 1-D solver uses a height map; real drag sensitivity (R^5 is a scaling, not a solve).
