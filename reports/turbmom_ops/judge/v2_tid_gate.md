JUDGE REPORT  mode=GATE, second round  item=b1d/v2_tid.md, version2_options.md  commit=d79c8581 (measure and moved runner read at adc88753)

**VERDICTS**
- **Stage one, T-ID: GO WITH CONDITIONS** (changes 1 to 7).
- **Stage two, T-ROT: GO WITH CONDITIONS** (changes 8 to 11), and only after an OPEN that counts. **As written it is not runnable:** its rule 3 returns "no single set fits" for a law that is exactly right.
- **g4 alone: does not count.** Your proposed rule is lawful and not circular; limit and wording are in change 3.

No further round is needed if the changes go in as worded, the made-up checks are rerun and committed first, and no real-data number is seen before that. Any other change comes back to me.

**Know this before spending the run:** at the page's errors, for a law of this class, the counted answer is "not open" in all 18 made-up cases. Stage one is then mainly a test of MISFIT, and the exception will probably stay shut.

## FINDINGS

**1. decides (T-ROT). Rule 3 is built in.**
- The rms at each rotation rate uses the raw difference, but the fit has a separate Reynolds-number trend. The rule charges that trend to the law. The made-up check hid this because its trends are small (0.02).
- By hand, Rogers & Moin's b_11 suggests a trend of about 0.06 at S t 8 and 0.25 at S t 14, per unit of 32/Re_λ.
- My check, one exact law everywhere, 6 sets per law:

| Trend put in (b_11, b_22, b_12) | "No single set": SSG / LRR | With the fitted trend removed first |
|---|---|---|
| none | 0/6, 0/6 | 0/6 (SSG only) |
| 0.06, −0.04, −0.01 | 3/6, 4/6 | not run |
| 0.10, −0.06, −0.01 | **6/6, 6/6** | 0/6, 0/6 |

- With the trend removed, different laws with and without rotation are still caught, 12 of 12.
- Your prediction of 80%, failing first at R = +1/2 and −3/2, is where this artefact appears.

**2. decides (T-ID). MISFIT can't see a law that changes between slow and fast shear. This can be mended.**
- With LRR in one group and SSG in the other, χ²/dof stayed below 1.3 in 24 of 24 sets. The page's own log then gives FIXED in 3 of 6 for one pairing, with the true value inside only 20% of the time.
- Asking whether the whole-list set is acceptable to the slow runs alone separates them:

| | Penalty on the slow runs |
|---|---|
| one law everywhere (36 sets) | 0.2 to 3.3 |
| two laws (24 sets) | 8.2 to 18.6 |

**3. limits. The error size is chosen, but the misfit checks it.**

| Errors told against true | χ²/dof | Page's answer |
|---|---|---|
| twice too large | 0.22 to 0.29 | OPEN (g4) in 6 of 6; an artefact |
| right | about 0.9 to 1.2 | as on the page |
| half too small | 3.5 to 4.6 | MISFIT in 6 of 6 |

The page widens intervals when χ² is high but never narrows them when it is low. Change 2 mends that.

**4. limits. The trend's form is assumed.** With data made with 1/Re_λ² and fitted with 1/Re_λ, 4 of 12 sets became MISFIT and the true value was inside only 77 to 80% of the time. "The constants then belong to high Reynolds number" is an extrapolation: the sheared runs reach Re_λ of 10 to 85.

**5. limits. Inputs not on the page:** Re_λ = 200 for both Tavoularis papers and HOM27, ν = 1.5e-5 for HOM20, P/ε = 1.56 for the algebra. HOM27 is run by a mapping (R = 2s/(1−s), shear reduced by 1−s). I checked it by hand and it is right, but it must be stated.

**6. minor.**
- "S k/ε 7 to 24" is the middle reading; the high end reaches 32.
- The runner opens for any existing report file, a NO GO included.
- T-ROT's final verdict and its "must have fixed what was open" are not computed by the code.

## 1. STAGE ONE

