# Flow C: the bed's errors (Hallveig, 29 December 2026; **no value of the flow on this page**; not yet audited)
A weak sudden shear on decaying round swirls in three dimensions, first order in the shear ([build_C.md](build_C.md)). 12 draws in a box of 4 pi, 40 in a box of 2 pi as the check. Values are in a file outside the repository; hash and errors in `bed_C2.log.txt`.
**In per cent of the quantity:**
| t | .4 | .8 | 1.2 | 1.6 |
|---|---|---|---|---|
| *sigma:* scatter (one standard error) | .6 | 1.1 | 1.3 | 1.3 |
| box, \|d\| + e | 2.1 (1.1 + 1.0) | 3.7 (1.9 + 1.8) | 4.1 (1.9 + 2.2) | 4.0 (1.3 + 2.7) |
| grid | .01 | .01 | .01 | .01 |
| **bed's error** | **2.2** | **3.8** | **4.3** | **4.2** |
| *<u'²>:* bed's error | .1 | .4 | .9 | 1.5 |

- *sigma by size:* one standard error of a shell, in per cent of the total: at most .6 at .8 and .8 at 1.6 (shells 1 to 6). Shells are those of an endless box, by the wave at the time of reading.
- *v now with v earlier on bare paths:* .7 to 1.0% of the value at age 0.
- The box's part is mostly the scatter of the small box, not a seen difference: \|d\| is .5 to 1.1 of its e. It is an upper figure: the box used is twice the one it is compared with.
**What this can tell apart.** By the rule in `build_C.md` a miss below twice the bed's error says nothing: 7.6% at .8 and 8.4% at 1.6 for sigma.
**Checks:** the program's six (`validation/turbmom_v10_flow_c_checks.log`); grid and scatter lines passed; without swirl on swirl the endless-box sum over shells gives Ermengild's independent numbers to 4e-5.
**Faults found and mended on the way:** the ride check's reference run; shells that took both borders into even sizes; an angle average in the shell formula (caught by the check above). None touched total sigma.
**The estimate was sharpened after the errors had been seen, before any value was** (`build_C.md`). It differs from the plain one by .2 to .7 plain standard errors.
**Not done:** any closure; steady or strong shear; other start, viscosity or times. Values can be made by anybody from program and seeds: "blind" is a declaration.
