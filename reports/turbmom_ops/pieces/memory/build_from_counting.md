# Building with the counting demand (2026-12-25, by hand, unjudged, no number computed)

> **Judge: UNSOUND as written; the central equations survive** (`judge/version2_build_from_counting_derivation.md`, coordinator's branch). Corrected below, old wording struck through.
> **May be said:** "If the main flow moves the three-swirl correlation exactly, and there is no other loss, a thin, given, Gaussian slice of much larger swirls adds, to second order, E[l_a R1 + h.c.] to the equation of R and E[Λ_a T1] + (1/2)E[σ''(R1,R1)] to that of T, with R1 and T1 the closure's full first-order answers. For a constant
> straining gradient, a k^(-5/3) range and R strained for the same time, the σ'' term weakens the hand-down by 1.27 (t²/2) S:S and the T terms together by 3.65, average R held. For turning the σ'' term is zero. A loss that depends on R brings further terms of the same order."
> Not: that the demand alone fixes this, nor anything on swirls of like size, later times, a loss rate or a Ko.

**Ada's question:** which way of putting the main flow into a memory rule makes both counts agree at order slice times rest, for a rule with large swirls in it, like Henrike's form W? The demand, as corrected by the examiner, is on [this page](large_as_main_flow.md).
Seen before writing: the first numbers for W (Ko 1.56, skewness and weak shear missed). None is used.

**Short answer.** *If the main flow moves the three-swirl correlation exactly, the demand fixes what a much larger swirl must do, without a number, given also that there is no other loss, that T is an unknown of its own and that the slice is given in advance (ruling: "completely", by the demand alone, was too strong). W alone doesn't do it. For swirls of like size the demand says nothing, so it leaves many answers, and like size is where Ko is decided.*

## What the demand gives
Take pieces.md, rule 2, as given: T moves with the exact linear motion of the main flow, Λ_U on all three members, fed by σ(R). Let a slice a of large swirls be main flow for a moment. To first order in a, with its history, the small swirls answer:
- dR1/dt = L_U R1 + R1 L_U^H + l_a R + R l_a^H + X[T1],
- dT1/dt = Λ_U T1 + Λ_a T + σ'(R; R1),    σ' = the part of σ linear in R1 (σ is quadratic).
Second order, averaged over a, with E_a[R_a] = R: this is what the same slice must do when it is counted as turbulence:
 **in the equation of R:  + E_a[ l_a R1 + R1 l_a^H ]**
 **in the equation of T:  + E_a[ Λ_a T1 ] + (1/2) E_a[ σ''(R1, R1) ].**
In words: *the slice does work on the small swirls; it moves their joint correlation all three together; and it makes them lopsided in the same way at the same time, which feeds the correlation once more.*
The first T term is Route 1's shared wear. The second was missing in all my earlier pages and in every form tried so far, as far as I see. No loss of grip that belongs to one swirl is needed; the equations are complete only if there is none. The factors were checked in a small closure by the judge.

## Ways to put the main flow in, for form W
| Way | Large even gradient, both counts | Verdict by hand |
|---|---|---|
| **1.** Main flow left out of the memory (W as it stands) | Turning: turbulence count 0, since W ignores even stirrers; main-flow count 0, since R stays round. **Agrees.** Straining: the main-flow count still has (1/2) E[σ''(R1,R1)]; W has nothing for it. *That term isn't zero: 1.27 (judge)* | agrees for turning, not for straining. And it is blind to rotation on both sides: consistent and wrong, 17 rows hang on it |
| **2.** Exact main flow in T, W unchanged as loss | Turbulence count 0. Main-flow count: turning alone weakens the hand-down by 2.39 W:W (confirmed by the judge); straining by 1.06 and more | **fails.** Both parts weaken, in the judge's illustration too, so I see no cancelling |
| **3.** Main flow through W's own operator: U acts on the memory as C[U] with a partner, exactly as a stirrer does | ~~agrees by construction~~ **Wrong:** W is zero for every even gradient, so this is way 1 again, with the same miss in straining | also gives up exact motion: with little turbulence T no longer moves as the linear equations say. Breaks rule 2 |
| **4.** Exact main flow in T, **and the two T terms above for larger swirls**; W's loss may stay as an addition | turning: agrees. Straining: ~~agrees~~ **not as described:** the direct work must use the full R1, X[T1] included, and W's own loss changes with R1 | ~~the only one that meets both~~ **None of the four does, as described.** With both missing parts added, and no W, the central equations do |

~~W may stay in way 4 as a small extra.~~ **Withdrawn:** W's loss h depends on R. When a slice makes the small swirls lopsided, h changes, through stirrers of like size, and -E[h'(R1) T1] is of the same order as the rest, not x² smaller. So W can't be added for free.