**The ten changes:** all made.
- Number 9 gives a source for the yardstick (LRR against SSG), though not one tied to an effect.
- Number 5 is completed by change 3.

**Can the rule return each answer for reasons other than its limits?** Partly.
- FIXED and OPEN follow from the error size and from which law is true. They are nearly known before the data are read.
- MISFIT depends on the data, once change 1 is in.
- `turbmom_v2_tid_madeup` reproduces (verify_logs OK).

**Errors and confidence rule:** acceptable as declared choices. A 95% profile with correlated errors is sound. The 1.3 limit has a chance of 0.3% of rejecting a right law (199 degrees of freedom).

**What "constant X is undetermined" means:**
> Given the chosen errors, the linear slow term and the assumed Reynolds trend, the list's shear flows and log layer allow X to vary, the others refitted, by at least the difference between two published models.

It does not say that X matters. With change 3 it is enough for SPEC section 9; without it, it is not.

## WHEN AN OPEN COUNTS
- **Lawful:** it only tightens the exception. SPEC asks that a constant be undetermined, and an added condition can't open what SPEC keeps shut.
- **Not circular:** the measure is algebra on homogeneous turbulence. It uses no measured rotating value and no benchmark flow. Drop the audit of the channel as a reason, as you propose.
- **How I set the limit, openly:**
  - I had computed the lower-end changes on my own made-up data before your message, and read the author's log before settling the number. So it is not blind to the widths.
  - The lower-end limit is half the LRR to SSG difference (0.31), the page's own yardstick.
  - The limit on the b_12 ratio comes from the page's error table: about one standard deviation of what two rates can fix (0.010 paper, 0.010 run and 0.010 station halved in variance by A and B, on b_12 = 0.155).
  - Both come to 0.15.
- **It doesn't hang on the number for g4.** Largest lower-end change for g4: 0.05 at the page's errors, 0.12 at twice those. Its median change in the ratio is at most 0.08.
- The upper end can't judge: LRR and SSG differ there by 0.01.

## 2. STAGE TWO
- **SPEC wording:** obeyed. Rates, components, times, errors and script are fixed, and all five constants act without rotation. But "for the constants named" conflicts with refitting all five; change 9 settles it.
- **"No single set fits":** testable and not built in, once rule 3 is changed. Rules 1 and 2 alone caught all 12 two-law cases. Using the ends of the ε/k range does not force "undecided": one law passed 24 of 24 at the file's own ranges.
- **Exclusions:** HOM12, HOM14 and HOM27 are kept as tests and never fitted.
- **Limit:** five rates of one paper are treated as five papers. That makes the intervals somewhat too narrow.

## 3. SLOW QUADRATIC TERM AND SCREENS
- Leaving it out is lawful and stated. "A sixth constant can only leave more open" is not the whole story: it can also turn MISFIT into a fit.
- **Your weak point 2 stands for this term.** With SSG's value of 4.2 the slow-run check does not see it either (penalty 0.4 to 3.3). At the page's errors the bias is small and the true values stay inside. So a fit never shows that the slow term is linear.
- **Screens:** I found none that should already be registered. Made-up data count nothing. With change 4, T-ID counts 6, not 5. T-ROT's 12 + 15 is right. SPEC wants the line in the register before the next screen.

**The three changes after made-up results:** lawful and disclosed.
- *Drifting errors:* asked for by me.
- *χ² limit 1.5 to 1.3:* stricter.
- *Dropped second verdict:* harmless. With fixed offsets all 8 of my sets read MISFIT, because the made-up data contain drift. Interval widths hardly changed, except g4's.

## CHANGES REQUIRED

