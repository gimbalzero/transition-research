# The turning part of a swirl's answer under weak shear: plan (Ysolde, 27 December 2026)
**State:** GO WITH CONDITIONS (`judge/push_turning_part_gate.md`); C1 to C6 are in the text, marked, and in the programs. **Nobody has opened, printed or plotted the fourth column of `Gp`, `Gm`, `G0`.** I haven't loaded those arrays at all. From the stored sets I used `name`, `spec`, `specd`.
**Decides:** whether the stored box shows a turning, and with which sign. No new box run. No measured number enters, chooses or adjusts an equation.

## 1. The question, and what is wrong with it
Does the shear turn a swirl's answer, beyond what linear motion does? Form 1c, "size" and "label" say no at every age. Ottilia's paper says yes, positive, with an exact start.
**Disagreement.** Her order S t³ from a round start is upheld by the judge (Radomir, as told by the coordinator). So "not zero" at early ages is already known on paper, and finding it is no news about 1c. What the box adds is (a) whether that start is met in developed turbulence, and (b) sign and size at the ages that carry the area, which no paper gives. Should that ruling ever fall, (a) loses its meaning and (b) stands by itself.

## 2. The reading
A round random nudge is given when the shear starts, U_a = S x_b, and is read along nudged paths. D is the answer, d the nudge, both by label.

    x = sum d_a* D_b,  y = sum d_b* D_a   (one size),   y - x = the answer G_ab - G_ba        (srun.py, fourth column)
    odd(t)   = [ (y - x) at +S  -  (y - x) at -S ] / 2S,      S = 0.5
    c        = area of odd over ages 0 to 0.48 / area of the unsheared trace        <- the reading

Positive = with the turning of the main flow's paths. By symmetry the strain can't enter it, and linear motion alone gives zero at first order. Units, lags, weights and ratio of means are those of the judged reading. The unsheared trace is `G0` in A and half the sum of `Gp` and `Gm` in C, as there.

**One thing is new: the nudge's own unevenness is taken out.** A random nudge isn't exactly round, so linear motion alone gives each window a turning that averages to zero. Every nudge can be made again from its seed and the stored spectrum (`nudge.py`; remade ones match the stored `specd` to 2e-7). Its exact linear answer, faded like the unsheared trace, is subtracted, minus the mean for a round nudge. This can't move the mean, only narrow the interval. The reading without it is printed beside.

## 3. What each rival gives
The box's own spectra at birth, the clocks of the judged reading, S = 0.5 (`rivals.py`, `rivals.log`). The next coarser age step changes them by 0.00003 or less.

| Set, waves | 1c | size | label, fresh as coded | fresh-p | core 2, bounded (2c) | core 2 (2a) | start at lag 1 |
|---|---|---|---|---|---|---|---|
| A, 2.5 to 5 | -0.0001 | -0.0002 | -0.0002 | -0.0037 | +0.0056 | +0.0072 | 3.7e-05 |
| A, 5 to 8 | -0.0001 | -0.0002 | -0.0002 | -0.0047 | +0.0065 | +0.0091 | 5.6e-05 |
| A, 8 to 12.7 | -0.0001 | -0.0001 | -0.0001 | -0.0048 | +0.0063 | +0.0092 | 7.2e-05 |
| C, 2.5 to 5 | -0.0001 | -0.0002 | -0.0002 | -0.0041 | +0.0062 | +0.0081 | 4.4e-05 |
| C, 5 to 8 | -0.0001 | -0.0002 | -0.0002 | -0.0054 | +0.0073 | +0.0106 | 7.2e-05 |
| C, 8 to 12.7 | -0.0000 | -0.0001 | -0.0001 | -0.0057 | +0.0071 | +0.0111 | 9.7e-05 |

The start is given before viscous fading (v), at the box's own clock 1.

