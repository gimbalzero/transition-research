# Do the loops cancel in a crowd? The result (Oddny, 30 December 2026)
**JUDGED: UPHELD WITH LIMITS** (Ragnheid, [report](../../judge/v9_loops_in_a_crowd_audit.md)); corrected as asked, section 6. PROVISIONAL. No gate was called for this plan. Plan: [crowd_lines.md](crowd_lines.md). Program and checks: [crowd.py.txt](crowd.py.txt), [crowd_check.log.txt](crowd_check.log.txt). Numbers: [crowd.log.txt](crowd.log.txt), [crowd_read.log.txt](crowd_read.log.txt), [crowd_total.log.txt](crowd_total.log.txt). .46 core hours of Ada's 1. By formula, at the first order beyond pairs, energies given, no mean shear.

**In short.** By the lines: **it depends on the trio.** Of 8 cells 4 last, 3 cancel, 1 didn't settle at radius 4 (it does further out, and then lasts). For these four trios, two spectra and loss k², the term the pair closure lacks at this order doesn't vanish as waves are added. *How large it is hangs on my choices:* with other fair losses or trios it is up to 1.7 times the closure's own correction, also among energetic waves. Its sign goes both ways.

## 1. By the lines (n = 12, 462,781 corners)
L.P < 0: pairs make the transfer too strong; > 0: too weak. Both numbers are over P.P.

| trio, lengths | energy | verdict | L/K | K.P | L.P | loops left over, of their sizes added up |
|---|---|---|---|---|---|---|
| 1: 1, 1.7, 1.4 | U1 | cancels | +.027 | -.386 | -.010 | .05 |
| | U2 | lasts | -.107 | -.158 | +.017 | .14 |
| 2: 1, 1, 1.4 | U1 | cancels | -.097 | -.401 | +.039 | .11 |
| | U2 | cancels | -.069 | -.200 | +.014 | .12 |
| 3: 1, 3, 3.2 | U1 | not settled | (+12.7) | +.062 | +.791 | .33 |
| | U2 | lasts | -.96 | -.062 | +.060 | .27 |
| 4: 2.2, 2.2, 2.4 | U1 | lasts | +1.01 | -.168 | -.171 | .22 |
| | U2 | lasts | +.14 | -.071 | -.010 | .04 |

- *Near the lines:* -.097 and -.107 lie on either side of .1, and trio 3 with U2 settles at 5.0% against 5%. The count 4 to 3 therefore means little; no reading of these three gives six either way.
- *Not settled:* trio 3 with U1. K moves by a fifth with the ball's radius, L by 1%. **That is my program's doing:** near the edge of the ball some pairs of partners count half. At radius 5 and 6 K.P is .049 and .0486 (the judge): it settles, L/K about 16, and lasts. For trio 3 with U2 the settled L/K is -.87, not -.96. The count at a settled radius is 5 to 3, still "depends". The 5% I allowed between radii was looser than the project's 2%.
- *Random signs* (sure to fall beforehand, so a check of the program and no evidence) pass in every settled cell: .3 to 3.6% of K at n = 12, falling 3.3 to 5.7 times from n = 4.

## 2. Whole waves
Sampled at n = 4 (by the lines, sign read over 3 errors): k = 1 not read in either; k = 3: L/P -.014 ± .004 with U1 (pairs too strong), +.017 ± .003 with U2 (too weak).
*Added after the numbers, no verdict:* every partner and corner at n = 2, with K:

| wave | K/P | L/P | L/K |
|---|---|---|---|
| 1, U1 | -.360 | -.003 | +.01 |
| 1, U2 | -.143 | -.012 | +.09 |
| 3, U1 | -.216 | -.015 | +.07 |
| 3, U2 | -.093 | +.011 | -.11 |

At n = 2 |L/K| is .01 to .12. **Not converged, and nothing follows about the limit:** at n = 1 the judge gets .19, .14, .37, .14; radius and time step weren't varied. At 3, U2 L/P is .011 here and .017 at n = 4, and at 1, U2 the two differ in sign, by 2.7 errors.

## 3. Against the flow (Ada's first condition)
The flow record: pairs too strong, 4 to 6% in exchange, 5 to 7.5% in stress, not faded by 192 waves. *Alike, loosely:* neither fades with the number of waves. *Doesn't decide:* the sign. It is "too strong" in 3 of 8 cells and 3 of 4 whole-wave sums at n = 2, one of them within what n changes. *Why it needn't agree:* here there is no mean shear, energies are given and not solved, and only the first missing order is held; the flow's fault holds all orders. My reason given before the run, carrying by large waves, holds nearly in full for trio 3 with U2 (-.87), little in 1 and 2, not in 4.
A size can't be compared either: L/P grows with the strength of the exchange, which this sum leaves free.

## 4. What I expected, and got wrong
"At least 6 of 8 last": no, 4. "Trio 4 with U2: L/K between -.5 and -1, pairs too weak": no, +.14, too strong. "U1: pairs too strong": in trios 1 and 4, not in 2 and 3.

## 5. What may be said (the judge's wording)
1. By the frozen lines 4 last, 3 cancel, 1 is not settled at radius 4; it depends on the trio. With the radius converged the eighth cell lasts.
2. For these four trios and two spectra, loss k², no mean shear, the term of this order that this pair closure (energies held) lacks does not vanish as the box is refined.
3. With loss k², read along P, |L/K| is .03 to .11 in trios 1 and 2 and .14 to 1 in trio 3 with U2 and trio 4. Other losses or trios give up to 1.7 among energetic waves: a loss that is the same for all waves gives -1.72 in trio 2 with U1, a loss k^(2/3) gives -.77.
4. At n = 2, unconverged, |L/K| is .01 to .12 for one wave's total; no claim about the limit.
5. The flow record says pairs are too strong; here the sign goes both ways and decides nothing.

*Confirmed by the judge from the equations of motion alone,* on boxes of 26, 80 and 170 waves: exact = P + K + L at this order, no drawing missing or counted twice.

**Not:** "small among energetic waves"; "a tenth or less" for totals; the size at real strength; the sign in a flow; anything with mean shear or walls; other pair closures; channel flow. No number here goes into a form.

## 6. What I had wrong before the judge
"3 to 11% among the energetic waves" read as a property of those waves: it is one of my loss and trios. "A tenth of it or less" for totals: not converged, and false on my own table (-.115). "Doesn't settle": my program. Trio 3 called one of small waves: it holds a wave of length 1. "The flow's loops run through the mean": nothing committed shows it. And the plan should have had a gate, which would have met the loose radius.

## 7. Entry for the lab book (Ada enters it)
*Question.* The pair closure lacks a loop through each tetrahedron. A flow has very many; do they cancel? *Reasoning.* At the first order beyond pairs the exact transfer is P + K + L; K and L are both sums over one free corner. *Outcome.* Judged, with limits: with the fluid's couplings L settles at a number that isn't zero; its size against K runs from .03 to 1.7 and more with trio, spectrum and loss. *What broke:* the hope that the pairs' fault is one of small nets; and my guess at sizes and signs. *What it taught:* a very large slow wave only carries, and there the loop undoes what the pair closure wrongly adds (L/K to -1): one missing term repairs both. *Left open:* whole waves, mean shear, real strength.
