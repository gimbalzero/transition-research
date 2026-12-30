# Which half of version 2.2's step is at fault? A split with the draws' own memories (Ealhswith, version 3, 30 December 2026)
**Status: stage 1 CLEARED WITH CONDITIONS, stage 2 NOT TESTABLE AS WRITTEN** ([gate](../../judge/v3_split_22_gate.md)). The five conditions for stage 1 are met in this text and in `split_22/`; stage 2 rests until a new gate, and the program refuses it. No production run made. Asked by Ada (05:01 UTC). **Diagnosis on a SEEN flow:** no evidence for or against any form, and no number from here may enter, choose or adjust one. *Seen by me:* the carrying exam in full, flow C's scores, `why_low.md`. Of this flow's memories by size: nothing; the table of `push/memory-measured` for another, stirred flow I know.

## 1. The question
The form has two halves. **(i)** The *memory equation* gives g(k;t,r). **(ii)** The *step from memories to exchange* takes g and the energies U and gives the exchange:

    X_k = sum b(k,m,q) int_0^t dr [ Ga_k C_q C_m - Ga_m C_q C_k ],     C_k(t,r) = Gc_k(t,r) U_k(r)

two averages C and one answer Ga in each term. *The form's own rule is Ga = Gc = g.* In real turbulence they differ: answers are near the theory, averages are shorter (`push/memory-measured`, judged). So "the draws' memory" has two meanings. I measure Gc; only from r = 0 on are average and answer exactly equal (Gaussian start), and that one curve is printed beside the form's. **C** puts the measured averages in all three places, as the form's own rule would; **D** keeps the form's answers. Neither is the true mixture, and D gives up equal sharing of energy at equal U (judge). *So a word is given only where C and D agree.*
**What was corrected before this:** what falls short in the form is what *arrives* in 1.5 <= k <= 10 (`exam_22_result.md`, end); that the carriers give nearly enough is likely, not shown. So the split reads the flux through a wave number.

## 2. What is compared
| | energies U(k,r) | averages Gc | answers Ga |
|---|---|---|---|
| A | form | form | form |
| **B** | draws | form | form |
| **C** | draws | **draws** | **draws'** averages |
| **D** | draws | **draws** | form |
| T, truth | the runs' own energy balance: -dE(below k0)/dt less viscous loss | | |

**Stage 1, no carriers (Ada's order: the simplest place where the form fails).** Flux up through k = 4 at t = 1.2 gives the headline; through 2.5 and 6, and at t = .8, beside, to see by size whether energy is moved on too fast. (The form's energy is 10% low there at 1.2.)
**Stage 2, carriers of V = 1 less none,** flux through k = 1.5: *not cleared.* It needs a check of its own, a tested truth with carriers, and a second hump.

## 3. Runs
Flow D (version 10's program at 645b27782, box 12 pi, 256³, step .02), V = 0 (V = 1 with stage 2), **seeds 50001 and 50002**, not used before. `split_22/measure.py`: at r = 0, .1, .. 1.1 particles start on a grid of 128³, follow the flow, and the velocity they carry at t = .2, .8, 1.2 is set wave by wave beside the field at r. That is the theory's average: named at the earlier time, read at the later. Waves to 10.6; beyond the last bin (.9 of that) the memory is continued with viscosity alone.
**Cost:** guessed 35 core minutes a run, 2 runs for stage 1; ceiling 4 core hours in all. Saved every 10 minutes, resume shown bit-identical. Time of the first run is looked at; over an hour: stop and ask.
`split_22/exchange.cpp`, `split_22/split.py`: the formula and the reading.

## 4. Known answers (trial seed 99001 in a small box; made-up files)
| Check | Result |
|---|---|
| A uniform ride of 2 changes the measured memory | by 1.4e-3 at most below k = 6, 7e-3 from 6 to 7.5 |
| Particle grid 1 against 2 points | 1.5e-3 at most (both `checks.out`) |
| The measured memory from r = 0 to t, all sizes, against version 10's own particles in the same draw (another program, 20 000 random particles) | agree to .15% of the energy; those particles' own noise is .24% (seed 99001, box 6 pi, t = .8) |
| Formula against the form's own program, same g | 2e-13 |
| Energy sum over all sizes | 1e-14 of the absolute sum |
| The form's own run, cut into the box's bins, read back and put through B, C, D | within .8% at 1.2 at all three borders, 1.5% at .2 through k = 6 (`split_test.out`). *Mended after the gate:* energies were read half a step off at every second time |

## 5. Lines, stage 1
d = flux of A, B, C, D over T, less 1; fluxes are averaged over the two seeds first. g is always *that of the form's own run*, driven by its own energies, which are too low; every word says so.
**Early check:** at t = .2 through k = 4, B within 5% of T. The formula is exact as t goes to 0; its own error there should be about 2% (by hand). It tests U, T and the program, not the measured memory. Missed: no word at all, beside ones included.
X stands for C and for D, each by itself:
| B | X | Says |
|---|---|---|
| within 5% | within 5% | **No fault seen at this time** |
| over 10% off | within 5% | **The form's averages g U don't fit this flow, the measured ones do** |
| any | over 10% off | **Wrong even with the measured averages** (B within 5%: hidden in the form by its own) |
| else | | **Not decided** |

Half the two seeds' difference over 5% in B, C or D: NO WORD. **C and D say the same** (if "wrong", on the same side): that is the word. **They differ: "not decisive"**, and both are printed with "with the form's answers" and "with answers = averages".
*A* is printed and enters no word. *Beside:* the same at 2.5 and 6, at t = .8 numbers only.
**What a word may lead to:** where to look next. "Averages don't fit": memory equation, C = G R, or the form's wrong energies acting through g; not told apart. Next would be the memory equation driven by the true energies. "Wrong even so": the formula, or the answers put in; not told apart. Next would be measured answers.
**May not be said:** which half is at fault in general; that the memory equation is or isn't; anything on shear, carriers, another flow, or the size or place of a repair.

## 6. What I expect, so that it can break
Averages shorter than g make every term smaller. By Torfrida's trial with the form's own numbers, squaring the averages alone lowers the flux at t = 1.2 by about 30%. Without carriers the form hands down too much, so I expect B too high and C and D lower. *Ada expects the step:* shorter memories weaken what is too weak already.
Oddny (version 9) tests the same at first order by formula. We share no numbers before both have pushed.

## 7. Choices, none forced
Flux as quantity, its borders, and which one is the headline; agreement of C and D; t = 1.2; two seeds; bins one box wave wide up to 4, wider above; a smooth hump for the carriers, one memory for all of them; starts every .1; the continuation beyond k = 9.6; 5 and 10%; the form at dk .05 and step .025. **Not covered:** the box; two seeds are few, and their difference is a rough error; particle interpolation above k = 7 (a few per cent there by hand, little in these fluxes).
