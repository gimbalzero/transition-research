# How does a mean shear change the memory of swirls? Plan (Clothilde, 2026-12-26)
**Runs:** the exact equations in Dashiell's steady stirred box, with a weak uniform shear switched on at the moment of the nudge. **Decides:** whether the shear changes the *forgetting* of swirls, or acts only through linear motion, and whether form 1c gives that change. **First read** [symmetry.md](symmetry.md) (half a page: what symmetry allows, the three ways, the rivals).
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
        chi = (c fluid - c size) / (c 1c - c size)        0: linear motion alone      1: form 1c's change of forgetting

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

T = 0.48, step 0.008 (C 0.006), 10 lags, the plane of the shear goes round xy, yz, zx. **Order: A, C, B.** B is cut at the last window that ends by 05:30 UTC on 27 December, whatever it holds; nothing is added. No set is opened before all sets have ended.
Number of windows from the pilot's scatter alone (4 windows, other seeds; averages neither printed nor looked at; `pilot_scatter.log`): expected 95% half widths of chi 0.1 to 0.25 for singles, 0.2 for M, 0.3 for E, 1 for L. So **L carries no word.** Class S is left out: its two theories are close and it is all viscosity.

## 5. Marks
95% intervals by resampling groups of three successive windows, 4000 times. Words for singles of three sizes and for trios M and E, on the tensor reading, at the matched clock.

| Question | Word | Rule |
|---|---|---|
| Does the shear change the forgetting? | **yes, 1c's way** | whole interval of chi above 0 and above the value of "label" |
| | **yes, the other way** | whole interval below both |
| | **not seen** | all else |
| Is the change form 1c's? | **about right** | whole interval within 0.5 to 1.5 |
| | **wrong** | wholly outside 0.5 to 1.5 |
| | **undecided** | all else |

- **Singles have a word** only if all three sizes give it in A and C gives the same. Otherwise size by size, set by set. **Trios:** M and E are told apart, one speed only.
- If the clock can't be matched within 0.7 to 1.4 (45% at most), no word. If the word without matching differs, both are printed and the word is marked "hangs on the clock".
- **Mean length** ("longer or shorter", second order, A only): at S = 0.5, *shorter* or *longer* if the interval leaves out 0, else *no change seen*, always with the interval in per cent. It isn't set against a theory's word: my 1c is complete only at first order.
- The direction reading is printed without a word: the theories agree on it within 10%, so it checks the measurement. If singles of any size lie more than 25% off *both* theories there, their tensor words are marked "measurement in doubt".

**Why 0.5 to 1.5.** Half of 1c's change of forgetting is the least that would make "1c has the right mechanism" a useful sentence; the pilot shows nothing finer is reachable for trios. Chosen before any average.

## 6. What each outcome would mean
| Outcome | Reading |
|---|---|
| yes 1c's way, about right (singles and trios) | shear isn't what fails in 1c's memory during a swirl's life. Look at the source, the lopsided start, the cap |
| yes 1c's way, but wrong, chi below 0.5 | partners' lopsidedness makes swirls forget less than 1c says; chi above 1.5: more |
| not seen, and wrong | shear acts through linear motion alone, as far as this box tells: 1c's directional forgetting is not in the fluid |
| yes, the other way | 1c has the sign wrong |
| singles right, trios wrong | the product of three memories breaks under shear |
| singles wrong, trios right | errors cancel |
| else | told line by line, no joint reading |

"Wrong" refutes 1c's way of carrying shear in the memory **in this box**, not 1c elsewhere. "Right" doesn't clear 1c.

## 7. Never formed, printed or stored
Energy, -uv, -uv/k or any stress ratio of the sheared flow. Stored of the sheared runs: answers to nudges, and two-time averages of single swirls as trace and direction only, never their xy part. The trio reading's tensor part is the answer to one signed nudge of one class; no sum over ages, classes and sizes that would give the exchange of uv is formed. The spectrum is taken at the start of windows, before the shear.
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
| analysis on 48 made-up windows with known chi and clock: all six readings found | pass (`check_sanalyse.log`) |
| **paired, same start and nudges, no kicks, 4 fields:** step halved, S halved, N 96 against 128 | running while the judge reads; `check_vary.log` before the start |

**Limits for the paired checks:** the mean change of the tensor c is at most 0.15 of the gap for singles. For trios, at most 0.30, or less than twice its own error. If one fails, that size or class gives no word.
**In production:** dissipation / stirring within 10% of 1 over a set, else no word from it; all values finite; k_max eta at least 1.4.

## 9. What stays open
(a) Lopsidedness at birth: the second half of the coordinator's question. (b) One or two low speeds; these sizes feel viscosity, which is exact on both sides. (c) A trio's answer is one leg's answer times two-time averages of the other two; the theories take them as equal. (d) Turning and strain can't be separated at second order. (e) A slow tail beyond T.
