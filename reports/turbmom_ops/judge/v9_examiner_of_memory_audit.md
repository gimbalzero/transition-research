JUDGE REPORT  mode=AUDIT  item=version 9 examiner of memory (memory2.md) and amendment (memory2_lines.md section 10)  commit=b34fc30
Judge: Jorunn. Paths are relative to `reports/turbmom_ops/push/v9-chances-in-motion/`.

# VERDICT: UPHELD WITH LIMITS

The stop ("depends on how the energies are held") follows from the logs, with or without the amendment, and the numbers reproduce. The limits: at least one verdict "with paths" rests on truth noise, "In short" drops the qualifier "with paths", and a few things the lines ask for are missing or worded against them.

## Ruling on the amendment (lines, section 10): ACCEPTED; verdicts marked "with paths" may be used, with the limit in finding 1

- **Order.** The section is in commit e5248c6 (20:58:57). Closure logs for the concerned nets first appear in b34fc30 (23:11). The path logs committed at e5248c6 print no two-by-two matrices, which the closure needs as input. This supports "written before". History cannot show that nothing was run unlogged. The disclosed trial numbers are in no committed log.
- **Wording against code.** `read2.py.txt` applies it as written: per counted trio, difference of the two steps and twice each step's standard error under 3% of |Pi_t|; a net is out if one counted trio fails; value = mean of the two steps. Paths are used for exactly the 28 cases that `settled2_rung10` calls not settled, the ladder for the other 26. The rule tests transfers only, not the equal-time matrices fed to the closure. The energies of the two steps agree within 0.5%.
- **Bias.** I found none toward a chosen verdict. On 27 of 28 unsettled cases the ladder's distance to the path values shrinks at every rung from 8 to 10. My path code at new seeds agrees with their path means within 2.4% of |Pi_t| on the 10 cases I redid.
  - Had the unsettled top rung been used instead (which the lines forbid), rho would be higher by .04 on average and up to .21. So the replacement matters.
  - It is also the only source of any "right" verdict: without it there is none at any R.
- **The stop does not depend on it.** "Depends" is in more than half of the examined kinds with paths at R = 2 and 4 (7/10, 8/10) and without them at every R (3/5, 3/5, 3/3).
- **The stated reason is stronger than shown.** "Where the ladder has settled the two agree within the noise" rested on one net and one step. On *S equal uneven 1*, R = 1, settled at rung 10, my paths differ from the ladder by up to 4.4% of |Pi_t| (vector), 3.2% in one component, against twice the standard error of 2.8%. The ladder there still moves by 2.5% over two rungs. No verdict changes from this.

## Findings

### Decides (none overturns the headline)
None.

### Limits
1. **One verdict "with paths" is not robust: Se-s at R = 1.** `memory2.md:12`, `read2.log.txt`.
   - "Depends" there rests on one number: way A, *S equal uneven 2*, trio 1, rho = 1.1071 against the bound 1.1. All other Se-s trios pass in both ways.
   - The truth for that trio is the mean of two path steps that give rho_A = 1.089 (step .1) and 1.126 (step .2). Their |Pi| differs by 3.2% as a vector.
   - My runs at new seeds (48000 paths, steps .15 and .08) give 1.096 and 1.097.
   - With either of mine, Se-s at R = 1 is "right" in both ways, and the row would read 5 right, 3 depends.
   - The table is correct by the rule on the committed data. That cell is "not distinguishable".
2. **Several "right" verdicts sit closer to the 1.1 line than the 3% truth uncertainty the amendment allows.** Largest rho in way A: L-s R = 2, 1.095; Sv-s R = 1, 1.094; Nv-s R = 1, 1.087; Ne-s R = 1, 1.083. My replicates kept the first, second and fourth inside 1.1; the third I did not redo. In way W, Sv-s at R = 4 is at .909 against .9. The "depends" verdicts at R = 4 are not marginal: each kind's largest way-A rho is at least 1.15.
3. **"In short" says more than the unamended lines support** (`memory2.md:4`). "8 of 10 ... 2 ... none" at strong exchange is the with-paths count, and the paragraph does not say so. By the lines without the amendment, R = 4 has 3 "depends" and 7 "not examined", and is *unexamined*. Line 2 and section 1 do say it. `page.md`, entry of 23:10, has the same omission.
4. **The binding naming rule is broken** (lines:25, "Called rho in every report, never memory"). `memory2.md:5` ("too long a memory"), `:33` ("bare memory", "the eddies do shorten the memory a lot here"), and the title's "examiner of memory". Line 33 draws the very inference about memory time that the rule forbids. What `bare2` shows is that trio transfers with no eddy damping exceed the exact ones.
5. **A pre-committed consequence is cut short** (`memory2.md:19`). The lines, section 6, say that on this outcome version 9 also "says that a closure's trio can't be examined apart from how its pairs live in time". The result reports the stop and omits that sentence, then offers a "reason to ask again".
6. **A "right both ways" row is left out** (`memory2.md:19`, item 3). It lists R = 1 only. L-s is also right both ways at R = 2 with paths, as the table above it shows.
7. **The negative made-up stirring is not reported in `memory2.md`.** The lines say the lowest eigenvalue of Q is reported for every wave and give a negative one a name. It is negative on 28 of 324 waves, in 22 of 54 cases, all *holes* (minimum -.075). It is in the logs only. So `:34`, "W holds the energies by white noise", does not hold for those 22: a negative direction is not a noise.
8. **The independent check of lines section 4 is not reported** (*holes 1* on S and *uneven 1* on L, R = 2: energies within 1%, each counted Pi within 3%). I computed it from the committed logs and it passes: energies .50% and .62%, transfers at most 1.6% and 2.1% of |Pi_t|. The second net is not settled on the ladder, so for it this is not a check of a settled value.

