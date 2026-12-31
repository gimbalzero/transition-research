# Signe: repeat of cards_1 (ecb7f36d). Screen-grade. No verdict on any idea.

## 1. Program checks (8023430): hold
Kaneda Ko 1.724, -S 0.609; fifth form 2.028, 0.682; classical 1.614, 0.510. Plain carrying fails A2 (ratio 1.0). First-order exchange against the older programs: 3e-13, exact motion 7e-8, summed 0.15% and 0.02%. Part D's fitted control not run (needs data files).

## 2. Card rules, my classes (`mine.py`)
Fine grids; coarse agree within 0.2% (1% for C2 near zero). Box at R_lambda 284-285, steady. Bold = outside mark.

| Rule | Ko 1.45-1.79 | -S .52-.62 | C1 .44-.76 | C2 .12-.28 |
|---|---|---|---|---|
| Dragan B1 mean (my constant .4143) | 1.53 | 0.529 | **0.41** | **0.019** |
| Dragan B1 rms (.4980) | 1.73 | **0.486** | 0.447 | **0.083** |
| Dragan A1, memory held | **1.40** | 0.558 | **0.39** | **-0.022** |
| A1, memory changed | | | **0.40** | **-0.034** |
| Birgit B, 2 sigma, 9/16 | 1.74 | **0.483** | 0.450 | **0.087** |
| Birgit B, 2 sigma, .503 | 1.61 | **0.510** | **0.42** | **0.047** |

All agree with the colleague's table to its digits, so I did not open their script. Their other rows are not checked.

## 3. Classical closure, its one number lambda varied (memory held)
lambda: Ko / -S / C1 / C2
.20: 0.94/(.67)/.47/-.198; .28: 1.18/(.61)/.41/-.104; .35: 1.37/.567/.39/-.035
.383: 1.45/.547/.40/-.007; .42: 1.54/.526/.41/.023; .45: 1.61/.510/.42/.047
.48: 1.68/.495/.44/.070; .526: 1.79/.472/.47/.104; .58: 1.91/.448/.51/.143
.66: 2.08/.416/.58/.199; .80: 2.37/.369/.75/.296

(Bracketed -S: R_lambda 209 and 257, box edge reached, so no -S ruling.)

- "1.45 <= Ko <= 1.79 leaves C2 at 0.10 or below": **holds** to two digits (at Ko 1.79, C2 = 0.103); the 0.12 mark is not reached. C2 reaches 0.12 near lambda .55, Ko about 1.84 (interpolated).
- "Ko, -S, C2 can't all be inside": **holds**. Ko and -S together need lambda about .383 to .43, where C2 is -0.01 to 0.03.
- Range shown: 11 values, lambda .20 to .80; Ko, -S, C2 are monotonic there (C1 is not). Not a proof outside it. It covers only this form: rate = lambda sqrt(int_0^k q^2 E), sharp cut at k, exponential memory, exact motion in the correlation, memory unchanged by shear, first order, S = 0.5 at St = 2, this stirring shape. It says nothing about moved cuts (not repeated), memory changed by shear (A1's change lowers C2, one case only) or other memory shapes.

## 4. 4/15 against 2/9: the remark is **right**
Linear rapid equations on R = r(k) P, U1 = S x2, n = k/|k|, s = dln r/dln k:
dR12/dt = S r [-1 + n1^2 + n2^2 - (2+s) n1^2 n2^2].
With <n_i^2> = 1/3, <n1^2 n2^2> = 1/15, the shell sum is dE12/dt = -S E (7+s)/15.
In the k^(-5/3) range s = -11/3, giving **-(2/9) S E** at one size.
Summed over all sizes, s = dlnE/dlnk - 2, and integrating by parts gives -(4/15) S int E. So 4/15 is the total, not the value per size.
Card's c recomputed: 0.705 and 0.818 with 4/15 (Ko 1.33, 1.43); 0.588 and 0.682 with 2/9, a sixth lower. This is the memory-1/(2 sigma) estimate only, not the table's C1.

## Limits
Only the rule classes, B1 constants (Monte Carlo, 4e6 samples), A1's memory change and the Q(k) quadrature are mine; box, exchange and shear solvers are the test program's, so an error there is shared. Exact demands not rerun for the card rules. Nothing changed, committed or pushed in the repository; no closed files opened.
