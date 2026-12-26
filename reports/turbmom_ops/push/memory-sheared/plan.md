# How does a mean shear change the memory of swirls? Plan (Clothilde, 2026-12-26; frozen with conditions, `judge/memory_under_shear_measured_gate.md`; C1 to C8 are in the text)
**Runs:** the exact equations in Dashiell's steady stirred box, with a weak uniform shear switched on at the moment of the nudge. **Decides:** whether the answers of swirls and trios change under shear as form 1c says, or as 1c does with its partners kept round. **First read** [symmetry.md](symmetry.md) (half a page: what symmetry allows, the three ways, the rivals).
**Can't say:** anything on strong shear, on flow that was already lopsided when the swirl was born, on walls, on high speed, or how to repair 1c. No measured number enters, chooses or adjusts an equation.

## 1. Known from our own work and from print
- No first-order change of a rate that is one number per size (`judge/memory_under_shear_derivation.md`). So directions decide. 1c starts right at age zero (`judge/lopsided_memory_derivation.md`).
- Dashiell measures the same memory without shear (`push/memory-measured/`, other branch). I have read the plan and programs, no set and no reading of it.
- Searched in `reports/turbmom_results/`, `turbmom_derivations.md` and `discriminator/assumptions.md` for "nudge", "tangent", "linearised response", "sheared box", "response under shear": no earlier measurement of this kind. No search in print was made; nothing here is called new.
- The push page allows no exact sheared run besides one box. This one was ordered later by the coordinator, with its own limits (section 7).

## 2. What is measured
Same field at birth, same nudges, same kicks at +S and -S (S = 0.5; the energy turnover rate is about 0.5, so S k/eps is about 1 and S T = 0.24). Coordinates move with the shear, so nothing is remeshed. Nudges obey the linearised equations.
- **Single swirls:** a random round nudge, read along the nudged fluid particles, in Dashiell's order of times.
- **Trios:** Dashiell's signed nudges, classes L, M, E (partner much larger, between, like-sized). The sign is tied to the label, and labels move with the shear.
- **Tensor reading:** the part xy + yx of the answer; **direction reading:** its energy weighted by 2 n_x n_y. First order = half the difference of +S and -S, divided by S.

        c = area under the first-order tensor answer / area under the unsheared answer
        chi = (c fluid - c size) / (c 1c - c size)

0: form 1c with its partners kept round ('size'); 1: form 1c. Neither end is exact at order S t³, and 0 is not the only way to have linear motion alone. A third way, 'fresh', also with round partners, lets each piece the shear makes forget from its own birth: G1(t) = int ds G0(t-s) L(s) G0(s), viscosity exact. Its chi, at the matched clock, is printed for the three sizes of singles (about -0.26 on the made-up spectrum).

Areas run to the lag where the theory's unsheared curve is at 5%, or to T. An area over ages is what the exchange itself uses.