- **1c, size, label** come from the judged programs' files, not from Ottilia's table. What they give isn't quite zero because S is finite.
- **"Fresh" needs a correction.** As coded in `sheory.fresh` it gives zero. But that answer sticks out along its own moved wave, which no flow without divergence can do. Kept perpendicular, the same words give the negative number (`check_fresh.log`). So "fresh" as the box defines it gives zero (the judge says the same) and joins the three zero ways. The perpendicular version is a rival of its own, called fresh-p here. In xy the slip is 0.002, away from 1c; no judged word changes.
- **Core 2** (the shear's pressure at scattered waves), forms 2a and 2c. For this reading they need only the judged unsheared rate: turning = g int X / 3 with X = int h0; 2c has 1 - exp(-2X) for 2X. 2c's shape is a choice. Core 1 gives zero.
- **The exact start:** (y - x) / trace at birth = sigma t³ / 18, with sigma from the spectrum before the shear. It is tiny at the first lag, as the table shows. Linear motion alone leaves about -0.038 S² t³ in the same half difference (the judge's number), at S = 0.5 some 2% of the start, far inside the line below.

## 4. Lines, fixed now
Intervals: 95%, groups of three successive windows of a chain, 4000 resamples, then moved outward by the largest mean change among my paired checks. That is the judged reading's way.

| Word, for each size and set | Rule |
|---|---|
| **positive** | whole interval above 0 |
| **negative** | whole interval below the lowest of 1c, size and label (about -0.0002) |
| **small** | whole interval within half the smallest value of a rival with a turning (0.0019 to 0.0028). Added to positive or negative where both hold: "positive, small" |
| **undecided** | all else |

- **Main line, one only (C1).** Sign and size are judged apart. Main sign: positive (negative) if all six words begin with positive (negative). Main size: 'small' is added if all six carry 'small'. All six 'small' without a common sign: 'small'. Else undecided. The six are printed one by one in any case. The three sizes share their windows, so this is two independent sets, not six tests.
- **Start line, a check on the measurement.** The value at lag 1 (age 0.048) over the trace at birth, against v sigma t³/18 (v = viscous fading). *Missed:* off by more than 3 standard errors plus half the known value. Half, because averages of three swirls at birth enter at S t⁴ and I can't bound them, and the first step of the paths adds about 0.06 to 0.11 of the value. Lag 1 only, because in my own boxes corrections already take 16 to 39% at lag 2. *Met:* not missed, and above 3 standard errors. *Else:* not resolved.
- **A missed start accuses the measurement, not a theory:** its word is printed but marked "measurement in doubt", and the main word then enters no row of section 5.
- **(C2)** At lag 1 the standard error with the nudge's part taken out must be smaller than with it left in, in each of the six. If not: 'wrong sign or wrong nudges, no word', and no main word. Both errors are printed.
- **(C3)** If the start is missed in one or more of the six, the main word enters no row of section 5. If none is missed but not all six are met, the main word is marked 'start not resolved'; then 'negative' and 'small' enter no row, and 'positive' enters with the mark. The ruling on order S t³ stands, so the start line stays.
- "Hangs on it" is printed if taking out the nudge's part turns positive into negative or back.

## 5. What a word would and wouldn't mean (C4: the judge's sentences)
All with: "in this box, round flow at birth, S = 0.5, ages to 0.48, two low speeds, two independent sets".
- **Positive:** "The first-order answer of single swirls is turned the way the flow turns, over the ages measured together. This agrees in sign with the exact start and with core 2. It shows neither the cause nor at which ages the turning arises."
- **Positive, small:** the same, plus "and it is less than half of what core 2 gives in either form."
- **Negative:** "The turning is against the flow's, though the start is met. Core 2 is refuted as the leading part at these ages, unless the measurement has a fault that grows with age."
- **Negative, small:** "A small turning against the flow's; core 2 fails in sign and size", with the same reservation.
- **Small:** "No turning as large as half of core 2's or fresh-p's. Zero isn't shown, and 1c isn't supported", with the same reservation.
- **Undecided:** the six words, one by one, and "no joint reading; this is no evidence for zero".
- **Start met in all six:** "At age 0.048 the box agrees with the exact start within the line (half its value plus three errors)."
- **Not allowed:** "derived", "predicted" or "blind" for the positive sign; that core 2 is right; 2a against 2c; that 1c's stress or transfer is wrong; six independent tests; any use of c in an equation.

That 1c without cap, 'size' and 'label' are incomplete is known on paper and isn't a finding of this reading. A positive sign at early ages was expected from paper and from my Gaussian boxes; it isn't a blind success. Blind are c in developed flow and all ages after 0.19.

## 6. Expected error bar, without the turning values
One window's area scatters by 0.0023 to 0.0039 in my own Gaussian boxes with the nudge's part out, 0.0036 to 0.0051 with it in (`scatter_box.log`, 144 draws). The box's xy part scattered more than mine, so I use 1.5 times that. **Expected 95% half width of c: 0.001 to 0.002**, widening included. The rivals with a turning give 0.004 to 0.011.

With that noise, 60 made-up readings each (`rates.log`): both forms of core 2 give the main word "positive" every time. A true zero, or the exact start followed by nothing, never does: it gives "undecided" in 42 and 52 of 60, else "small". So "small" is hard to win. 3 to 6% of the intervals miss the truth.

## 7. Checks
| Check | Result |
|---|---|
| nudges remade from their seeds against the stored `specd` (all of A, 7 of C) | 2e-7; a wrong window number is off by more than 1 (`check_remake.log`) |
| turning column of each single nudge against exact linear motion, both signs, three sizes | slope 1.0000 to 1.0002, miss below 0.1% (`compare.log`). This fixes sign and size |
| **shear and carrying together, known answer:** a uniform flow of about 3 swirl speeds added; it can't change anything along the paths, swirls on swirls included | first run: **missed** in the smallest size (0.0007, line 0.0003). At half the step 0.0001, passed: a step error, falling 6 to 8 times (`compare2.log`) |
| **shear and carrying by swirls, known nonzero answer:** Gaussian box against the exact start | see below |
| Gaussian start: direction of the nudge's answer = that of the two-time average | equal within 0.0003 (`compare.log`). It doesn't clear the measurement: a fault shared by field and nudge passes unseen |
| paired, 4 Gaussian fields, N 96, set A's step: half step, half S, N 128 | change of the area at most 0.00028, 0.00047, 0.00007 in the three sizes; these widen the intervals (`widen.json`) |
| the reader on ten made-up cases, wrong ones included ("exchanged" added for C2) | nine pass, **one fails** (`check_turning.log`): the start followed by nothing says "positive" in one size of six. The truth there is a tiny positive (0.0007) and lies in the interval; hence `rates.py` |

**What was covered before.** `check_srun.py linear` met the turning of exact linear motion in two of the three sizes, at S = 0.8. There the paths stood still and swirls didn't act on swirls, so it says nothing on carrying.

**The start in my own boxes, failures included.** (1) The first comparison missed in five of six lines: the values lay 15 to 35% below v sigma t³/18 over lags 1 and 2. (2) Without viscosity and at smaller ages it still missed in two sizes, with a bad fit. (3) Cause named beforehand: the paths' first step is a plain Euler step, a share h²/t² of the start. At half the step the first age fell as said; one of those three lines failed at its edge (-0.300 +- 0.081, asked above -0.30). Taken to step 0 and age 0, value over exact start = **0.97 +- 0.07, 1.01 +- 0.04, 0.94 +- 0.03**, by the line fixed before that run (`compare3.log`). So reading and paper agree at the start, in programs that share nothing with the paper's. This took three tries, each with its line written before its run.

**Changes to the reader before this version**, all made on made-up data: a missed start marks the word instead of hiding it; "small" was added beside a sign; the start is read at lag 1, not over lags 1 and 2.

**What I have seen.** My own Gaussian boxes show a positive turning up to age 0.19, below form 2a's (at age 0.19 it is 0.55, 0.41 and 0.28 of v sigma t³/18). They aren't the closed data and aren't developed turbulence, but they are a hint of what the box may show. I printed nothing of them beyond that age.

## 8. How it is run
Once, by me, after the judge's go and the coordinator's word: `GO=<gate file> python turning.py ../memory-sheared rivals.json widen.json reading.json`. Without the judge's report as `GO` it refuses the true sets, and it refuses if the output exists. **(C6)** `turning.py` carries C1 to C3. All cases of `check_turning.py` are run again and pushed before the reading; "late0" may fail as declared. The reading is run once, from a pushed commit named in its log, with this report as the gate file. All it prints is pushed, whatever the words are. No sum over sizes is formed; no energy, -uv or stress ratio; no trio reading.

## 9. What stays open
(a) The tail beyond age 0.48. (b) Two low speeds; these sizes feel viscosity. (c) 16 to 20 groups make the intervals somewhat too narrow. (d) Second order in S cancels in odd; third order is covered by the half-S check only. (e) A loss that grows with age and hits nudge and two-time average alike would pass every check but "carry" and "start". (f) That the paired checks use Gaussian fields, not developed ones. (g) I have not derived order S t³ myself; my boxes meet it at the start. (h) A true c between about 0.001 and 0.003 mostly ends as undecided. (i) The start line can't see a loss below about half, nor one that grows with age.
