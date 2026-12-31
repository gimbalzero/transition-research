JUDGE REPORT  mode=GATE  item=`push/turning-part/plan.md`  commit=04f4aade  (Irmgard)

**VERDICT: GO WITH CONDITIONS (frozen with limits).** Reading, sign, size and rivals' numbers are right. Two rules can be read in two ways, one wrong case gets through the reader, and section 5 claims as news what paper already says. C1 to C6 are pushed before the reading. None needs a box run or an opened value.

## Findings
1. **[decides] The main line has a fork.** "The same word": are "positive" and "positive, small" the same? The program says no, so six positive answers can give "undecided". The text doesn't say.
2. **[decides] A wrong sign can enter section 5.** I exchanged +S and -S in made-up answers of size +0.006. The nudge's part is then added twice, the error at lag 1 grows about tenfold, and the start reads "not resolved" in all six. Main word: "negative", without a mark. By section 5 that would refute core 2. The plan's "flipped" case turns only the answer, not the nudge's part.
3. **[decides] The start's consequences are incomplete.** The program marks the main word if *one* of six is missed; the plan gives no number. "Not resolved" has no consequence.
4. **[decides] "Positive" says too much.** That 1c without cap, "size" and "label" are incomplete is known on paper (order S t³, upheld), as section 1 admits. Section 5 lists it as what the word says. Nor does "positive" show a turning at late ages. What she saw in her Gaussian boxes up to age 0.19 gives c of 0.0003 to 0.0005 by itself, and 0.0012 to 0.0020 if the turning only stays constant after that (mine).
5. **[limits] Weak between the rivals.** My made-up answers, 60 draws a row, noise 1.5 times her boxes' and correlated within groups:

   | true c | -0.0045 | -0.0002 | 0.0015 | 0.0020 | 0.0025 | 0.0030 | 0.0045 |
   |---|---|---|---|---|---|---|---|
   | main word is the true sign | 56 | 0 | 0 | 3 | 18 | 37 | 60 |

   The rest is "undecided" (once "small"). No wrong main sign appeared. Single intervals miss in about 4%. So "undecided" is likely for any turning below about half of 2c, and is no evidence for zero.
6. **[limits] The start line is a coarse alarm.** Half the known value is acceptable, because the next order can't be bounded. But a loss of 40% passes, and lag 1 says nothing about a loss that grows with age. The direction reading of these sets has an unexplained gap of that kind.
7. **[limits] Widening.** For 8 to 12.7 it is 0.00007, while the N 128 check has an error of 0.00034 of its own. It hardly protects there. This matters only for a word won by less than about 0.0005.
8. **[minor]** The guard opens for any file containing "FROZEN", "NOT FROZEN" included, and doesn't cover a copy of the sets. A second run isn't refused. "HANGS ON IT" misses "positive, small" against "negative".

## Rulings on the questions
1. **Reading: right.** By hand: y - x = G_ab - G_ba, positive with the flow's turning for U_a = S x_b; strain drops out. My own integration of four remade nudges gives the stored known part, apart from one constant, the mean for a round nudge (my separate value agrees within 8%, below 0.0001 in c). Taking the part out is unbiased: the nudge is independent of the flow and the factor isn't fitted. Only wrong nudges (caught) or a wrong sign (finding 2) could fake a turning.
2. **Rivals: confirmed** by my own code (shells and angles, no lattice sums), all six cases, within 2%. A, 5 to 8, with the cubic rest as in the plan: label and size -0.0002, fresh-p -0.0047, 2c +0.0065, 2a +0.0091, start 5.7e-5. 1c is zero at first order by symmetry; its rest I only read from the theory file. Fresh-p is fair as a declared extra, but it isn't the box's "fresh" and breaks the exact start itself. It only makes "small" harder.
3. **Lines:** complete and without overlap for one interval. The asymmetry (0.0002) is harmless.
4. **Third try: not tuning of the test.** Her boxes aren't the sets, each line came before its run, failures are shown, the choice of lag 1 is declared. It shows agreement within 3 to 7% in a small Gaussian box, by three fitted numbers for four ages, no more.
5. **Blind:** c in developed flow, all after age 0.19, the start there. **Not blind:** a positive early sign.
6. **Interval:** credible (mine 0.0013 to 0.0020). The factor 1.5 rests on a pilot of four windows. The noise pilot is clean: spreads only.
7. **Reader:** forms nothing forbidden, prints every rival and both versions, stops on a non-finite value, gives "no word" for exchanged windows. Guard judged from the code only.

