# Judge's report: audit of the split of version 2.2's step, stage 1
Stored word for word. Judge: Gyrid (fresh, neutral brief). Item: `push/v3-motion/split_22_result.md` at 6ce7ae346. The page was corrected afterwards.

JUDGE REPORT (Gyrid)  mode=AUDIT  item=split_22 stage 1  commit=6ce7ae3463337d416d8b754624443a23cb8a6093
VERDICT: UPHELD WITH LIMITS. NO WORD is the right outcome and the numbers reproduce; several readings around them are not supported.

WHAT HOLDS
- Lines and programs are unchanged since 9faa6da2a (diff: only outputs, why_early, result, page, roster). Production copies of measure.py/flowD.py are identical; file hashes match. Order of hashing and reading rests on timestamps only.
- Gate conditions a to e are met in code and outputs. Exception: section 3 does not keep (c)'s qualifier in every sentence.
- My rebuild of `split.py read 1` is line-for-line stage1.log; why_early.py matches its log. B = +12.7% against 5%: no word.
- Form's early excess, checked with my own solver (N=96, box 6 pi, 12 seeds, each averaged with its sign reversed), through k=4, t=.02/.06/.2: form +0.6/+1.9/+13.5% (+-0.4), pairs +0.5/+0.8/+3.0%. Both tend to the exact flux, and the excess is real.

FINDINGS
1. [limits] Word by the back door: "So early on the excess isn't in how long single swirls are remembered." The lines give no word. Answers were never measured (C sets them equal to averages, D keeps the form's). Through k=6 at .2, C takes B from +16.7 to +10.6, so "hardly help" holds through 2.5 and 4 only (and for D).
2. [limits] "The formula does start right" is not shown by its table. The -1 to -3% at .06 is unexplained. On the production files, through 4 at t=.02 both closures are -6 and -9%. Each draw has a chance flux at t=0 (+.005, +.009; my fit) that averages out over many draws. why_early.py says "must go to 1 as t -> 0" and starts at .06.
3. [limits] The form/pairs contrast is shown through k=4 only. From the same programs and files, at t=.2: through 2.5, form +12, pairs +11; through 6, form +15, pairs -4. Pairs at .4: +11 and -5. So page.md "pairs stay within 4%" is false as a general statement. Through 2.5 the early draws are 6 to 18% off both closures (chance start); my ensemble at .2 gives form +3.6, pairs +2.5 (+-2.3). Two seeds agreeing to 1.3% does not measure this.
4. [limits] "Later they take a part of it, more than half in C and a quarter in D": "it" reads as the form's excess, but the fractions are of B's. Against the form's own run (A), through 4: at .8, A +21, C +18, D +34; at 1.2, A 0, C +13, D +29. D is 18% of B's excess at .8, 25% at 1.2.
5. [limits] Section 4: "before any memory has had time to matter" is wrong. The memories' own t² curvature enters the flux at the same relative order. "Begins as t²" does not follow from the table (from .06 to .2 it rises nearly linearly). My ensemble and the form-minus-pairs difference are consistent with t², not the page's numbers.
6. [minor] Measured memory is longer than the form's at k=4 and 6 (.066 v .034; .02 v .002). The numbers are printed, the fact is not said, and the lines' expectation assumed shorter.
7. [minor] "Ermengild's finding" rests on an unjudged section (8d, energy left, another flow) and has no path or label.

SENTENCES TO CHANGE
- "The formula does start right"
- "So early on the excess isn't in how long single swirls are remembered."
- "Later they take a part of it, more than half in C and a quarter in D."
- "before any memory has had time to matter"
- "The excess begins as t² beside the first term"
- page.md: "pairs stay within 4%"; "At .2 the draws' own memories hardly help."

WORDS THAT MAY BE USED
"Stage 1: no word; the early check failed. On two draws, V=0, through k=4, the form as coded carries 12 to 13% more than the draws at t=.2 and about a third more at .4 to .6; the pair closure is within about 4% through 4 up to 1.2 (-4% at 1.2). This does not hold at every wave number: through 6 pairs are 4 to 5% low early, and through 2.5 the two draws cannot separate the closures early. With measured averages in place of g, B's excess changes little at .2 through 4 (not through 6), and falls later, by an amount that depends on the answers assumed; no word."

WHAT IT MAY NOT CLAIM: which half is at fault; that memory is or isn't the cause, at any time; anything on shear, carriers or another flow.

NOT CHECKED: the 256³ runs and measure.py's known answers (not rerun; outputs read); production resume; box effect beyond my 6 pi ensemble; endless_box 8d; whether the author looked below t=.06. Closed files not opened. Nothing in the repository changed; my directory is removed.
