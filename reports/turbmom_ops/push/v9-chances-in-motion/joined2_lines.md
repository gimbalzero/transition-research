# Lines: no joined part, rungs carried until the answer stops (Oddny, 29 December 2026)
**Pushed before the program. The last run of this form unless it passes** (Ada's yes, 18:55 UTC). Same form, nets, truths and pair closure as [joined.md](joined.md).

**Already seen, all of it at rungs 6 to 10:** [joined.md](joined.md) and its log, every cell, s = 3 and 4. In particular at s = 3 the misses at rung 10 on .6 F were 5.1, 2.2 (base, R = 8) and 4.1, 8.7 % (*both*, R = 8), below the pairs' 6.9, 6.2 and 15.6, 26.7. *So this isn't blind: I expect a pass from what I saw.* The settled values are unseen.

**What "settled" means.** For one net and one s, all three:
1. from rung M - 2 to M, and from M - 1 to M, no energy moves by 1% or more, on *each* ruler;
2. the two rulers differ by less than 1% in every energy at that M;
3. both starts give that answer (within .1%).
The value taken is the mean of the two rulers at the largest M run; half their difference is its numerical error and is shown.
**Rulers:** .6 F and .8 F in place of .6 F and 1 F. *Reason:* the form holds no ruler, so it is only a way to hold functions, and 1 F was seen to settle slowly. Two rulers closer together are a weaker check; so at the largest M 1 F is shown too, and if it lies more than 3% from the value taken, that is said beside the verdict.
**Rungs:** from 10 up, two at a time and the one below, until settled or the budget is gone. **Budget: 10 core hours in all, s = 3 first.** What doesn't settle within it isn't read.
**Cells that decide:** base and *both* at R = 8, two draws each. R = 2 is run beside them.

| Every row that applies is reported | Verdict |
|---|---|
| s = 3 settled in all four deciding cells, and its worst miss smaller than the pair closure's by a third or more in each | **goes on:** a judge, then a net where the basis is turned, since that dial decides whether it can be an equation |
| settled in all four, but not by a third in some cell | **dropped for good** |
| any deciding cell not settled within the budget | **dropped for good,** as not affordable even on six waves |
| a negative energy, no answer or two answers in any cell | reported by itself, and dropped |
| s = 4, where it settles: nearer to the truth than s = 3 in every such cell | closes in as s grows, as far as s = 4 |
| s = 4, where it settles: farther in some cell | doesn't close in |

At s = 4 of six waves little is left out, so "closes in" is a weak statement and is worded so.
**"By a third" uses the least favourable end** of the numerical error.
**My guess:** passes at s = 3; s = 4 settles only in the base cells.
**For version 8's sister form:** nets, truths and programs are open to Eydis as they stand; nothing here is changed to suit a comparison.

---
# Added 19:19 UTC, no settled value and no miss of this run seen yet
**From Eydis (version 8), judged sound with limits:** `push/likeliest-groups/wide_limit.md` and `judge/likeliest_groups_wide_limit_derivation.md` on `claude/v8-likeliest-state`. The judge's sentences: "With random or unshared couplings, very many partners, equal energies and losses, the version-9 form's answer to a small push on one trio lasts too long at s=3 (towards g/2 times the truth) and too short at s=4 (towards 2/g); the pair closure is exact there." "On six waves (two draws, g=4) s=3 and s=4 are within a few per cent of exact; that does not carry to many partners."
**What it changes here. No line above is moved; what a pass is worth is.**
- *A pass on these nets is expected,* from that work as from mine, and speaks for six waves only. "Beats pairs by a third" on six waves says nothing about many partners, where pairs win outright.
- *So "goes on" no longer means the basis next.* After a pass the next test is the one that could stop it: nets whose trios share no two waves, 2 to 32 trios a wave, the settled answer of one trio to a small push, against the exact flow and the pair closure, with lines of its own. The judge has numbers there at s = 3 (1.29 to 2.35 times the wide limit's exact value), so a failure is what I expect.
- *Closing in with s* from 3 to 4 on six waves likewise says nothing about many partners: there s = 4 moves the fault up a rung and turns it round.
- **For the older cut too** ([partners.md](partners.md), [hard.md](hard.md)): about equal energies it is the same step in that limit (the judge there: the table is "dropping rungs"). Ten waves, all coupled, is far from the limit, so what stands on those pages stands for ten waves. *This may be why the pair closure was nearer on "all" at R = 32 in case both; a guess, untested.*
*Not shown there, and not to be said:* that any energy comes out wrong, or anything for a fluid.