**Stage one**
1. *Section 4, MISFIT, add:* "or if the whole-list set raises the misfit of the runs whose S k/ε never exceeds 10, with the steady states, by more than 7.81 above their own best fit (95% for three numbers; limit set by the judge after made-up data)."
2. *Section 4, interval, add:* "For OPEN, each width is also multiplied by √(χ²/dof) when that is below 1. The constant is open only if the narrowed width still reaches its yardstick."
3. *Section 4, new line:* "An OPEN counts only if, along the interval of a constant that is open, the others refitted, the lower end of the window at P/ε 1.56 changes by at least 0.15, or b_12(R = −1/2)/b_12(0) at P/ε 1.56 changes by at least 0.15. Otherwise the outcome is OPEN, NOT COUNTED, and the exception may not be used. Limits set by the judge on 2026-12-23, after made-up widths were seen." Apply the narrowing of change 2 here too.
4. *Section 3, Reynolds number, add:* "The fit is repeated with 1/Re_λ² in the same place, scaled as (32/Re_λ)². If the two outcomes differ, the answer is UNDECIDED and the exception may not be used."
5. *Section 3:* list the inputs of finding 5. Replace "The constants then belong to high Reynolds number" with "The constants are extrapolated in Re_λ by an assumed trend."
6. *Section 5, weak point 2:* delete the channel audit as a reason and point to change 3.
7. *Made-up check:* add change 1, change 2 (errors told twice too large) and change 3, plus one case with trend 0.10, −0.06, −0.01. Print the fitted trend in every report.

**Stage two**

8. *Rule 3:* "the rms error at any one rate, **after the fitted Reynolds-number trend is taken out**, above 0.043". Add the trend case above to the made-up check.
9. *Replace "for the constants named":* "All five are refitted together. The constants not named must stay inside their stage-one 95% intervals; if one leaves, no single set fits."
10. *Code:* compute the final verdict from all three ε/k readings, the interval test and change 9. Run only after a counted OPEN.
11. *Section 8:* S k/ε 7 to 32; "five rates of one paper are treated as separate papers".

## 4. WHAT EACH OUTCOME ALLOWS

| Outcome | May say | May not say or do |
|---|---|---|
| **MISFIT** | "One set of this linear form can't follow the list's own shear flows within the stated errors" | that a class is dead; use the exception; drop the fast runs afterwards and refit. The broken assumption is named first, in a judged derivation |
| **FIXED** | "With these errors the list sets the four constants more finely than LRR and SSG differ" | that the values are true or the form right; use the exception. Rotation is then a prediction of the fitted set |
| **OPEN, not counted** | "Constant X is open but hardly affects the response to rotation in homogeneous turbulence" | use the exception; claim anything about walls or friction |
| **OPEN, counted** | the exception may be used once, as frozen here | that the list "can't fix rotation" in general |
| **UNDECIDED** | "The answer depends on the assumed Reynolds trend" (or, in T-ROT, on the ε/k reading) | use the exception |
| **T-ROT: one set fits** | "One set is calibrated on plain and rotating shear, one rotating paper" | predicted, validated, or anything about walls; HOM12, HOM14 and HOM27 are shown beside it |
| **T-ROT: no single set** | "This five-constant form can't fit both within the stated errors" | "no stress-only law can" |

**The option page:** the seven corrections are accurate. In number 2, "remove most of the weak direction" should read "with the errors chosen in v2_tid.md".

## NOT CHECKED
- Neither stage was run on real data. I loaded the inputs through the page's readers to check counts and ranges (207 numbers; 303 with rotation), and evaluated no model on them.
- Change 3 with its final limits as a complete rule. A tighter version (0.30 on the lower end, or 1.6 on l at P/ε 1) gave 0 of 18 counted at the page's errors and 6 of 18 at twice those, so both answers exist. The 0.15 version rests on the interval widths, not on its own tally; change 7 covers it.
- Changes 1, 2, 4 and 8 together in one run; a trend that differs between rotating and plain runs.
- `turbmom_v2_tid_rotation.log` was read, not replayed. The split at adc88753 was checked by diff: the fit is unchanged, with printing and the rotation measures added.
- The papers' own Reynolds numbers; HOM12, HOM14 and HOM27 results.
- No injection/suction data, sealed file or score rows were opened. My worktree and scripts are removed; nothing was committed.
