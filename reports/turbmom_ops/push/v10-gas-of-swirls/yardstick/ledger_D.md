# Ledger of forms set beside flow D (all versions; every comparison, misses included)
| Date | Version, form, commit | Lines pushed at | Reading | Outcome | SEEN? |
|---|---|---|---|---|---|
| 30 December 2026 | 2.2 (Ermengild), the form, 362b2bd4b | `exam_22.md` on claude/v3-motion, two gates; answers 362b2bd4b; values opened after, 04:48 UTC | energy of 1.5 to 10, V = 1 over V = 0, t = .8, 1.2: draws +1.7, +4.2% | **MISS, too low:** +1.1, +2.4%; at 1.2 off by 1.7%, limit .59% | no |
| same | the plain pair closure | same | same | **MISS, too high:** +7.8, +15.9%; at 1.2 off by 11.3%, limit .69%. Told apart from the form | no |

Scored once by Ealhswith (`exam_22_result.md`, claude/v3-motion); **PROVISIONAL, audit running.** *Beside, no verdict:* V = 3, t = 1.2: draws +34.2, form +21.5, pairs +35.4%. The energy itself at t = 1.2: form 10.2% low without carriers, 11.8% low with; pairs .7% high without, 12.0% high with.

**SEEN for flow D:** versions 2.2 (Ermengild), 3 (Ealhswith), 10 (Hallveig). What they try on it next is diagnosis, no evidence.

## Where the carriers' energy went (Hallveig, after the opening: **diagnosis, no evidence, unjudged**; `by_size_D.py.txt`, `by_size_D.log.txt`)
Change by size at t = 1.2, V over 0, with the same kind of error:
| k | V = 1 | V = 3 |
|---|---|---|
| 1.5 to 2.5 | +7.3% (e .7) | +60% (1.6) |
| 2.5 to 4 | +3.4% (.1) | +27% (.5) |
| 4 to 7 | +1.5% (.2) | +13% (.5) |
| 7 to 10 | +1.9% (.3) | +20% (.9) |

- At V = 1 the carriers gave .077 of energy to other sizes by t = 1.2. Sizes between them and 1.5 hold .049 more than without carriers, 1.5 to 10 holds .020 more, most of it below k = 4; the rest is burnt.
- **So the deciding band isn't a clean test of carrying:** it is fed from above, most at its large end. That limit is my box's: the gap in size is too narrow. The verdicts by the lines stand; which fault made the misses they don't say.
- *What would tell carrying from feeding:* each closure's own change by these four sizes and its own loss from the carriers (.039 at .8, .077 at 1.2). Feeding too weak shows first at the large end and in that loss; wrong carrying shows at small sizes. Endlessly large carriers stay the exact test of carrying alone.
