# The turning part of a swirl's answer under weak shear: plan (Ysolde, 27 December 2026)
**State:** for the judge. **Nobody has opened, printed or plotted the fourth column of `Gp`, `Gm`, `G0`.** I haven't loaded those arrays at all. From the stored sets I used `name`, `spec`, `specd`.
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

| Set, waves | 1c | size | label, fresh as coded | fresh-p | core 2, bounded (2c) | core 2 (2a) | start, sum of lags 1 and 2 |
|---|---|---|---|---|---|---|---|
| A, 2.5 to 5 | -0.0001 | -0.0002 | -0.0002 | -0.0037 | +0.0056 | +0.0072 | 3.3e-04 |
| A, 5 to 8 | -0.0001 | -0.0002 | -0.0002 | -0.0047 | +0.0065 | +0.0091 | 5.1e-04 |
| A, 8 to 12.7 | -0.0001 | -0.0001 | -0.0001 | -0.0048 | +0.0063 | +0.0092 | 6.5e-04 |
| C, 2.5 to 5 | -0.0001 | -0.0002 | -0.0002 | -0.0041 | +0.0062 | +0.0081 | 4.0e-04 |
| C, 5 to 8 | -0.0001 | -0.0002 | -0.0002 | -0.0054 | +0.0073 | +0.0106 | 6.4e-04 |
| C, 8 to 12.7 | -0.0000 | -0.0001 | -0.0001 | -0.0057 | +0.0071 | +0.0111 | 8.7e-04 |

The start is given before viscous fading (v), at the box's own clock 1.

- **1c, size, label** come from the judged programs' files, not from Ottilia's table. What they give isn't quite zero because S is finite.
- **"Fresh" needs a correction.** As coded in `sheory.fresh` it gives zero. But that answer sticks out along its own moved wave, which no flow without divergence can do. Kept perpendicular, the same words give the negative number (`check_fresh.log`). So "fresh" as the box defines it gives zero (the judge says the same) and joins the three zero ways. The perpendicular version is a rival of its own, called fresh-p here. In xy the slip is 0.002, away from 1c; no judged word changes.
- **Core 2** (the shear's pressure at scattered waves), forms 2a and 2c. For this reading they need only the judged unsheared rate: turning = g int X / 3 with X = int h0; 2c has 1 - exp(-2X) for 2X. 2c's shape is a choice. Core 1 gives zero.
- **The exact start:** (y - x) / trace at birth = sigma t³ / 18, with sigma from the spectrum before the shear. It is tiny: 4e-5 to 9e-5 at the first lag. Linear motion alone leaves about -0.038 S² t³ in the same half difference (the judge's number), at S = 0.5 some 2% of the start, far inside the line below.

## 4. Lines, fixed now
Intervals: 95%, groups of three successive windows of a chain, 4000 resamples, then moved outward by the largest mean change among my paired checks. That is the judged reading's way.

| Word, for each size and set | Rule |
|---|---|
| **positive** | whole interval above 0 |
| **negative** | whole interval below the lowest of 1c, size and label (about -0.0002) |
| **small** | whole interval within half the smallest value of a rival with a turning (0.0019 to 0.0028). Added to positive or negative where both hold: "positive, small" |
| **undecided** | all else |

- **Main line, one only:** all three sizes in both sets say the same word. Otherwise the main word is "undecided" and the six are printed one by one. The three sizes share their windows, so this is two independent sets, not six tests.
- **Start line, a check on the measurement.** The sum over lags 1 and 2 (ages 0.048 and 0.096) over the trace at birth, against v sigma t³/18 (v = viscous fading). *Missed:* off by more than 3 standard errors plus half the known value. Half, because averages of three swirls at birth enter at S t⁴ and I can't bound them well. *Met:* not missed, and above 3 standard errors. *Else:* not resolved.
- **A missed start accuses the measurement, not a theory:** its word is printed but marked "measurement in doubt", and the main word then enters no row of section 5. It could accuse the paper only if the ruling on order S t³ fell; then the start line is dropped before the reading and the words stand alone.
- "Hangs on it" is printed if taking out the nudge's part turns positive into negative or back.

## 5. What a word would and wouldn't mean
| Main word | Says | Doesn't say |
|---|---|---|
| positive | in this box the answer is turned the way the flow turns; 1c without cap, size and label are incomplete for a single swirl's answer at first order; fresh-p has the wrong sign | that core 2 is right or the cause; that 1c's transfer or stress is wrong, or by how much; which of 2a and 2c |
| negative | the same three are incomplete; core 2 is refuted as the leading part at these ages | that fresh-p is right |
| "positive, small" | a turning is there, no larger than its exact start alone could leave; nothing is shown for later ages | any support for core 2 |
| small | no turning as large as half of what any rival with one asks; core 2 and fresh-p fail in size here | that it is zero, or that 1c is right |
| undecided | the six words, one by one | any joint reading |

The sizes of 2a and 2c are printed beside c without a word. For all outcomes: round flow at birth, S = 0.5, ages to 0.48, two low speeds, one box. Nothing on trios, stress, lasting shear or walls.

## 6. Expected error bar, without the turning values
SCATTER

## 7. Checks
CHECKS

## 8. How it is run
Once, by me, after the judge's go and the coordinator's word: `GO=<gate file> python turning.py ../memory-sheared rivals.json widen.json reading.json`. Without `GO` it refuses the true sets. All it prints is pushed, whatever the words are. No sum over sizes is formed; no energy, -uv or stress ratio; no trio reading.

## 9. What stays open
(a) The tail beyond age 0.48. (b) Two low speeds; these sizes feel viscosity. (c) 16 to 20 groups make the intervals somewhat too narrow. (d) Second order in S cancels in odd; third order is covered by the half-S check only. (e) A loss that grows with age and hits nudge and two-time average alike would pass every check but "carry" and "start". (f) That the paired checks use Gaussian fields, not developed ones. (g) I have not derived order S t³ myself; my boxes test it.
