JUDGE REPORT  mode=AUDIT  item=push/shear-averages (reading A)  commit=962e8770  (Osanna, 27 December 2026)

# VERDICT: UPHELD WITH LIMITS
"Go on" is the outcome of the rules as amended, and the numbers hold. But it says little about the candidate. By the printed ends **1c and linear + h also earn "go on", and so, as far as the logs show, does the capped form with no memory at all.** What passed is what these forms share: the second-order exchange with C = G R, plus the cap.

## Findings
1. **[limits] "Go on" doesn't single out the candidate.** From `cells_*.log`, d = 2, shear: the upper end of M is <= .25 in 8 of 8 cells for 1c, linear + h and even the round form, and in 7 of 8 for memory off with cap (.256 in the eighth). By C9 on the printed ends, 1c and linear + h get seven follows; memory off with cap gets six follows and no miss. That is "go on" for each, except that their lower-net line wasn't read. The report doesn't say so.
2. **[limits] The amendments make the answer.** Under the first frozen text there is none (point 1). The report calls them "rules changed on the way" and doesn't say this.
3. **[limits] The go-on sentence is wider than the cells.** "Better than without memory" holds in seven cells against the uncapped form, but by .05 against the capped one in only three.
4. **[limits] The test is nearly blind to S and Z** (point 5).
5. **[minor] One statement errs against the candidate.** At S tau0 = 4 and 1 tau0 it *is* nearer than memory off with cap: lower ends .046 and .025, just short of .05. "Does about as well" fits only 1.5 tau0 (.004, -.005).
6. **[minor]** `frozen.md` says nothing changes after the first exact draw in shear. The second addendum did change what follows a miss, after start I.

## Rulings
**1. Amendments: honest, and decisive.**
- *First addendum.* Committed 11:17, before any exact draw in shear by the record. Known then: C8's noise miss and the label changes at d = 1; no M in shear against exact draws. Its reason is right: closure and exact flow live on the same cut waves, so the label change isn't an error of M. M on the lower net bears this out (upper ends <= .034). The broken-rival rule made "follows" harder and cost one cell.
- *Under the first text:* C8's miss "stops everything", so **no whole answer**. Had C8 been met, seven cells fail the label line for the candidate; in the eighth (start II, S tau0 = 2, 1 tau0) memory off fails it (.0302, .0313). So **no follows and "no decision"**. "Go on" couldn't have come out.
- *Second addendum.* Without it start II ends, again with no whole answer. The runner knew start I (four follows) when asking. That is a flaw of order, not of result: the line stayed 1e-12, the repeat couldn't be steered, and it moved Y by 2e-13. Pages and status at b949af80 name the reading as done but not its outcome. That the question itself was silent rests on the runner's word.

