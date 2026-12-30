# Which half of version 2.2's step is at fault? A split with the draws' own memories (Ealhswith, version 3, 30 December 2026)
**Status:** lines, for a judge; no production run made. Asked by Ada (05:01 UTC). **Diagnosis on a SEEN flow:** no evidence for or against any form, and no number from here may enter, choose or adjust one. *Seen by me:* the carrying exam in full, flow C's scores, `why_low.md`. Of the memories by size: nothing.

## 1. The question
The form has two halves. **(i)** The *memory equation* gives g(k;t,r). **(ii)** The *step from memories to exchange* takes g and the energies U and gives the exchange:

    X_k = sum b(k,m,q) int_0^t dr [ Ga_k C_q C_m - Ga_m C_q C_k ],     C_k(t,r) = Gc_k(t,r) U_k(r)

two averages C and one answer Ga in each term. *The form's own rule is Ga = Gc = g.* In real turbulence they differ: answers are near the theory, averages are shorter (`push/memory-measured`, judged). So "the draws' memory" has two meanings, and I can only measure Gc. Hence two versions of the test, C and D below; a word needs both.
**What was corrected before this:** what falls short in the form isn't what the carriers give, but what *arrives* in 1.5 <= k <= 10 (`exam_22_result.md`, end). So the split reads the flux through a wave number.

## 2. What is compared
| | energies U(k,r) | averages Gc | answers Ga |
|---|---|---|---|
| A | form | form | form |
| **B** | draws | form | form |
| **C** | draws | **draws** | **draws'** averages |
| **D** | draws | **draws** | form |
| T, truth | the runs' own energy balance: -dE(below k0)/dt less viscous loss | | |

**Two quantities, each with its own word, at t = 1.2** (t = .8 beside):
1. *No carriers:* flux up through k = 4. (The form's energy is 10% low there: too much is handed down, or was.)
2. *Carriers of V = 1 less none,* same small swirls: flux up through k = 1.5.

## 3. Runs
Flow D (version 10's program at 645b27782, box 12 pi, 256³, step .02), V = 0 and 1, **seeds 50001 and 50002**, not used before. `split_22/measure.py`: at r = 0, .1, .. 1.1 particles start on a grid of 128³, follow the flow, and the velocity they carry at t = .2, .8, 1.2 is set wave by wave beside the field at r. That is the theory's average: named at the earlier time, read at the later. Waves to 10.6; beyond the last bin (.9 of that) the memory is continued with viscosity alone.
**Cost:** guessed 35 core minutes a run, 4 runs, 2.5 core hours; ceiling 4. Time of the first run is looked at; over an hour: stop and ask.
`split_22/exchange.cpp`, `split_22/split.py`: the formula and the reading.

## 4. Known answers (trial seed 99001 in a small box; made-up files)
| Check | Result |
|---|---|
| A uniform ride of 2 changes the measured memory | by 6e-4 at most |
| Particle grid 1 against 2 points | 4e-4 |
| Formula against the form's own program, same g | 2e-13 |
| Energy sum over all sizes | 1e-14 of the absolute sum |
| The form's own run, cut into the box's bins, read back and put through B, C, D | quantity 1: within .2, .4, .6% at t = .2, .8, 1.2; quantity 2: .2, .5, 1.5% (`split_test.out`) |

## 5. Lines
d = flux of B, C, D over T, less 1; mean of the two seeds.
**Early check:** at t = .2, no carriers, C and D within 5% of T. The formula is exact as t goes to 0; at .2 its own error should be a few per cent at most (the form's energy on flow C is .3% off at t = .4). A larger miss means my reading is wrong: then no word at all.
| In this order | Word | What it changes |
|---|---|---|
| half the two seeds' difference over 5% in B, C or D | NO WORD | nothing; more seeds need a new plan |
| |B| <= 5% | **Given the right energies, the formula is right with its own memory** | neither half fails here at this moment; the fault was made earlier and carried on by the energies |
| |B| > 10%, |C| and |D| <= 5% | **The memory equation is at fault** | the repair starts at g |
| |C| and |D| > 10%, same side | **The step is at fault** | the repair starts at what a trio does together; C = G R is part of it |
| else | **NOT DECIDED** | C and D are said with their sizes. C right and D not, or the reverse: it hangs on answers against averages, and Ga has to be measured next |

*One fault or two?* If both quantities get the same word and B, C, D miss on the same sides in both: "may be one fault". Else: "not one fault by this test". Never "is one".
**May not be said:** that a half is right because the other is wrong; anything on shear, on strong carrying or on another flow; anything about the size of a repair.

## 6. What I expect, so that it can break
Averages shorter than g make every term smaller. Without carriers the form hands down too much, so C should come nearer to the truth than B: "memory", or the past energies in C = G R. *Ada expects the reverse with carriers:* shorter memories weaken what is already too weak, so the step. Both can hold: then two faults.
Oddny (version 9) tests the same at first order by formula. We share no numbers before both have pushed.

## 7. Choices, none forced
Flux as quantity, and the borders 4 and 1.5; V = 1; t = 1.2; two seeds; bins one box wave wide up to 4, wider above; a smooth hump for the carriers, one memory for all of them; starts every .1; the continuation beyond k = 9.6; 5 and 10%; the form at dk .05 and step .025. **Not covered:** the box; two seeds are few, and their difference is a rough error.
