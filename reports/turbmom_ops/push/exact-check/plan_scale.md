# Plan: form 1c without its cut on the flow in box D, a diagnosis (Aurelio, 26 December 2026)
> **Judge: N GO WITH CONDITIONS, K STOP** (Ermengard, `judge/push_box_D_diagnosis_gate.md`, decfd5e on the coordinator's branch, on commit 6c09f6d6). The conditions stand below word for word and replace what stood here. The draft with the older closure is in the history at 6c09f6d6; that closure is struck.

**Diagnosis, planned after form 1c's words on D were read.** The plan has seen `logs/D_word.log`, table included. Nothing here is blind, a prediction or a test.

**Question.** How do r and d of form 1c on the flow in D change when its cut is left out?

**The form N.** Form 1c's step with the least change M replaced by 1; the projection on motions above the border stays at the start and after every age; all else as in form 1c.

**When this page is pushed, N hasn't met D.** Run on made-up averages only.

## What runs
| Part | What | State |
|---|---|---|
| Form and print program | `tools/exact_check_uncut.py`; the order of runs in `tools/exact_check_uncut_chain.sh`. Nothing in `tools/exact_check.py` or `src/turbmom/exact_check.py` is changed, so form 1c's path gives the same bits (*26 December, 21:48 UTC:* `tools/exact_check.py` was since changed for memory only, e33de77; its output on D is the same, line for line) | committed with this page |
| Known answers (N2) | `validation/turbmom_exact_check_uncut.py` and `.log`: against class `Uncut` 1e-10; energy at each age 1e-10; second program "without step M" 1% | hold |
| Print program on made-up numbers (N4) | `tests/test_exact_check_uncut.py`: a known change of -0.2 is found; a small one with noise reads "less than"; each reason for "no answer" is caught; a changed file or a failed E1 to E3 stops it; stop and resume give the same bits | pass |
| The ten runs on D (N3) | once, in `runs/exact/Duncut`, after box C's chain has ended | done 26 December, 21:52 to 22:59 UTC, commit 30ab37b; result in `uncut.md` |

**Readings of the text, fixed now.**
- N3: the block sums are linked, not copied. Before the runs and again before printing, every file of `runs/exact/Dsums` is checked whole against `logs/D_sums.sha256`.
- N5: counted on the motions above the border, as the cap counts, after the projection.
- N6: `ages` is compared with `main`, the other three with `ages`, as in C2. A question gets one sentence for r and one for d.
- N7: E1 to E3 don't depend on the form; they, E6 and the wobble are read from `logs/D_word.log`, made from the same sums. The energy made is taken at its worst over all ten runs. The whole matrix is printed without a sentence.
- If the runs can't end by 27 December, 08:30 UTC, they aren't finished or read, and that is said (the coordinator).

## The gate's conditions, word for word (binding; pushed in the plan before N meets D)
- **N1** K goes everywhere: question 2, its row, checks, outcome, expectation.
- **N2** "N is form 1c's step with the least change M replaced by 1; the projection on motions above the border stays at the start and after every age; all else as in form 1c (class `Uncut`)." The names "eighth form", "run N of the bench" and `cap=False` go. Known answers, in double precision on the made-up net: the option against `Uncut` 1e-10; energy at each age 1e-10; the second program's "without step M" 1%. The option-off path gives the same bits.
- **N3** Runs: `main`, `ages`, `border5`, `border7`, `modes`, `left0` to `left4`, settings of C2, in a folder of their own; 1c's files stay untouched, their hashes and those of the sums are shown to equal the logs.
- **N4** A print program without words and without the table by class, committed and tried on made-up numbers first. It prints N's r and d, the change N minus 1c, intervals, checks, and N5's numbers.
- **N5** Per age: in how many of the 966 blocks G R G^H exceeds R (by 1e-9, as the cap counts), and the largest excess. Nothing is repaired.
- **N6** Change: r and d each apart, per question, `main` minus `main`. Half interval = 2.776 x leave-out error of the five differences (coarse ages) + C1's shift of the difference + the sum of the sizes by which the four S4 runs move the difference. "Seen" if the change exceeds it. "Smaller than" = size of the change + half interval.
- **N7** No answer for a question if E1 to E3 fail there, if N's last three ages give d above 0.01, if anything isn't finite, or if an S4 run moves N's r or d by more than 0.02. No answer for all if the energy made exceeds 1e-4. No second try with other settings.
- **N8** One run, reported whatever comes. No decision to keep, drop or alter the cap, in any form or by anyone, cites it; it doesn't stand beside the bench's run N. Form 1c's words stay.

## The gate's sentences, word for word
Beside each: the labels F-c and R4, E6, the wobble, "Diagnosis, planned after form 1c's words on D were read", and "N's two-time averages are impossible in .. of 966 blocks at the first age."

| Outcome | Allowed |
|---|---|
| Not seen | "In the flow in D, leaving out form 1c's cut changes r (d) on [question] by less than .. ." |
| Seen | "In the flow in D, leaving out form 1c's cut changes r (d) on [question] by .. +- .. . This doesn't choose between having the cut and not having it." |
| No answer | "No answer for N on [question], because [check]." |

**Forbidden:** better, worse, closer, improves, passes, misses, not shown wrong (of N); "the cap is (isn't) to blame", "causes", "explains .. % of the miss", "isn't needed", "is harmless"; support for anything; "predicted" or "confirmed"; a sum over questions; anything without "the flow in D"; how bad or good d = 0.5 is.
