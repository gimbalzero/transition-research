# Building with the counting demand (2026-12-25, by hand, unjudged, no number computed)

**Ada's question:** which way of putting the main flow into a memory rule makes both counts agree at order slice times rest, for a rule with large swirls in it, like Henrike's form W? The demand, as corrected by the examiner, is on [this page](large_as_main_flow.md).
Seen before writing: the first numbers for W (Ko 1.56, skewness and weak shear missed). None is used.

**Short answer.** *If the main flow moves the three-swirl correlation exactly, the demand fixes what a much larger swirl must do, completely and without a number. W alone doesn't do it. For swirls of like size the demand says nothing, so it leaves many answers, and like size is where Ko is decided.*

## What the demand gives
Take pieces.md, rule 2, as given: T moves with the exact linear motion of the main flow, Λ_U on all three members, fed by σ(R). Let a slice a of large swirls be main flow for a moment. To first order in a, with its history, the small swirls answer:
- dR1/dt = L_U R1 + R1 L_U^H + l_a R + R l_a^H + X[T1],
- dT1/dt = Λ_U T1 + Λ_a T + σ'(R; R1),    σ' = the part of σ linear in R1 (σ is quadratic).
Second order, averaged over a, with E_a[R_a] = R: this is what the same slice must do when it is counted as turbulence:
 **in the equation of R:  + E_a[ l_a R1 + R1 l_a^H ]**
 **in the equation of T:  + E_a[ Λ_a T1 ] + (1/2) E_a[ σ''(R1, R1) ].**
In words: *the slice does work on the small swirls; it moves their joint correlation all three together; and it makes them lopsided in the same way at the same time, which feeds the correlation once more.*
The first T term is Route 1's shared wear. The second was missing in all my earlier pages and in every form tried so far, as far as I see. **No loss of grip appears that belongs to one swirl.** With U = 0 the terms are those of the exact expansion and nothing is chosen in them.

## Ways to put the main flow in, for form W
| Way | Large even gradient, both counts | Verdict by hand |
|---|---|---|
| **1.** Main flow left out of the memory (W as it stands) | Turning: turbulence count 0, since W ignores even stirrers; main-flow count 0, since R stays round. **Agrees.** Straining: the main-flow count still has (1/2) E[σ''(R1,R1)]; W has nothing for it | agrees for turning, not for straining (unless the term happens to vanish, not checked). And it is blind to rotation on both sides: consistent and wrong, 17 rows hang on it |
| **2.** Exact main flow in T, W unchanged as loss | Turbulence count 0. Main-flow count: turning alone weakens the hand-down by 2.39 W:W (confirmed by the judge); straining by 1.06 and more | **fails.** Both parts weaken, in the judge's illustration too, so I see no cancelling |
| **3.** Main flow through W's own operator: U acts on the memory as C[U] with a partner, exactly as a stirrer does | agrees by construction | gives up exact motion: with little turbulence T no longer moves as the linear equations say. Breaks rule 2 |
| **4.** Exact main flow in T, **and the two T terms above for larger swirls**; W's loss may stay as an addition | agrees at leading order, straining and turning | **the only one of the four that meets both.** Then W isn't the memory any more but at most a correction |

Why W may stay in way 4: its loss from a stirrer of size ratio x = (small size)/(large size) is x² times that of the even gradient. The demand checks the leading order only and can't see it. It neither asks for W nor forbids it.

## Choices in way 4, counted
1. Rule 2 itself (exact main flow in T): given to all pieces, not chosen here.
2. **Where it stops.** The two terms hold for slices much larger than the small swirl. What takes over at like size: free.
3. **How long the slice lasts.** Its two-time statistics come from the closure itself. For the slice, still larger swirls are main flow, so its history is taken in each of their groups. That runs up to the largest size and ends there. **So for well separated sizes the ladder ends, and by the demand, not by a cut.** For like sizes three still need four.
4. Averages: the slice Gaussian, its loss to the small swirls neglected.
No number in 1, 3 and 4. In 2 there is a whole function.

## How many answers are left
**Many.** Multiply the two T terms by any function f(x) with f = 1 for x to zero, and add any loss that falls faster than the even gradient's. Every such rule passes. Two examples: f = 1 at all sizes, which is Route 1 with the lopsided part added; and f = 1/(1 + x²). They differ exactly where most of the strain is: swirls at least
4 times larger supply 16% of it.
*If one dared* to use the demand at every size, f = 1 would follow, and the rule would be: T is the average over Gaussian stirrers of the exact motion of the three together with their lopsidedness. That isn't allowed: at like size the swirls act back on the slice, and the examiner calls such use unfair. It is a choice, and may be tried as one, by name.

## Does way 4 keep the other demands?
- *Still fluid, streaks, uniform carrying:* yes for the added terms, where each group moves by the exact equations and carries its slice along.
- *Energy:* yes. The T terms are symmetric in the three members. What E[l_a R1 + h.c.] gives the small swirls must be taken from the slice: the usual triad balance does that, the main-flow picture alone doesn't.
- *Averages stay possible, settling:* **not shown,** and the old trouble of exact motion in T (piece 2) is inherited. W's guarantee is lost, since it rests on a loss C^H C and nothing else.
- *Weak shear:* R1 for a very large slice **is** the first-order answer to weak shear, the bench's part C. So a rule that gets C wrong also gets its large swirls' wear wrong. That ties two of our tests together, and is the most useful by-product I see.

## Weakest points
The claim that every earlier form lacks the σ'' term is from reading, not from a search. That way 1 fails for straining rests on a term I haven't evaluated. "W is x² smaller" compares squares of rates for one stirrer of given gradient.
**What I would test first:** whether (1/2) E[σ''(R1,R1)] weakens or strengthens the hand-down for a uniform straining gradient. The judge's 2.29 against 1.06 suggests that it is as large as the shared wear itself. By somebody else.
