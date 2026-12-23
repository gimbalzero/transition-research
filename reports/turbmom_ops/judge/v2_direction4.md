JUDGE REPORT  mode=GATE, direction  item=Fourth decision + b1d/v2_hst_second_rate.md  commit=246f5f2

**VERDICT**

| Point | Ruling |
|---|---|
| 1 stop the campaign | **UPHELD** |
| 2 open the derivation | **ALLOWED as a paper study,** not as the start of version 2 |
| 3a R = 0 test | **GO WITH CONDITIONS** |
| 3b short runs as blind test | **NO GO.** As a code check: GO |
| 4 stop rule | **Rewrite:** its trigger is nearly built in and its conclusion too wide |

The study was revised after your commit (d89a673). Its figures replace those you quote.

## 1. THE STUDY

- **Rates between 0 and -1: sound.** The mode is exact. Revision 2 adds that every wave uniform along the stream grows by itself; I checked its 0.40 S for the next one. "Under 20%: odds 25%" is a guess, and revision 2 drops it.
- **Cost at R = -1: right in direction, soft in number.** Your 35 machine-days rests on a threshold carried between box shapes, which revision 2 abandons. In the source's own cube it gives 51 at twice the threshold and 14 at 1.3 times, right within a factor of two.
- **Smallest changes** follow from the log (150 campaigns per entry, so ±3 to 8 points). I did not replay it.
- **The honest reason has two parts:** R = -1 stops on cost. R = -0.5 stops on the *box*, since it was affordable. Write both.
- **New and relevant:** the source started with 10 to 30 times our energy and found that lifetimes depend on it. "Start too weak" is therefore a serious rival to "Reynolds number too low". Ledger 143 should name it.

## 2. THE DERIVATION

**Known:** constant coefficients fail in fast shear from isotropy (140), and the stress alone doesn't fix the rapid part (141).

**Not known:**
- that this matters in slow shear, where T-ID's slow runs fit without trouble;
- that it causes any benchmark miss. The rotation audit found constants alone remove most of the unstable-wall error at one Reynolds number.

**So it is a reason to study, not yet a broken assumption of version 2.** SPEC's Entry rule asks for one.

**141 also cuts against the plan.** Coefficients that depend on the stress alone are inexact too. Any form needs a closure assumption, declared as such.

**A better-founded target?** The map supports one: **supply across the layer.** It decides 15 rows, is needed in up to 37 more, and is the only broad ingredient with a form. The limits are on the same page: the form is published, it separates us from version 1 and not from the standard models, and it doesn't repair rotation. The later supply page was ruled unsound as written. So it is better founded by rows, not by novelty. The decision should say why rotation goes first.

## 3. THE TESTS

**(a) R = 0, stationary**

*The weakness:* at one state a constant set can match any three numbers. This test can refute the law. **It can't show that coefficients vary.**

At plausible stresses (0.18, -0.13, -0.15), in units of S k:

| Set | 11-22 | 33 | 12 |
|---|---|---|---|
| SSG, linear part | -0.29 | 0.15 | 0.25 |
| LRR | -0.35 | 0.19 | 0.27 |
| linear theory's constants at S t 6 | -0.07 | 0.09 | 0.20 |

It separates widely different laws, not close ones.

*Conditions:*
1. Law, constants and prediction are frozen and judged first, as three numbers with an uncertainty that comes from the law's own assumptions.
2. State whether measured b goes in. If it does, b may be opened first, the split only after the freeze.
3. SSG, LRR and the best constant set from allowed data are frozen beside it. **If they pass too, the result reads "not distinguishable".**
4. The pass limit combines the measured errors with the box and grid errors, listed apart.
5. Afterwards the split may not calibrate the same law.
6. The R = 0 pilot, check 5 and the plan's production lines all pass. The plan's "data only" line is changed openly.

**(b) Short runs repeating Brethouwer**

**Not blind, in either order.**
- His rapid and slow parts at R = 0, -0.5 and -1 are in the repository, digitised.
- They have been used: a screen fitted the rapid term to all rates; ledger 140 rests partly on his R = 0 runs; the code page's limits come from his A and B series; judges, this one included, have read the R = 0 columns.
- A repeat that passes the code check returns numbers already known. One that fails can't be used.

**Admissible use:**
1. *Code check,* limits first. My earlier ruling covers this, and only this.
2. *Known-answer check of a frozen law,* so labelled. It may refute. A pass is no evidence of prediction. His published numbers serve without any new run.

**Two facts to correct:**
- At R = -0.5 his data end at **S t 6,** not 8.
- *The uniform mode isn't shown harmless.* Without viscosity its energy grows about 200 times by S t 6, while k grows about 10 times. Its share therefore rises about twentyfold. A start share of 0.1% gives about 2%, 1% gives about 20%. Print it, with a limit set beforehand. It must be small at the start.

A blind test needs conditions whose split nobody here has seen. None is on the page.

## 4. SPEC SECTION 9

**The second exception stays shut. You are right.** Its condition (a judged test showing a named constant undetermined) was not met.
- "Set" includes *choosing a form*. If the rotating data reject one form and another is tried, they have chosen. Every form tried is counted and reported.
- The derivation lists which rotating data its author has seen.
- Shear at R = 0 is on the calibration list. A run used as a test is not also used to fit.

## 5. THE STOP RULE

- **Too strong as a trigger:** "no form without a free choice". By 141 a free choice is unavoidable, so the rule could fire on day one.
- **Too strong as a conclusion:** one failed law doesn't leave "stress laws with one-point coefficients" without a candidate. Quadratic terms, other variables and constant sets in slow shear are untested.
- **Too weak in practice:** no end date, no number of attempts, no definition of "fails".

**Wording that claims no more than it can:**
> "Stops if, by [date] and after at most [n] forms, none has every assumption named and every constant fixed by theory or the calibration list; or if a frozen prediction misses its limit at R = 0. Then **this derivation** has failed. That refutes the law tested, not the class. The direction goes to the owner with a list of what was tried and what stays untested."

**Point 5 of the decision is fair:** no full pass, 27 rows at best. The 10% is a bare guess.

## STANDING
- Campaign: stopped.
- Paper derivation: may start now, with 141 and "untested in slow shear" on its first page.
- Runs: only the R = 0 pilot, check 5 and the Brethouwer code check.
- R = 0 production: after a judged freeze.

**DISCLOSURES:** I opened Brethouwer's file for the k values at R = -0.5 and the list of stations; I had seen the R = 0 columns before. No sealed or closed file was opened, no row solved, nothing committed. Script: /tmp/claude-0/s/755704392552/scratchpad, directory hstgate6.*.

**NOT CHECKED:** the cited papers; the cost scaling; memory for Brethouwer's grid; the real start share of the mode; replay of the study's logs; most of the supply ruling beyond its first findings.
