JUDGE REPORT  mode=GATE  item=B1D SPEC section 4 check solves, faults, held  commit=3346e16

**VERDICT: NOT TESTABLE as written.** The intent is sound and no target, band or row moves. But two sentences contradict other rules, several details fork, and "accept" has no criterion. With the four texts below I would call it FROZEN WITH LIMITS.

I read the commit and SPEC, and ran no solver.

## FINDINGS

**(a) Same status for two readers? Not in every case.**

| Case | Settled? |
|---|---|
| Wall tight solve fails on 400 | Mostly. Open: may 400 still be the coarse half of the pair 400/800? This decides the row if the failure is at 12800 |
| Free level 0 fails | No. Level 0 and its domain trips are not clearly "ambient levels" |
| Free or sink ambient step fails | No. Either the whole sequence restarts on the next grid, or only the failed level does. The two can stop at different levels |
| Doubled domain fails | No. It uses twice the intervals, so it can pass 25600. Whether that is allowed is not said |
| Delta U+ | No. If only the smooth check fails, it is not said whether the rough solve moves on too |

**(b) Contradictions.**
1. [decides] "A check solve that converges and moves the value … is unconverged." An ambient step that moves the value is normal: the rules say go to the next level, and "cannot run" only after the last. A free-shear domain that moves S is doubled again. "As written above and below" does not repair this.
2. [decides] Step 4, "or fails to converge: unconverged", still reads as ending the row at once.
3. [limits] Section 5 gives each row "exactly one status", but has no "held". It also defines "not run" as "nobody has run it yet", which is false after a machine fault.

**(c) Failure into pass?** Not by itself. The pair, tight solve, ambient, domain and both starts must still pass together on one grid.
- [limits] It does give up to seven chances, so a model that iterates only by luck on one grid could pass.
- The existing labels cover only grids after acceptance. Earlier failed checks must be printed too.

**(d) Held: not safe yet.**
- [decides] **No criterion for "accept".** The judge has free choice after the values exist.
- [decides] **Not blind.** The record itself holds `value_centre` and `w` beside the values.
- [limits] **Which solves count** is open (finer grids, rejected grids, side solves). The known off-row case, SST on a rough wall at 3200 intervals, depends on this.
- [limits] **"Relative to the local value" is not what was tested.** The script scales u, w and temperature by the field maximum, and k and nu~ with a floor.
- The threshold is acceptable. It was set after off-row states were seen (736 of 740 at or below 1.1e-7) but before any row, and exceeding it only delays a verdict.
- "Accept" cannot score a row that has no value.

**(e) Targets, bands, rows:** none changed. Statuses can change, from "unconverged" to pass or fail, for every model.

## EXACT WORDS

**1. Replace "Check solves":**
> *Check solves* are the tighter tolerance and, where a flow has them, level 0, the ambient levels and the domain solves. If one **fails to iterate**, that grid gives no accepted pair, and the whole procedure for that start, from level 0 or the first ambient value, is repeated on the next grid. If only the tighter solve failed, the grid's ordinary value may still be the coarse half of the next pair. For ΔU⁺ the smooth and rough solves move on together. A doubled domain has twice the intervals and may exceed 25600; the grid it checks may not. The start is "unconverged" only if no grid up to 25600 passes. Every failed check solve is printed with the row. If a check solve converges and moves the value: tighter tolerance or sink domain, "unconverged"; ambient level or free-shear domain, the rules of that flow below.

**2. Step 4:** replace "or fails to converge" with "or has no accepted grid up to 25600".

**3. Replace "Machine faults":**
> *Machine faults* (disk, memory, a killed process, an unreadable saved file) are never a status of the model. The solve is repeated with the same source and settings, and the fault and the repeat are logged. Until then the row is "not run: machine fault".

**4. Replace "Held" from its first sentence:**
> *Held.* The correction is the "newton" measure of `validation/turbmom_b1d_solver_residual.py`, with its scales. It is taken over every converged solve of the accepted grids, their check solves and the finer grids; side solves do not count. A wall row above 1e-5 is **held**, whatever its status: no score is reported for its family, and it is named, with the correction, above the published tables. The judge gets the record without value, centre, band or error. "Accept" if, for every flagged solve, adding the full correction once changes the row's quantity by less than a tenth of the step-2 limit; the status worked out from the record then stands. Otherwise "unconverged". The ruling is filed with the record's hash before any comparison is shown. Nothing is solved again.

Add to the section 5 table:
> | held | section 4 step 3, awaiting the judge | no score is reported for its family |

**MAY NOT CLAIM:** that an accepted row is proven to have an exact solution.

**NOT CHECKED:** any code for these rules; whether version 1's frozen solver meets them, although the text applies to it as well; how often any case occurs on the rows.
