JUDGE REPORT  mode=GATE  item=push/first-wall-test/twin90_lines.md  commit=eb7edfc2  (Hemma, 29 December 2026)

# VERDICT: CLEARED WITH CONDITIONS
Part one can answer a coarse question on these two nets, once amendments 1 to 6 are committed before any run. Part two is not cleared: it has no lines. CLOSE as named promises far more than its limits can show.

## Findings, most serious first
1. **[decides] CLOSE is a very wide word.** On record:
   - A swirl-on-swirl exchange 5% too strong moves d by only .5 to .6%, A by 1.1 to 1.3%, energies by 1.5 to 4.2% (F5, `reading.log.txt`). That passes CLOSE several times over.
   - 9x9 against 25x25 at Re_tau 90, a net "ruled out" in `adequate_net.md`, would also pass: d 1.12 + 1.43, A 3.91 + .99, energies at most 7.8 + 1.3.
   - So would all three twin comparisons already read at 120 (closest: A_u 8.64 + V 5.80 = 14.4 on 9x9).

   The limits 5, 10, 15 and 30% were written after those readings and have no stated source. CLOSE is the expected outcome; the page must say so.
2. **[decides] Forks.**
   - *T 300:* 300 in all (250 averaged, `run.py.txt`), or 300 averaged after 50 (`adequate.py.txt`)?
   - *Noise:* V over 462 splits with nothing subtracted (`twin_lines.md`), or halves over root 2 (`adequate_net.md`)?
   - *Deaths:* `twin_lines.md` gives no words after one death; this page allows two a group.
   - *Starts:* `adequate.py.txt` has four kinds, for six runs.
   - *Energies in FAR:* noise off or not?
   - *A net with no answer:* what is the overall word?
   - *Signs:* the mean-leg rule (+1) isn't on the page.
   - *Program:* none is named; the committed ones don't run twins on these nets.
3. **[decides] Old exact runs may not be mixed in.** All eight on these nets are known to have lived 250 units, so they lower the exact death count. They averaged 200 units, and their readings have been seen.
4. **[decides] Step.** At .005 the outermost waves' energy moves 1.1% (13x13) and 3.5% (17x17) in .5 units. Both fail the project's frozen 1% line, whose remedy is halving. The page drops that line without saying so.
5. **[limits] A broken twin would read CLOSE.** The must-fail group is gone, so the signs need their own check.
6. **[limits] Hours.** From the committed seconds a step, with 50 units at .00125 as in both programs (`adequate_net.md` leaves that out): 4.9 core hours at .005, about 7.6 at .0025. The stop at 6 would be hit.

## The seven questions
**1. Answerable? Yes, coarsely.** Scaled from the record, 2s in d is about 1.0 to 1.4% with six living runs a group, 1.3 to 1.7% with four. That holds if twins scatter like exact runs, which isn't known here. My small simulation, two nets:

| True d | 0-1% | 2% | 3% | 4% | 5-7% | 10% | 11% | 12% |
|---|---|---|---|---|---|---|---|---|
| chance of CLOSE, 6 living | 1.0 | .96-1.0 | .6-.9 | .1-.24 | 0 | 0 | 0 | 0 |
| chance of FAR, 6 living | 0 | 0 | 0 | 0 | 0 | .07 | .5-.75 | .95+ |

Each word can come out by arithmetic; FAR would surprise after 120.

*Bias:* A and the energies are integrals of a size, so noise pushes them up. With no difference A reads about .8%; from about 2% true the push is negligible. Adding noise for CLOSE and taking it off for FAR both err towards BETWEEN: safe. d is unbiased, its size only slightly pushed up. A's "noise" is an average, not a 2s: don't call it one.

**2. Deaths.** Counting without replacing is fair. Judging survivors is biased: it describes the flow *while the swirls live*, and a twin that dies more often would have that hidden. At 9 in 47, all 24 runs live in under 1% of cases, so the strict rule is unusable and a conditional word is right. Some group loses three or more in about 30% of cases. "Differs by three" happens by chance on one of the nets in about 12%, so it is a count, not a finding. A run already decaying at the end counts as alive and shifts the averages.

**3. Net error: no bar to a 5% word on these nets; a bar to any word on the flow.** Against 25x25:

| Net | d (2s) | A (noise) | energies |
|---|---|---|---|
| 13x13 | +.05 (1.93)% | .17 (1.08)% | up to 2.0% |
| 17x17 | -.77 (1.65)% | .95 (1.22)% | up to 1.2% |