## 3. The theories' side
`sheory.py`, `partners.py`: every wave of the box has its own 3 x 3 answer; only the start is taken as round, with the box's own mean unsheared spectrum.
- **size:** exact linear motion on all legs, unsheared rate at the present size, same in all directions. **label:** the rate of the size at birth.
- **1c** without its cap (on a round start, weak shear; the cap isn't tested): equations (1) to (5) of `push/memory-derived/second_code.md`. The partners' averages change by linear motion **and by 1c's own exchange**, first order in S.
- **Matched clock.** If the fluid forgets faster or slower than Kaneda's theory *without* shear, that alone would shift chi. So both theories are also computed with all forgetting faster or slower (clock 0.7, 1, 1.4) and read where their unsheared area equals the fluid's. This is a comparison at equal unsheared memory, not a repair of 1c. It matters: on made-up windows with true chi 0.6 and clock 1.2, chi without matching came out 0.82 to 0.87 (`check_sanalyse.log`).
- Made-up spectrum, age step 0.024: c of the tensor reading per unit S

| | L | M | E | 2.5 to 5 | 5 to 8 | 8 to 12.7 |
|---|---|---|---|---|---|---|
| size | -0.0145 | -0.0038 | +0.0016 | -0.0333 | -0.0312 | -0.0305 |
| 1c | -0.0039 | +0.0033 | +0.0065 | -0.0237 | -0.0187 | -0.0179 |

 Halving the age step moved 1c by 4 to 9% of the gap, "size" by 1% or less. The final numbers use the finer step.

## 4. Runs (4 cores, one chain each; stirring, spin-up 12 and seeds as Dashiell's, other seed numbers)
| Set | N, viscosity | Nudges | Runs in a window | Windows | For | Hours |
|---|---|---|---|---|---|---|
| **A** | 96, 0.0169 | L, M, E, single | +S, -S, 0 | 60 | singles; mean length | about 2.5 |
| **B** | 96, 0.0169 | E three times, M twice, L once, own signs each | +S, -S | 320 | trios | about 9 |
| **C** | 128, 0.0118 | single | +S, -S | 40 | singles at a second speed | about 2 |

T = 0.48, step 0.008 (C 0.006), 10 lags, the plane of the shear goes round xy, yz, zx. **Order: A, C, B.** No window of B starts after 05:00 UTC on 27 December, whatever B holds; nothing is added. No set is opened before all sets have ended.
Commands, one line per chain (`chain.sh`, started by `launch.sh`), k = 1 to 4; no seed is used in two sets, in the pilot (901 to 904) or in the paired checks (901 to 904 with their own stream):

    A   srun.py  96 0.0169 0.5 (110+k) 15 0.48 0.008 10 DIR/A A 12
    C   srun.py 128 0.0118 0.5 (130+k) 10 0.48 0.006 10 DIR/C C 12
    B   srun.py  96 0.0169 0.5 (120+k) 80 0.48 0.008 10 DIR/B B 12

Theory: `predict.py` with ways 1cX, size, label, fresh, at clocks 0.7, 1.0, 1.4, age step 0.024, past 0.24, directions 10, once for each set with that set's own spectrum (`theory.sh`). The same at age step 0.048; the change from it is printed in units of the gap. For C the theory's sums take waves up to 32 (the fluid has them up to 42.7); what the waves above 32 do is shown on A by leaving out those above 24.
Words on singles come from A and C, each alone; words on M and E come from B alone. A's trios are printed without a word.
Number of windows from the pilot's scatter alone (4 windows, other seeds; averages neither printed nor looked at; `pilot_scatter.log`): expected 95% half widths of chi 0.1 to 0.25 for singles, 0.2 for M, 0.3 for E, 1 for L. So **L carries no word.** Class S is left out: its two theories are close and it is all viscosity.

## 5. Marks
95% intervals by resampling groups of three successive windows, 4000 times. Words for singles of three sizes and for trios M and E, on the tensor reading, at the matched clock.

| Question | Word | Rule |
|---|---|---|
| Which side of the ways with round partners? | **yes, 1c's way** | whole interval of chi above 0 and above "label" |
| | **yes, the other way** | whole interval below 0, below "label" and below "fresh" |
| | **below 1c's way, cause open** | below 0 and "label" but not below "fresh". For trios "fresh" isn't computed, so this is the lowest word there |
| | **not seen** | all else |
| Is the change form 1c's? | **about right** | whole interval within 0.5 to 1.5 |
| | **wrong** | wholly outside 0.5 to 1.5 |
| | **undecided** | all else |

- **Before a word is given,** both ends of the interval of chi are moved outward by the largest mean change among the three paired checks, and by the theory's change from the next coarser age step.
- **Clock:** it counts as matched if its whole 95% interval lies within a factor 1.45 of 1, else no word. A word that differs without matching "hangs on the clock" and enters no row of section 6.
- **Shape control:** both theories' c are also formed with the fluid's own unsheared curve as weight, c' = sum of w(t) B_fluid(t) r(t) / sum of w(t) B_fluid(t), where r = the theory's first-order tensor answer / its unsheared answer, at the matched clock. If the word from c' differs, both are printed and the word is marked "hangs on the shape" and enters no row of section 6.
- **Joint words:** singles, if all three sizes give the same in A and in C; trios, if M and E give the same. Otherwise line by line.
- A word won by less than 0.05 in chi is called weak.
- **Mean length** ("longer or shorter", second order, the three sizes of singles in A only): at S = 0.5, *shorter* or *longer* if the interval leaves out 0, else *no change seen*, always with the interval in per cent. It isn't set against a theory's word: my 1c is complete only at first order.
- The direction reading is printed without a word: the theories agree on it within 10%, so it checks the measurement. If the measured mean of a size of singles lies more than 25% off *both* theories there, at the matched clock, its tensor word is marked "measurement in doubt" and enters no row.

**Why 0.5 to 1.5.** Half of 1c's change of forgetting is the least that would make "1c has the right mechanism" a useful sentence; the pilot shows nothing finer is reachable for trios. Chosen before any average.

## 6. What each outcome would mean
| Outcome | Reading |
|---|---|
| Yes 1c's way, about right (singles in A and C, and both M and E) | in this box the change of the answers under shear is within half of what 1c gives, once the unsheared clock is matched. No cause is shown |
| Yes 1c's way, but wrong | the change has 1c's sign, but is less than half (or more than one and a half times) of 1c's. Cause open |
| Not seen, and wrong | the change is less than half of 1c's, and none is shown. That there is none isn't shown |
| Yes, the other way | the change is opposite to 1c's, beyond both ways with round partners |
| Singles right, both M and E wrong | 1c's trio answers fail under shear where its single answers don't. Whether the product fails, or answers and two-time averages differ, stays open |
| Singles wrong, both M and E right | told as it is; errors may cancel |
| All else, M and E differing included | line by line, no joint reading |

"Wrong" refutes, in this box, how large 1c's change of the answers under shear is, at a matched clock. "Right" doesn't clear 1c.

## 7. Never formed, printed or stored
Energy, -uv, -uv/k or any stress ratio of the sheared flow. Stored of the sheared runs: answers to nudges, and two-time averages of single swirls as trace and direction only, never their xy part. The trio reading's tensor part is the answer to one signed nudge of one class; c is a sum over ages for one class and one band. Sums over classes or bands are never formed, printed or stored, for the fluid or for a theory. The theory's lopsided averages (al, be) are the theory's own stress: they stay in memory, are never printed or stored, and `partners.py` is not run by itself. The spectrum is taken at the start of windows, before the shear.
My unsheared curves answer Dashiell's question too. They are read only after his words are committed.

## 8. Checks
| Check | Result |
|---|---|
| exact linear motion against an independent solver, 3 planes, base and nudge | 7e-8 (limit 1e-6) |
| shear off = Dashiell's step, bit for bit; tangent against differences; order 3; energy trio by trio at a sheared moment; mirror image of +S and -S | pass (`check_sbox.log`) |
| **every reading at S t = 0.16 and 0.32 against exact linear motion**, exchange switched off | 0 of 36 beyond 3 sd (`check_srun_linear.log`) |
| particle answer in shear against twins 3.5e-3; resume bit for bit; compiled splines against scipy's | pass |
| theory without shear against Dashiell's own program, singles and trios | 1e-5 (`check_sheory.log`) |
| 1c's exchange: gain and loss against Dashiell's 5e-4; energy with lopsided averages in shear 4e-11 | pass (`check_partners.log`) |
| analysis on made-up windows with a known answer: a mixture, 1c itself, "fresh" | pass (`check_sanalyse.log`) |
| **paired, same start and nudges, no kicks, 4 fields:** step halved, S halved, N 96 against 128 | all pass; largest mean change 0.055 of the gap for singles, 0.185 for M, 0.035 for E; L not resolved in S (`check_vary.log`) |

**Limits for the paired checks** (`check_vary.py compare`, log committed before the start): the mean change of the tensor c is at most 0.15 of the gap for singles. For trios, at most 0.30, or less than twice its own error. If one fails, that size or class gives no word. The error is the standard deviation over the 4 fields divided by 2. If twice the error of a trio's check is above 0.30 of the gap, that check is "not resolved", and the class's word carries that mark and enters no row of section 6.
**In production:** dissipation / stirring within 10% of 1 over a set, all values finite and k_max eta at least 1.4, else no word from it.

## 9. What stays open
(a) Lopsidedness at birth: the second half of the coordinator's question. (b) One or two low speeds; these sizes feel viscosity, which is exact on both sides. (c) A trio's answer is one leg's answer times two-time averages of the other two; the theories take them as equal. (d) Turning and strain can't be separated at second order. (e) A slow tail beyond T. (f) A trio's start in the fluid isn't Gaussian; the start ratio to the theory is printed. (g) Shear acting on the wave between two pushes is left out of both theories. (h) With 16 to 20 groups the intervals are somewhat too narrow; a word won by less than 0.05 in chi is called weak.

## Amendment 1 (26 December, 14:00 UTC, before any set was opened): trios are void, set B is stopped
**Fault:** found by Dashiell (`push/memory-measured/correction.md`, c395fab). A large swirl carries a trio's nudge to neighbouring waves, which have other random signs, so the signed reading loses it. It counts carrying as forgetting; the theories don't. Tried on my program (`check_carry.py`, line written first): like-sized trios get 0.31 of the length they should have; **single swirls along particles 1.00 and 1.00.**
**Where it slipped through:** the checks against exact linear motion had the carrying flow switched off, and the paired checks compare the reading with itself. The judge didn't see it either.
- Set B isn't run (`srun.py` refuses it). Trio curves of set A are void: no reading, no word. Of section 6 only what concerns single swirls can be reached; there is no joint line of singles and trios.
- Sets A and C, their readings, theories and marks stay as frozen. They are opened once both have ended.
- Trios come back only with a reading that passes `check_carry.py` for each class, and with an amendment a judge has ruled on. It must say whether A and C had been opened by then.

## Amendment 2 (26 December, 14:50 UTC, no set opened): the repaired trio reading missed its gate, set B stays out
Dashiell's repaired reading (moving frame, cd52fbd; passed there without shear, not judged) was taken over to shear in `strio.py`. Its gate `check_strio.py` had its lines pushed before the first run (dc41ca0), with "a class that misses one is dropped, not repaired". Two runs of 6 draws each (`check_strio.log`):
- **Lengths are right:** 0.986 to 1.006 of the theory's in a strong carrying flow, 0.999 to 1.002 in linear motion. The carrying fault is gone.
- **First-order readings miss in both runs, for L, M and E.** The tensor part is off by 0.003 to 0.005 in linear motion, where the answer is exact, at errors of 0.0014 to 0.010; the line was 0.0010. The gap to be measured is 0.005 to 0.007.
- Six draws were too few, and most misses are 1 to 2.5 standard errors; one (M, direction, linear) is 4. So this doesn't show that the reading is biased, nor that it is sound. By the line, all three classes are dropped.

No larger run follows on my own word. Reopening needs a judge on a new gate with its number of draws fixed beforehand (about 100), and an answer to a second trouble: Dashiell finds the fluid's two-time averages 1.3 to 2.2 times shorter-lived than the theory's, and two of a trio's three legs are such averages. The clock would then probably fall outside the frozen 0.7 to 1.4, and one clock for all legs would be wrong.
(I have read Dashiell's committed words on the unsheared box. They change nothing in the frozen readings of A and C.)