**2. Programs: the page's equations; the page's (7) is wrong for lone trios (corrected by the judge's addendum).** All 16 hashes match. After start I was read, `read.py` changed only in C8's file name for start II. By reading: same cut, no aliasing, pairs (u, -u), linear motion of the same draw; the draws take from the closures only the start and the wave list. I derived the exchange factors (2 and -4) again.
*Replay:* own C code for (1) to (8) in 3x3 matrices, all waves, own cap; own exact draws (plain fourth-order steps on the whole equation, own seed, 3000 pairs). d = 1, start I, S tau0 = 2, 1 tau0:

| M | mine | printed |
|---|---|---|
| candidate | .113 [.093, .141] | .121 [.101, .141] |
| linear + h | .121 [.101, .149] | .126 [.105, .145] |
| memory off, cap | .265 [.239, .300] | .247 [.228, .266] |
| memory off, no cap | .477 [.449, .515] | .458 [.436, .481] |

I had read `joined.c` first, so this isn't blind.

**3. M: right estimator, honest ends.** On made-up data with known truth the 95% ends held it in 98 to 100% of 200 trials; they are too wide, not too narrow. At a true M of .02 with large noise the point value reads high (.08), so small M's at d = 1 are upper guesses. *Weighting:* M is ruled by the strong waves. An entry holding a share f of |Y|² can be off by M/sqrt(f): at M = .15 and f = .05, by 67%. In a sum over waves such as the momentum handed over, errors can add up while the terms cancel, so **M sets no limit on the stress.** Yes/no in my cell: some entry has more than 1.5 M: yes; more than .25: no. The weaker half of the waves, taken together, is above .25: **yes**; it holds under 5% of |Y|².

**4. Words: recounted, right.** Seven follow, none misses, one "averages near, memory not tested"; four with "the cap alone would do it"; half widths <= .019; age change <= .0016; 216 solves <= 7e-13. "Go on" is the frozen outcome as amended. Independent throws: **two starts, at most four**; ages share a run, shears share their draws. In five of eight cells the memory gets no support at the .05 line. The three that give it are two starts at one shear, about two throws.

**5. Blind, not equal.** My closures alone, 1 tau0, start I: linear + h lies **.02** from the candidate in the averages (d = 1: .030, .021, .017 at S tau0 = 0, 2, 4; d = 2: .019 at S tau0 = 2), while memory off with cap lies .18 to .19 away. S and Z together move these averages by about 2%, a fifth of the candidate's own miss. So reading A neither supports nor harms S and Z, and "equal" may be said of these averages only, not of the answers. For a cheaper form: no loss is seen here from leaving S and Z out; that it is as good elsewhere isn't shown. h is what helps at S tau0 = 2. At S = 0, d = 2 the candidate *is* nearer (.204 against .238 and .258; .160 against .201 and .236; start II alike). That isn't about shear, and the report should say it.

**6. Uncut flow: nothing in seven of eight cells.** The label change (.036 to .108) is of the closure's Y, not of the exact one. In the eighth (.028) the closure is settled between two nets; that too is no statement on all waves.

**7. Does it earn the work between walls? As permission, yes; as evidence, no.** `decision.md` point 4 ties resuming to this outcome, and no obstacle was found. It isn't a reason for the candidate over linear + h, nor support for a wall solve or for the cost of S and Z.

## May be said
- "For the equations cut to these waves, with none entering, two starts put suddenly in shear, to 1.5 lifetimes: the second-order exchange with C = G R and the cap lies within a quarter of the exact one, weighted by strong waves, with the candidate's memory, 1c's or linear + h alike."
- "A memory beats none, both capped, by .05 or more in three of eight cells, all at S tau0 = 2."

## May not be said
That S or Z is supported; that the forms are equal; that the answers, the stress or weak waves are right; anything on uncut or settled flow or walls; "eight tests"; anything for or against 1c in the small box.

## Corrections, exact words
*report.md*
1. After line 2 of the answer: "By the printed ends 1c and linear + h earn the same words, and memory off with cap six follows and no miss (their lower net wasn't read). So 'go on' is no support for the candidate's own terms."
2. Line 3, last sentence: "Only three cells, all at S tau0 = 2, show at least .05 more than the cap; at S tau0 = 4, 1 tau0 the gain is real but smaller (lower ends .046 and .025)."
3. Line 5, add: "Under the first frozen text there would be no whole answer: C8's miss stopped the run, and by the label line no cell could have followed. 'Go on' rests on both addenda."
4. "This reading can't tell them apart" becomes: "This reading is nearly blind to S and Z: they move these averages by about 2% (audit). At S = 0 the candidate is nearer than both, by .03 to .08."
5. Under "What this doesn't say", add: "M is ruled by strong waves; it sets no limit on the error of one entry, of weak waves or of the momentum handed over."
6. "the judge counts two to four" becomes "two starts, at most four".

*book_entry.md*
1. First "Taught" point, first sentence: "At S tau0 = 4 a memory without partners, once capped, comes within .05 of the full one at 1 lifetime (the full one is still nearer) and hardly differs from it at 1.5 (lower ends .004 and -.005)."
2. Second point, add: "That is blindness, not equality: S and Z move these averages by about 2%."
3. Under "Outcome", add: "1c and linear + h earn the same words. The answer rests on two addenda; under the first text there would be none."
4. In "Unsure", "which part of the memory helps at S tau0 = 2" becomes "whether S and Z help anywhere; at S tau0 = 2 h alone does as well".

## Not checked
The closures' distance at d = 2, S tau0 = 4 (run stopped by me, unfinished). My replay covers one cell at d = 1, one start, one shear, one age. No exact flow at d = 2, start II or S tau0 = 4. 1c and the round form not coded by me. `joined.c` read, not proven line by line. The runner's local files and messages not seen. Whether 1c or linear + h pass the lower-net line. No standard model applies: this is a test of a closure step, not a benchmark row. My exact draws and closures are deleted; only M, distances and yes/no were printed. Nothing was refused.
