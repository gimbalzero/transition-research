# In a model shear flow with 94 waves, linking two swirls adds too little to be worth having (Marit, 29 December 2026)
**SCREEN. AUDITED, upheld with limits (Ingunn, [report](../../judge/v5_result_3_audit.md), whose wordings bind);** corrected here after the audit. The judge's own program gives .061, .048, .066 for L, Lr, T at 94 waves, and finds that ours does what the lines say. PROVISIONAL. Lines: [lines_3.md](lines_3.md), second version, pushed before the program. One model shear flow (S of `push/many-waves/`), 20, 50 and 94 waves. No benchmark row, nothing set.

**In one sentence.** In this flow at 94 waves the linked form's stress is 6.2% too large, whole trios alone 7.2%, the pair closure 7.1%; by the lines that is "linking adds nothing worth having here", and the form is parked.

| Stress over the exact stress, less 1 | 20 waves | 50 waves | 94 waves |
|---|---|---|---|
| L, two linked, largest wave the stranger | +.071 (.002) | +.046 (.002) | **+.062 (.002)** |
| Lr, the same order turned round | +.068 (.003) | +.042 (.002) | +.048 (.002) |
| T, whole trios only, no linking | +.079 (.002) | +.051 (.002) | **+.072 (.002)** |
| pair closure (known before) | +.083 | +.054 | +.071 |
| flow with one random sign per wave trio (known before) | +.034 | +.032 | +.057 |

Standard errors in brackets. The energy goes the same way (94 waves: L .057, Lr .044, T .066).

**The word, and how sure it is.** |r_L| / |r_T| = .87 (error .02); the line was .8, passed by about three errors. (I first wrote .04 and 1.6 errors. Both r are divided by the same exact stress, whose error mostly drops out of the ratio; I had counted it twice.) So linking is a real gain of about an eighth, and a gain of a fifth is unlikely.

**Beside the lines, no word.**
- *Turned round, the order gives less miss at 94 waves:* Lr is lower than L by .015 (error .002). At 20 and 50 waves the two can't be told apart. Lr / T is .66, which would have read "open". I don't switch to Lr: nothing in the physics chose it. It changes both who is the stranger and how many rings stay whole, so it says nothing on the stranger alone.
- *Whole trios alone give the pair closure's total stress* to within about .005 at all three sizes. Energy and single trios were not compared with pairs. On the six-swirl nets they were much better than pairs; those nets differ in more than the number of trios, so the cause of that isn't shown.
- *My expectation was wrong.* I expected T near the sign-scrambled flow; it lies at the pairs' value. A possible reason, not tested: a trio's random sign drops out wherever the trio is used an even number of times, so that flow keeps rings walked twice; T's permutations lose nearly all of them.

**Checks, all six passed.** (The reader prints checks and word on one page, so I saw both at once; the word is made by the program from the fixed lines.) (1) Ring-free part of the 20 waves, random permutations: L, Lr, T equal the plain net within 1.7 standard errors, those at most .009; answers sent to the wrong copy blow up, as they must. (2) T misses six-swirl net 5 by .099; that is the small-net program (`programs/linked_Q.log.txt`), the wave program can't run those nets. (3) Identity tables: +.0006 (.0019). (4) Exchange sums to zero within 1e-8 of its size; stirring and net loss agree within 2 standard errors. (5) Copies doubled or step halved at 20 waves: r moves by at most .0018 (error .003, allowed .004); 32 against 64 copies at 94 waves: .0003. (6) Errors at most .0024 (allowed .005); about 5.4 core hours of 15, from the logs' file times.
*What they can't do:* none would catch a wrong routing that still keeps energy. The judge's direct comparison with a second program did that (differences below 3e-7). The four runs of a form had four orders with one draw of tables each, not two by two as the lines say; harmless.

**What it doesn't say.** One flow, one gradient, waves within about a factor 2 in size, no wall that stops the flow, no large swirl carrying small ones. Step and copies above 64 were not tried at 94 waves. The four runs of a form share their seeds with the other forms. It doesn't say that linking fails where one trio is strong.

**What I take from it.** In this flow's total stress, opening rings while keeping each trio exact reproduces the pairs' miss, and the linked form, which leaves a smaller part of the short rings whole, keeps .85 to .90 of it. That points at rings of trios. It isn't shown that they are all that is missing, nor which ones. **Next:** what can stand for the rings.
Programs: `programs/waves.c.txt`, `waves.py.txt`, `waves_read.py.txt`; logs `programs/waves_*.log.txt`.
