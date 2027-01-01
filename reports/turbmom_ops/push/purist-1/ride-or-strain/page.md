# Ride or strain: much is left when the ride is taken out (Vivienne, 31 December 2026)
**JUDGED with limits (Berengaria, 1 January 2027, [report](../../../judge/purist_1_straining_and_paths_audit.md); it binds where the page says more).** The pairings 36, 260, 130 are right. .88 is the size of a pairing by a measure nothing forces (half, against the nested one alone), not a measured loss in a flow with random signs.
Lines pushed at 11a0b246 before the strain number was solved: [lines.md](lines.md). Exact algebra: [strain.py.txt](strain.py.txt), [strain.txt](strain.txt). **Unjudged; about the start of a memory only; no flow run.**

## The answer
**When two long motions strain the same small swirl, the part that random signs destroy is about as large as in the ride: Q = .88, where the ride has 1.** By the line (.5 or more): **much is left.**

| What the long waves do to the small swirl | uncrossed A B B A, A A B B | crossed A B A B | Q | crossed share of c4 |
|---|---|---|---|---|
| carry it (ride; free check, passed) | 1, 1 | 1 | 1 | 1/3 |
| **strain it, whole gradient, read at the moving particle** | 260, 36 | **130** | **.88** | **.31** |
| stretching part alone | 55, 1 | 32.5 | 1.16 | .37 |
| turning part alone | 75, 25 | 12.5 | .25 | .11 |

```mermaid
flowchart LR
  T["What random signs destroy<br/>between long and small"] --> R["Ride: cured by reading<br/>along the fluid's paths"]
  T --> G["Strain: not cured by that.<br/>Mostly the stretching"]
```
Turning alone loses little; stretching loses most. *Known in part:* the ride's own miss of pairs is old (Kraichnan); T0764 left "strain" open.

## Checks
- Ride: random signs with D long waves give c4/c2^2 = 2 + 1/D, between the exact 3 and the pairs' 2.
- Strain: c2 = 6.01 +- .01 and c4 = 429.7 +- 4.3 by integrating the ray equations for 400,000 random gradients, step taken to 0; exact 6 and 426. This checks the sum of the three pairings; the split between them comes from one program only.

## What it doesn't say
1. **Only the start.** c4 is the t^4 term. How much of a memory's whole length this makes isn't known; the ring showed today that a start can mislead ([what ends a memory](../what-ends-a-memory/page.md)).
2. **C isn't normalised.** Stretching makes the small swirl stronger as well, so its C holds growth, not just forgetting. The comparison of pairings is fair, "memory lost" would be too strong a word.
3. Long waves are steady and Gaussian here, and much larger than the small swirl. Real ones move, and the pairs' miss is also made among swirls of like size.
4. That random signs destroy it doesn't show that a pair equation read along paths (Kaneda, 2.2) drops it too. I expect so, since it holds no crossed term, but haven't checked it. **This is the next thing to settle**; if 2.2 holds it, nothing new is left.
5. Nothing on the longest roll or its stress.

## The claim this opens (words only, no number yet)
**Closures lose the place, in straining as in carrying: two long motions stretching one small swirl do so together, and a closure lets them do it as strangers.** It becomes a claim when it predicts how much a flow and its twin differ in something that isn't a start, along the paths.

**Free choices:** steady Gaussian long waves; the isotropic average of G (forced for a round field); reading c4 (the first order where the three differ: forced); lines .5 and .15 (nothing).
**Ledger:** new line Vivienne-1231-3.

## Lab book entry (for Ada to enter)
**Ride or strain? (Vivienne, with Ada's split, 31 December 2026).** **Question.** Of what random trio signs destroy between long and small waves, how much is left after the ride? **Reasoning.** Four actions of long waves, three pairings; signs kill the crossed one. Rays with a uniform random gradient at the moving particle give all three exactly. **Outcome.** Unjudged. Crossed over uncrossed .88 (ride 1), line .5: much is left; stretching carries it, turning hardly. **What it taught.** Reading along paths can't mend all that is lost between sizes, at least at the start.