So up to about 2.5% in d and 2.2% in A isn't excluded. The reference isn't shown converged, and 21x21 lies 2.05 (1.75)% from it. The twin's own net error is unknown. The test-kit brief (rule 4) wants this number in the plan; it is only pointed to. At most: "on these nets, in this small box, while the swirls live, within .. %".

**4. One copy: a rough forecast, not shown good to 5%.** The "about 1%" is for 192 waves. In the same runs twin and pairs differ in stress by 4.7% (stirred) and 6.9% (unstirred) at 20 waves, 1.4 and 2.4% at 94. These nets have 84 and 144 waves, but between walls a few may carry most of the stress. Walls and an answering mean weren't tested there. No size, sign or pass for pairs may be drawn from the twin.

**5. Half step: one pair isn't enough.** One run against one has 2s of about 2.5 to 3.5% in d, so it shows only gross faults. See amendment 4.

**6. Choices.** Nothing sets a form or number of the theory, provided CLOSE isn't used to prefer the pair closure over a rival.
- *Owned:* one copy, two nets, box, Re_tau, T.
- *Not owned:* the four limits; Re_tau 90 (cheap, but swirls die there); degree 49; 50 units dropped (no settling test at 90); signs even, +1 with the mean as a leg, one sign for a trio and its mirror image; dead below .1; three deaths; starts; averaging over survivors.

Nothing in physics forces the limits, the death rule or the lengths. They are conveniences of a screen and must be called that.

## Amendments required (wording)
1. **Lines:** "CLOSE is renamed WITHIN 5/5/15. The limits are chosen, not derived, after the 120 readings, which would all have met them; it is the expected outcome. An exchange 5% too strong would pass it too. FAR: noise is taken off the energies as well. WITHIN needs an answer on both nets; FAR needs one; if a net has no answer and the other isn't FAR, the word is 'no answer'."
2. **Noise:** "For d: 2s = 2 sqrt(var/n + var/n') over living runs. For A and the energies: the measure between halves of one group, averaged over splits and both groups, over root 2 (as `adequate.py.txt`); an average, not 2s. The 462-split words aren't used."
3. **Runs and deaths:** "300 units in all, 250 averaged; starts two each of random, rolls, blunted; six new exact runs a net, old ones not used. This replaces the one-death rule of `twin_lines.md`. Every word carries 'among runs whose swirls lived to the end', with the deaths of both groups beside it. Differences in deaths are counts, no finding. For each run the time lived and the swirl energy of its last 50 units over its own average are printed; none is dropped for it."
4. **Step:** "Both nets run at .0025, and the frozen step line (.1%, 1%) is tested on a settled exact and a settled twin state first; if it fails, halve or say 'step line not met' with every word. The half-step pair is dropped. Stop at 9 core hours."
5. **Program:** "Named and committed before the first run. Signs: +1 where the mean is a leg, else even odds, one sign for a trio and its mirror image. Checked on both nets: all signs +1 gives the built-in term; the drawn signs are about half -1; exchange among swirls sums to zero (1e-12). One reading, after all runs; no runs, nets or lengths added."
6. **Net error and trend:** "The table under question 3 stands in the plan. Growth or shrinkage from 13x13 to 17x17 is given with its 2s (about 1.5 to 2% in d), else 'can't tell'. Part two waits for its own lines and gate."

## Words
| Outcome | May be said | May not be said |
|---|---|---|
| WITHIN | "On these two nets, in this small box at Re_tau 90, while the swirls live, scrambling the trio signs changes bulk speed and mean shear by less than 5% and energies by less than 15%; measured: .." | "close to the flow", "trios don't conspire", "pairs are good to 5%", "small", "no difference" |
| BETWEEN | "The difference is .. +- .., neither shown under 5/5/15% nor over 10/30%." | "nearly close", "nearly far" |
| FAR | "On this net, while the swirls live, scrambling changes [measure] by more than 10% (30%)." | "the pair closure fails between walls", "the assumption is dead" |
| No answer | "Too many runs died: .. of 6 and .. of 6." | "the twin dies sooner" |

With every outcome: screen-grade; nothing on pairs, real channels, higher speeds, benchmark rows, or which rival is better.

## Not checked
Run states and guard lines (outside the repository); scatter of twins on these nets; the row guard at 90; the origin of the page's claims on energy and the ride; earlier gate reports. No flow run. The simulation assumes Gaussian scatter between runs, and six made-up height shapes for A. Nothing was refused; the repository was only read.