**The numbers, all by the judge.** Fall of the hand-down, (t²/2) times, for a uniform constant gradient, S:S or W:W = 1, T = θσ, R strained for the same time:
| Term | straining | turning |
|---|---|---|
| shared wear, Λ_a² T | 1.06 | 2.39 |
| lopsided inside T1, then moved | 1.32 | 0 |
| lopsided twice, (1/2) σ''(R1,R1) | **1.27** | 0 |
| **sum, average R held** | **3.65** | **2.39** |

My question at the end of the page is answered: it weakens, and it is as large as the shared wear. The sum depends on the timing, the signs don't.

## Choices in way 4, counted
1. Rule 2 itself (exact main flow in T): given to all pieces, not chosen here.
2. **Where it stops.** The two terms hold for slices much larger than the small swirl. What takes over at like size: free.
3. **How long the slice lasts.** ~~The ladder ends, by the demand, for well separated sizes.~~ **Withdrawn.** For finitely many groups with wide gaps it ends at the largest, because of the gaps and rule 2, not because of the demand, and only if the slice's lifetime is known. It isn't: a slice is worn by swirls of its own size too. A continuous
 range has no gaps, and there the ladder isn't ended.
4. Averages: the slice Gaussian, its loss to the small swirls neglected, its history taken along the fluid's path.
5. *Missed at first (judge):* T as an unknown of its own; a separate function f for each term, X[T1] in the direct work included; whether R1 and T1 feel the whole effect of the rest (11 to 37% error in the examiner's case when a joint part was dropped).

## How many answers are left
**Many.** Multiply the two T terms by any function f(x) with f = 1 for x to zero, and a different one for each term if one likes. ~~Add any loss that falls faster than the even gradient's; every such rule passes.~~ (Wrong for a loss that depends on R.) Two examples: f = 1 at all sizes, which is Route 1 with the lopsided part added; and f = 1/(1 + x²). They differ exactly where most of the strain is: swirls at least
4 times larger supply 16% of it.
*If one dared* to use the demand at every size, f = 1 would follow, and the rule would be: T is the average over Gaussian stirrers of the exact motion of the three together with their lopsidedness. That isn't allowed: at like size the swirls act back on the slice, and the examiner calls such use unfair. It is a choice, and may be tried as one, by name.

## Does way 4 keep the other demands?
- *Still fluid, streaks, uniform carrying:* yes for the added terms, where each group moves by the exact equations and carries its slice along.
- *Energy:* yes. The T terms are symmetric in the three members. What E[l_a R1 + h.c.] gives the small swirls must be taken from the slice: the usual triad balance does that, the main-flow picture alone doesn't.
- *Averages stay possible, settling:* **not shown,** and the old trouble of exact motion in T (piece 2) is inherited. W's guarantee is lost, since it rests on a loss C^H C and nothing else.
- *Weak shear:* for **straining**, by a slice that outlasts the small swirls, R1 is the same closure's first-order answer to weak uniform strain. The bench's part C is that answer only if the memory doesn't change with the shear. A wrong C makes the wear by straining unreliable; a right C doesn't ensure it, since T1 enters too.
  The wear by **turning** has R1 = 0 and can't be seen in C. ~~One ties the other.~~

## Weakest points
The claim that every earlier form lacks the σ'' term is from reading, not from a search. The other weak points named here were settled by the ruling, two of them against me. **Work on this page stops here;** swirls of like size go to others.
