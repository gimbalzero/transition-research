# Plan: two older forms on the flow in box D, as a diagnosis (Aurelio, 26 December 2026)
> **DRAFT for a gate. Nothing here has been run or programmed.** Asked for by the coordinator after the words for D were read. So this plan has seen `logs/D_word.log`, table included; it can't be blind, and says so beside every number.

**Questions.**
1. *The cap's share.* How do r and d of form 1c on D change when its cap is left out? (Audit, finding 4: not known.)
2. *A scale.* What do r and d come to for a well-known older closure, given the same U, R and waves? Without that nobody can say how bad d = 0.5 is.

**What it can't be.** It chooses, ranks, repairs and supports nothing. The terms of the data (`truth-library/howto.md`) say "never pick or rank rival forms", and C4 says the table "ranks no form". Two forms side by side invite a ranking by eye. **The gate should decide first whether question 2 can be asked at all under these terms;** question 1 stands without it.

## The two forms, both older than D's table
| Name | Memory G (all else as in form 1c: same births F, S, same partner sum, same R and U) | Where from |
|---|---|---|
| N: 1c without its cap | dG/dtau = (L - h) G, no cut. The projection on the motions above the border (1e-6) stays, so only the cut goes | `Form1c(cap=False)`, the "eighth form", in the bench since 610d588; run N of `push/bench/plan.md` |
| K: direct interaction (Kraichnan 1959) | dG/dtau = L G + int_0^tau S(r) G(tau - r) dr, G(0) = 1; S(r) is the partner sum of G itself. No number in it, no pressure fading, no cut. Two-time averages taken as G R | `first_principles/DERIV_CHANNEL_CLOSURE.md`, section 5.1 |

K is known to fade small swirls too fast when large ones carry them (section 5.2 there). It is taken because it is old, published and has no number to put in, not because it is good. Taking the two-time average as G R is a simplification: the full closure has its own equation for it. So K is "direct interaction with G R", never "Kraichnan's closure".

## What runs (D only, sums as they are)
| Step | What | Guess of the cost here |
|---|---|---|
| T1 | Program both as options; the present path stays bit-identical. The known answers below | half a day's writing, minutes to run |
| T2 | N and K as `main`, then `ages`, `left0` to `left4`, `modes`, with the settings of C2 in `plan.md`; border runs for N only | not timed for K; N less than form 1c's 1.2 h |
| T3 | The same measures by the same program `word`, printed as "diagnosis", without a word | 2 min |

**Known answers first, on made-up averages.**
- K's equation for one motion with S(r) = -s² G(r) and L = 0: G = J1(2 s tau)/(s tau), to 1e-3 on the ages used.
- Both forms make no energy (1e-10 at each age). N in the new stepper against the bench's own `cap=False` (1e-10). K against a second program on the small net of `second_code.md` (1%).

If one misses, that form isn't run on D.

## What is printed, and how it may be read
For each form against the exact side, never against each other: r, d, intervals as in `plan.md`, for Q1 to Q3 and the whole matrix. No table by class: it would invite repairs. For N also the change of r and d from form 1c with a paired interval from the same left-out fifths.

| Outcome | Reading allowed |
|---|---|
| N's change is inside its interval and the numerics | "In the flow in D the cap's share in r and d isn't seen; it is smaller than .." |
| N's change is outside | "In the flow in D leaving the cap out changes r by .. and d by .. ." Not: better, worse, needed or not needed; nor that the cap causes the miss |
| N or K doesn't settle with age, or a check E1 to E5 of `plan.md` fails | "no answer for this form"; nothing about the others |
| K's r and d | "With the same averages, direct interaction with G R gives r = .., d = .. in the flow in D." Not: a pass line, a ranking, or a reason to keep or drop a form |

**Expectation, written now.** N: d on Q1 and Q2 changes by less than 0.1, either sign; about one chance in three that N doesn't settle with age. K: I have no expectation I would defend, except that it misses Q2 by the lines of `plan.md`.

**Bound in every case.** Labels F-c and R4 beside each number; no form changed or proposed after this can use D as a test; C isn't used; no line of `plan.md` moves; form 1c's words stay as they are.

## For the judge
- Does question 2 fit the terms of the data at all? If not, strike K.
- Is "each form against the exact side only" enough to keep it from ranking?
- Is K a fair scale with its two-time average taken as G R?