## Conditions
**C1. Section 4, main line:** "Sign and size are judged apart. Main sign: positive (negative) if all six words begin with positive (negative). Main size: 'small' is added if all six carry 'small'. All six 'small' without a common sign: 'small'. Else undecided."

**C2. Section 4 and `turning.py`:** "At lag 1 the standard error with the nudge's part taken out must be smaller than with it left in, in each of the six. If not: 'wrong sign or wrong nudges, no word', and no main word. Both errors are printed." `check_turning.py` gets a case with the whole of `Gp` and `Gm` exchanged; it must give no word.

**C3. Section 4:** "If the start is missed in one or more of the six, the main word enters no row of section 5. If none is missed but not all six are met, the main word is marked 'start not resolved'; then 'negative' and 'small' enter no row, and 'positive' enters with the mark. The ruling on order S t³ stands, so the start line stays."

**C4. Section 5:** the rows are replaced by the sentences below, and this is added: "That 1c without cap, 'size' and 'label' are incomplete is known on paper and isn't a finding of this reading. A positive sign at early ages was expected from paper and from my Gaussian boxes; it isn't a blind success. Blind are c in developed flow and all ages after 0.19."

**C5. Section 9:** "(h) A true c between about 0.001 and 0.003 mostly ends as undecided. (i) The start line can't see a loss below about half, nor one that grows with age."

**C6.** `turning.py` carries C1 to C3. All cases of `check_turning.py` are run again and pushed before the reading; "late0" may fail as declared. The reading is run once, from a pushed commit named in its log, with this report as the gate file.

**May:** refuse to run if the output file exists; ask for an exact gate line; print the words also with a widening of 0.0005 in every size; let "HANGS ON IT" compare signs only.

## Sentences allowed
All with: "in this box, round flow at birth, S = 0.5, ages to 0.48, two low speeds, two independent sets".
- **Positive:** "The first-order answer of single swirls is turned the way the flow turns, over the ages measured together. This agrees in sign with the exact start and with core 2. It shows neither the cause nor at which ages the turning arises."
- **Positive, small:** the same, plus "and it is less than half of what core 2 gives in either form."
- **Negative:** "The turning is against the flow's, though the start is met. Core 2 is refuted as the leading part at these ages, unless the measurement has a fault that grows with age."
- **Negative, small:** "A small turning against the flow's; core 2 fails in sign and size", with the same reservation.
- **Small:** "No turning as large as half of core 2's or fresh-p's. Zero isn't shown, and 1c isn't supported", with the same reservation.
- **Undecided:** the six words, one by one, and "no joint reading; this is no evidence for zero".
- **Start met in all six:** "At age 0.048 the box agrees with the exact start within the line (half its value plus three errors)."
- **Not allowed:** "derived", "predicted" or "blind" for the positive sign; that core 2 is right; 2a against 2c; that 1c's stress or transfer is wrong; six independent tests; any use of c in an equation.

## Not checked
- **The guard was not run.** My first test command pointed the reader at the true sets without a gate file, relying on the guard itself. The safety control refused the command before anything ran. I dropped that part and ran the rest on made-up files.
- Not rerun: her boxes and the comparison scripts (logs and code read), `rates.py`, `check_remake.py` over all windows, 1c's cubic rest. No raw box files seen.
- That nobody has opened the fourth column can't be proven from commits; I found no committed log that prints it for the sets.
- From the stored sets I opened `name` and `spec` only. I saw no stored turning value. Nothing outside my folder was changed.
- Programs: `own.py`, `mk.py`, `files.py`, `lin.py`, `mean.py`, `e1.py`, beside this report.
