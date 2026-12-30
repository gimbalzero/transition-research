# Judge's report: gate of the split of version 2.2's step
Stored word for word. Judge: Ragnfrid (fresh, neutral brief). Item: `push/v3-motion/split_22.md` at 245363fe4.

JUDGE REPORT  mode=GATE  item=split_22  commit=245363fe47211e1b0b9decf7de2ae09e7257e649  (Ragnfrid)
VERDICT: stage 1 CLEARED WITH CONDITIONS; stage 2 NOT TESTABLE AS WRITTEN.
The formula is the form's, but the program misreads energies in time, the words claim more than B and D can carry, and stage 2 has no working check.

FINDINGS (most serious first)
1. [decides] D is a hybrid, not the form's step. With averages unlike answers it loses equal sharing: at equal U, max exchange is about 2000, against 1e-11 for B and C (my run, form's numbers, made-up shortening). C and D then differ by 9 to 23% of B, so the choice between them can change the word. "D decides" rests on answers being near theory, measured in a stirred, developed box, not this flow. "I can only measure Gc" is wrong at r=0: from a Gaussian start, average equals answer exactly (judge/push_memory_measured_singles_audit.md).
2. [decides] B and D use g from the form's OWN run, driven by its wrong energies (10% low), not by the draws'. So "the averages g U are at fault (memory equation or C=GR)" can also come from the step, through those energies. Size not quantified. "THE STEP is at fault" likewise cannot separate step, answers and finding 1. "The repair starts at what a trio does together" is not carried.
3. [decides] split.py table() takes U at round(r/dt). With the planned step .02 and reading step .05, 12 of the 25 times are off by half a step. The known-answer files use .025 and cannot see it. Effect on B, form's numbers: up to 0.5%.
4. [decides, stage 2] "Early check missed: no word at all" is not in the code: stage 2 sets early=True. Stage 2 has no check of its own.
5. [decides, stage 2] T is never tested: the test replaces it by A. truth() itself agrees on a clean continuum (within 0.5%). On made() box files it is within 1% of A for stage 1 but 15 to 119% off for V=1 less V=0; probably made()'s placing of carriers, not settled. The hump is one choice with no error counted, though trap 9 of exchange_split.md asked for a second. Reading errors reach 3.5%, against a 5% line.
6. [limits] No saving in measure.py. Runs of about 25 to 35 min (72 s at N=96, scaled) break the project's resume rule.
7. [limits] exam_start.py is not on this branch (it is at b6af0e005). Of section 4's rows only the last has a committed script and output. That one reproduces exactly; formula against form (3e-13) and energy sum also hold.
8. [limits] Lines: 5 and 10% are chosen. With two seeds and half-difference up to 5%, a 10.1% miss passes as decisive. Code takes ratio of means, not the page's mean of d. "beside:" words at k=2.5 print before the early check is known.
9. [minor] Ride and grid rows: in my own shell measure (V=0, N=96) a ride of 2 moves memory by up to .003 and grid 1 against 2 by .016 at the top shell, not 6e-4 and 4e-4. Small for low k.
10. [minor] "Of the memories by size: nothing" sits beside citing memory-measured's table by size. Section 1 states "not what the carriers give" as fact; its source says unjudged, not shown.

ANSWERS
Formula: matches round.cpp term by term; measure.py's average is correctly labelled (earlier place, later read). Beyond k=9.6 the viscous continuation is untested against measured memory.
Words: the table has no gap or overlap (NOT DECIDED catches the rest). Refusing to name the memory equation is right. D deciding is not established.
Numbers to an equation: forbidden by the page; nothing is fitted. Cost: plausible within 4 core hours.

CONDITIONS, stage 1 (checkable by diff and rerun; no new gate if only these, and claims only narrow)
a. U is read at the exact r used, shown on a step-.02 file; known answers rerun.
b. A "step" or "averages" word is given only where C and D give the same one; otherwise it is stated as "with the form's answers" and not called decisive.
c. Every word says "the form's own-run g"; the memory equation and energy history are not separated. The trio-repair phrase goes.
d. "Beside" words wait for the early check.
e. Saving shown bit-identical; script dependencies, print-outs and file hashes committed.
Stage 2 needs another gate (findings 3 to 5).

MAY CLAIM: how the form's exchange formula, fed these inputs, compares with two draws' flux on a seen flow.
MAY NOT CLAIM: which half is at fault in general, that the memory equation is or isn't, anything about shear, other flows or repair size.

NOT CHECKED: runs at 256³; measured memories in the formula (not done, by instruction); version 10's particle comparison only at r=0, t=.8, N=96 (0.28% apart); Torfrida's trial; "about 2%" early-check error. 93b6ff3 was read from a temporary clone; my directory is removed, nothing else touched.
