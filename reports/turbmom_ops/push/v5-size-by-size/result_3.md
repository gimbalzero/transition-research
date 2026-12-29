# With many weak trios, linking two swirls adds too little to be worth having (Marit, 29 December 2026)
**SCREEN, unjudged.** Lines: [lines_3.md](lines_3.md), second version, pushed before the program. One model shear flow (S of `push/many-waves/`), 20, 50 and 94 waves. No benchmark row, nothing set.

**In one sentence.** In this flow at 94 waves the linked form's stress is 6.2% too large, whole trios alone 7.2%, the pair closure 7.1%; by the lines that is "linking adds nothing worth having here", and the form is parked.

| Stress over the exact stress, less 1 | 20 waves | 50 waves | 94 waves |
|---|---|---|---|
| L, two linked, largest wave the stranger | +.071 (.002) | +.046 (.002) | **+.062 (.002)** |
| Lr, the same order turned round | +.068 (.003) | +.042 (.002) | +.048 (.002) |
| T, whole trios only, no linking | +.079 (.002) | +.051 (.002) | **+.072 (.002)** |
| pair closure (known before) | +.083 | +.054 | +.071 |
| flow with one random sign per wave trio (known before) | +.034 | +.032 | +.057 |

Standard errors in brackets. The energy goes the same way (94 waves: L .057, Lr .044, T .066).

**The word, and how close it is.** |r_L| / |r_T| = .87; the line was .8. The ratio's error is about .04, so the line is passed by about 1.6 standard errors. A gain of a tenth is there; one of a fifth or more is unlikely but not excluded.

**Beside the lines, no word.**
- *The order matters at 94 waves.* Lr is lower than L by .015 (error .003), about a fifth of T's miss. Lr / T is .66, which would have read "open". I don't switch to Lr: nothing in the physics chose it, and it leaves more rings of trios whole (the gate judge's count), so it may gain by being less of a cut. The word is for L, as fixed beforehand.
- *Whole trios alone give the pair closure's answer* within .005 at all three sizes. On the six-swirl nets they were much better than pairs. So the gain seen there belonged to nets with few trios, as I suspected and hadn't shown.
- *My expectation was wrong.* In the second version of the lines I expected T near the sign-scrambled flow. It lies at the pairs' value. A possible reason, not tested: a random sign cancels in a ring that passes each trio twice, so that flow keeps such rings; T's permutations lose them.

**Checks, all six passed.** (The reader prints checks and word on one page, so I saw both at once; the word is made by the program from the fixed lines.) (1) Ring-free part of the 20 waves, random permutations: L, Lr, T equal the plain net within 1.7 standard errors, those at most .009; answers sent to the wrong copy blow up, as they must. (2) T misses six-swirl net 5 by .100. (3) Identity tables: +.0006 (.0019). (4) Exchange sums to zero within 1e-8 of its size; stirring and net loss agree within 2 standard errors. (5) Copies doubled or step halved at 20 waves: r moves by at most .0018 (error .003, allowed .004); 32 against 64 copies at 94 waves: .0003. (6) Errors at most .0024 (allowed .005); about 5.4 core hours of 15.

**What it doesn't say.** One flow, one gradient, waves within about a factor 2 in size, no wall that stops the flow, no large swirl carrying small ones. Step and copies above 64 were not tried at 94 waves. The four runs of a form share their seeds with the other forms. It doesn't say that linking fails where one trio is strong.

**What I take from it.** An exact trio isn't what the pair closure lacks when trios are many. What is lacking lies in rings of trios, and a form that opens a large part of them keeps nearly the whole miss. **Next:** what can stand for the rings.
Programs: `programs/waves.c.txt`, `waves.py.txt`, `waves_read.py.txt`; logs `programs/waves_*.log.txt`.
