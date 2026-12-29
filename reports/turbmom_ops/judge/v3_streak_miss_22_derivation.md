# Judge's report: version 2.2's miss in the longest streak, second hand (version 3)
Stored word for word. Judge: Hildith (fresh, neutral brief). Item: `push/v3-motion/streak_miss_22.md` at f96f69c8f. The page was corrected afterwards.

JUDGE REPORT  mode=DERIVATION  item=streak_miss_22.md  commit=f96f69c8f  (judge: Hildith)
VERDICT: SOUND WITH LIMITS, as a candidate only. Section 3's second table must not be used as printed.
The balance and the candidate's signs survive, but the printed drain integrals are unconverged and cut off, and the proposed ratio cannot separate L from S.

SECTION 1: SOUND. I re-derived du2(k)/dt = -iK sum u3(p)u2(q) and X22 with its sign and factor 2K. For k1=0 the rapid pressure and mean advection vanish, so S is absent from (u2,u3). Limit: it holds for stationary time means. streak.py applies it to once-a-period samples.

SECTION 2: SOUND WITH LIMITS. I checked the gain's two Wick pairings by hand, the formula by algebra, 1.25 and .89 against the R5 logs, and the loss structure by reading pairs.cpp and settle.cpp. No term is in a wrong row.
- l and b are integrals over two-time averages, and b carries the lean, so neither is independent of the state.
- "pressure and shear turn it into u2" is loose. The u1 ripple has u2 and u3 parts directly (K21(0)=.113 and .217 for pre-sheared waves).

SECTION 3: UNSOUND as printed. kernel.out and kernel_both.out replay identically (verify_logs skips them, as there is no .log). My own code (tangent-linear equations, 64x128 directions, age step .025, ages to 16) matches K22 and K21 at ages 0 to 4.
The drains differ. The program uses a trapezoid step of .25, larger than memory .15, and stops at age 4. The page says "summed over ages" and names neither choice; an unstated cut is what rule 11 bars.
Lean -1.39, S m = .15, .3, .6, 1, 1.5 (page -> converged):
- sheared 0: .043 .057 .057 .014 -.060 -> .033 .051 .052 .005 -.098
- sheared .5: .012 .009 -.018 -.079 -.161 -> .008 .006 -.021 -.086 -.195
- sheared 1: -.022 -.043 -.098 -.179 -.275 -> -.019 -.042 -.098 -.185 -.307
The no-lean rows change too (.05 -> .040 at .15). The signs and the rise-then-fall statements survive.
Other items:
- "where l alone always rises": K22 turns negative near age 7 for pre-sheared-1 waves, so this holds only for the memories tabulated.
- "A tilted wave has terms with S of its own ... which hold its level": nothing computes or shows this. The "why not tilted waves" answer is an assertion.
- Unnamed choices: the age cut, the age step, and one lean and one streak strength used at all past ages.
- Omitted: 3b reports (0,1,0) and (0,1,1) too large in u1² with too little loss. (0,1,0) has no u2, so L cannot explain it. This second fault should be stated.
- The 3% two-time violation checks out in the logs. next-form says C = G R itself is not exact, so it is a very weak pointer to memory length.

SECTION 4: SOUND WITH LIMITS.
- L has no for/against row. Its own (0,1,1) expectation (excess) meets .98 and .93 (discounted on the page).
- T "For: would lower l in the form" is garbled. The mechanism makes the form's l smaller than the truth. It also ignores b, which section 3 says is as large.
- P "all waves with k1 not 0 hold the right energy": streak.log gives only their summed energy (1.02, .99), at shear 1. Their stress is 1.047 and .958. These are older nets, which 3c found faulty.
- S "Against: pairs ... miss the other way": L relies on opposite errors in form and pairs, so this counts less than it reads.
- S "the miss rises with the streak" is confounded with shear, as section 5 itself says.

SECTION 5: SOUND WITH LIMITS. "None found" is consistent with what I read: streak.py output, the R5 logs, and what settle.cpp writes. The algebra R22(no return)/R22 = 1/(1+b/D), D = 2 nu K² + l - b, gives 1/4 for reading A's 1.25 (B: 1.26) when D>0, b>0 and f, g, l are held.
It does not mean all the page says:
- It is not a discriminator. S predicts nothing for b/D, and above 1/4 is "no more".
- Below 1/4 does not refute L as section 3 states it (memory too long, which changes l and b together). The page concedes this one sentence later.
- g keeps its return-like piece.

SENTENCES TO CHANGE OR WITHDRAW
1. The whole second table of section 3, including the "without lean" row, and "summed over ages".
2. "No number in the saved states tells it from its main rival." This is wider than section 5's "I found none", and section 5 has not checked that the states exist.
3. "taking the return away altogether" and "the return by itself isn't the cause": only the loss-side b, at fixed g and l.
4. "The number that would say something": it does not decide between L and S.
5. "where l alone always rises".
6. "would lower l in the form".
7. "all waves with k1 not 0 hold the right energy".
8. "which hold its level": label as not shown.
9. "-1.6 and -1.8" are the form's streak leans, unlabelled, while section 3 uses the draws' -1.39.

WHAT IT MAY CLAIM: the exact balance. In the small-wave, linear-geometry limit, with hand-put forgetting and lean, the u1 return is as large as the u2 drain and the net drain can fall with memory.
WHAT IT MAY NOT CLAIM: that this causes the form's or pairs' miss, its size in either closure, why tilted waves are spared, or any test against S.

NOT CHECKED: per-wave numbers from the uncommitted .bin files; a solve of any closure or flow (none run); a term-by-term re-derivation of (3) to (8); cut.py and second_hand_22's programs; the source pages' judge reports; the history of the withdrawn first page. I opened no closed file and changed nothing. My scratch directory is removed.