### Minor
9. **Freeze deviation with no effect.** The lines say the range is doubled; `examine2.py.txt` uses 9 to 14. My runs on four cases at range 9 and 18 give the same rho to four figures.
10. **Unlogged runs.** The first path runs (no matrices) and the three 12000-path results that failed before being rerun at 48000 are not committed, so "same seeds" and the failures cannot be checked. The rerun was applied only to failing nets; it concerns noise, not any closure value.
11. **Documented commands fail.** `python -x memory2.py.txt ...` (also the headers of `closure2`, `examine2`, `settled2`) stops with a SyntaxError, because `-x` skips the line that opens the docstring. Without `-x` they run. `settled2` and `bare2` also need per-net exact files that are not committed (only the joined log).
12. **"One trio is off both ways at every R"** (`:25`) is true as written. At R = 4 a second trio is also off both ways: *S viscous holes 2*, trio 0, W .880, A 1.192.
13. **The guess.** The lines also guessed "all right at R = 1". That failed too and `:5` does not say it.

## Reading (item 2)
My own parser reproduces every row of both tables, the counts of section 2 (ranges, largest chi, 70/66/69 against 39/24/18, 69/66/68 above 1) and the section 3 and 4 figures I checked. `read2.py.txt` re-run gives `read2.log.txt` byte for byte.
- Rows of section 6 of the lines that apply are "depends for most kinds", "fewer than six examined at R = 4" (without paths) and "right both ways". "Too little, too much or wrong share, both ways" does not apply, and is rightly not claimed.
- Reading in the failing net (*S equal uneven 1*, R = 2) changes no verdict.

## Section 3 and the control (item 4)
- Correctly labelled as outside the verdict lines. The own-feet numbers hold (rho .855 to 1.048, energies at most 2.3%).
- **W and A.** The remark is right in substance. W is the own-feet closure with Q solved for instead of given, and Q minus the true stirring is the transfer miss, so W goes to own when the energies are right. Per trio, |W - own| has median .003, .006, .012 and maximum .022, .046, .065 at R = 1, 2, 4. |A - own| has median .08, .14, .17 and maximum .18, .24, .29. "Nearly the same fact" is fair; it is not identical. This does not make W correct and A wrong, and the text does not claim that.
- **`bare2`** is computed as described (G = exp(-nu t), C = G C(0)). Its ranges over 216 trios are confirmed: 1.09 to 1.61, 1.17 to 2.00, 1.29 to 2.46.
  - Put through the rows (way-A-like only), bare gets no "right" kind: at R = 1, 6 "too much" and 4 "can't tell"; at R = 2, 8 and 2; at R = 4, 10 "too much".
  - So the test could have failed a closure with no eddy damping. It does not show the test resolves errors of the size that separate W from A.

## Replayed (item 3)
| What | How | Agreement |
|---|---|---|
| `read2.log.txt` | their program | byte identical |
| Ladder, *S viscous holes 1* R = 4, rungs 7 to 9, both rulers | their program | every printed number identical |
| Ladder, *L viscous uneven 1* R = 1, ruler .6, rungs 9 and 10 | their program | identical |
| Path line, *L viscous uneven 2* R = 1, step .2, seed 101 | their program | text identical |
| Closure, *S equal uneven 2* R = 1, 12 lines | their program | identical but for timing |
| Closure, all 18 cases at R = 4, ways W, A, own, step .06 | my code (24 real variables, couplings from projected Euler, other marching scheme) | rho within .0029 (W), .0021 (A), .0046 (own); chi within .0023 |
| Path truths, 10 unsettled cases, new seeds, 48000 or 96000 paths | my code (other integrator, independent groups for the error) | within 2.4% of \|Pi_t\| |
| Path truths, 2 ladder-settled uneven cases | my code | within 1.1% and 4.4% |

`tools/verify_logs.py` was not run; I replayed directly.

## Wording that may be used
> "On these small nets (six waves, white stirring, this direct-interaction closure at fixed places, given the true equal-time averages, held in two ways), the test stops by its own lines. Whether a trio's transfer counts as right depends on how the energies are held. With truths from random paths where the ladder has not settled, this is so for 7 of 10 kinds at R = 2 and 8 of 10 at R = 4, the other two being 'can't tell', with none 'right' at R = 4. On the ladder alone, strong exchange is unexamined (3 kinds of 10), and 'depends' holds for the kinds that are examined. It does not say which kinds of trio the closure gets wrong."

> "At R = 1, with paths, L-s, Sv-s, Ne-s and Nv-s are right both ways within 10%, and L-s also at R = 2. Several of these are within 2% of the bound, and Se-s at R = 1 cannot be told apart from 'right'."

> "Outside the verdict lines: given the true stirring, the closure's energies on these nets are within 2.3% and rho is between .855 and 1.048. With no eddy damping rho is well above 1."

## May not be claimed
- That rho is a memory time, or that these results measure how long eddies keep anything.
- That either way of holding the energies is the right one.
- Anything about Kaneda's form, version 2.2, a flow, walls, mean shear or many partners.
- That energy misses are not a matter of time-keeping.
- That any number here sets or mends a form.

## Not checked
- Ladder replays beyond the two cases above; no independent ladder code of my own (the path comparison is the independent check of the exact side).
- My own closure at R = 1 and 2 on all cases.
- Path replicates of the other 18 unsettled cases, including *S viscous uneven 3*.
- The first-run path outputs, which are not committed.
- The core-hour figure.
- The literature and the lab book.
- No closed or sealed file was opened.

Nothing was edited, committed or pushed, and both checkouts show a clean status. My programs and their logs are in the session scratch folder `jorunn/` you named. I deleted only my own intermediate arrays there.
