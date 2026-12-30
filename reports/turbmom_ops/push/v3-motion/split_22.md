# Which half of version 2.2's step is at fault? A split with the draws' own memories (Ealhswith, version 3, 30 December 2026)
**Status:** lines, second writing after Torfrida's look for faults; for a judge; no production run made. Asked by Ada (05:01 UTC). **Diagnosis on a SEEN flow:** no evidence for or against any form, and no number from here may enter, choose or adjust one. *Seen by me:* the carrying exam in full, flow C's scores, `why_low.md`. Of the memories by size: nothing.

## 1. The question
The form has two halves. **(i)** The *memory equation* gives g(k;t,r). **(ii)** The *step from memories to exchange* takes g and the energies U and gives the exchange:

    X_k = sum b(k,m,q) int_0^t dr [ Ga_k C_q C_m - Ga_m C_q C_k ],     C_k(t,r) = Gc_k(t,r) U_k(r)

two averages C and one answer Ga in each term. *The form's own rule is Ga = Gc = g.* In real turbulence they differ: answers are near the theory, averages are shorter (`push/memory-measured`, judged). So "the draws' memory" has two meanings, and I can only measure Gc. **D decides** (measured averages, the form's answers, which are near what was measured there); C, which shortens the answers too, is printed beside.
**What was corrected before this:** what falls short in the form isn't what the carriers give, but what *arrives* in 1.5 <= k <= 10 (`exam_22_result.md`, end). So the split reads the flux through a wave number.

## 2. What is compared
| | energies U(k,r) | averages Gc | answers Ga |
|---|---|---|---|
| A | form | form | form |
| **B** | draws | form | form |
| **C** | draws | **draws** | **draws'** averages |
| **D** | draws | **draws** | form |
| T, truth | the runs' own energy balance: -dE(below k0)/dt less viscous loss | | |

**Stage 1, no carriers (Ada's order: the simplest place where the form fails).** Flux up through k = 4 at t = 1.2 gives the headline; through 2.5 and 6, and at t = .8, beside, to see by size whether energy is moved on too fast. (The form's energy is 10% low there at 1.2.)
**Stage 2, carriers of V = 1 less none,** same small swirls: flux through k = 1.5 is the headline, 2.5 and 4 beside. Read only after stage 1's word is pushed.

## 3. Runs
Flow D (version 10's program at 645b27782, box 12 pi, 256³, step .02), V = 0 and 1, **seeds 50001 and 50002**, not used before. `split_22/measure.py`: at r = 0, .1, .. 1.1 particles start on a grid of 128³, follow the flow, and the velocity they carry at t = .2, .8, 1.2 is set wave by wave beside the field at r. That is the theory's average: named at the earlier time, read at the later. Waves to 10.6; beyond the last bin (.9 of that) the memory is continued with viscosity alone.
**Cost:** guessed 35 core minutes a run, 4 runs, 2.5 core hours; ceiling 4. Time of the first run is looked at; over an hour: stop and ask.
`split_22/exchange.cpp`, `split_22/split.py`: the formula and the reading.

## 4. Known answers (trial seed 99001 in a small box; made-up files)
| Check | Result |
|---|---|
| A uniform ride of 2 changes the measured memory | by 6e-4 at most |
| Particle grid 1 against 2 points | 4e-4 |
| The measured memory from r = 0 to t, all sizes, against version 10's own particles in the same draw (another program, 20 000 random particles) | agree to .15% of the energy; those particles' own noise is .24% (seed 99001, box 6 pi, t = .8) |
| Formula against the form's own program, same g | 2e-13 |
| Energy sum over all sizes | 1e-14 of the absolute sum |
| The form's own run, cut into the box's bins, read back and put through B, C, D | stage 1: within .9% at 1.2 at all three borders, 1.4% at .2 through k = 6; stage 2: within 1.6% at 1.2 through 1.5 and 2.5, 3.5% at most through 4 (`split_test.out`) |

## 5. Lines
d = flux of A, B, C, D over T, less 1; mean of the two seeds.
**Early check:** at t = .2, no carriers, through k = 4, B within 5% of T. The formula is exact as t goes to 0; its own error there should be about 2% (flow C's energies, by hand). It tests U, T and the program, not the measured memory. Missed: no word at all.
| B | D | Word | What it changes |
|---|---|---|---|
| any | any, and half the seeds' difference over 5% in B or D | NO WORD | nothing; more seeds need a new plan |
| within 5% | within 5% | **No fault seen at this time** | the fault acts earlier, or not here; t = .8 is looked at |
| over 10% off | within 5% | **The averages g U are at fault** | either the memory equation or the rule C = G R: *not told*. Next: measure the answers Ga |
| within 5% | over 10% off | **The step (or the answers) is at fault,** hidden in the form by its own averages | the repair starts at what a trio does together |
| over 10% off | over 10% off | **The step (or the answers) is at fault** | the same |
| else | | **NOT DECIDED** | sizes and sides are said |

*A,* the form with its own energies, is printed and enters no word: its flux can be right by chance because its energies are wrong. *By size:* B, C, D at the three borders with their signs. *One fault or two?* Only if both stages' headlines are the same decisive word, with D on the same side: "may be one fault". Never "is one".
**May not be said:** that a half is right because the other is wrong; that the memory equation is at fault (this test can't tell it from C = G R); anything on shear, on strong carrying or on another flow; anything about the size of a repair.

## 6. What I expect, so that it can break
Averages shorter than g make every term smaller. By Torfrida's trial with the form's own numbers, squaring the averages alone lowers the flux at t = 1.2 by about 30%. Without carriers the form hands down too much, so I expect B too high and D lower. *Ada expects the step:* shorter memories weaken what is too weak already.
Oddny (version 9) tests the same at first order by formula. We share no numbers before both have pushed.

## 7. Choices, none forced
Flux as quantity, its borders, and which one is the headline; D as the deciding version; V = 1; t = 1.2; two seeds; bins one box wave wide up to 4, wider above; a smooth hump for the carriers, one memory for all of them; starts every .1; the continuation beyond k = 9.6; 5 and 10%; the form at dk .05 and step .025. **Not covered:** the box; two seeds are few, and their difference is a rough error; particle interpolation above k = 7 (a few per cent there by hand, little in these fluxes).
