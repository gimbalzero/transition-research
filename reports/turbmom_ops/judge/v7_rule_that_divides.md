JUDGE REPORT  mode=DERIVATION and AUDIT  item=`v7 rule that divides, page section 12`  commit=cd82d6376af15be720877a5e78f9cc91438cde4f  (Solrun, 29 December 2026)

# VERDICT: DERIVATION: SOUND WITH LIMITS for the algebra; UNSOUND as worded for "a common ride of any law", "set aside for wide flows" and "an uneven ride sits in pairs that change waves". AUDIT: UPHELD WITH LIMITS (logs and both line calls stand)

One sentence: the rule, its second order and the three logs are right; the three wider statements go beyond what is shown, and one is false.

[H] by hand, [K] own program, [R] rerun of theirs. Own programs and logs: `push/v7-kept-and-dropped/judge4/` (copy `.py.txt` to `.py` to run).

## Claims
| # | Claim | Ruling |
|---|---|---|
| 1 | Only (4) passes both demands; exact for both | **Uniqueness SOUND; "of any law" FALSE** |
| 2 | n > 3: Gaussian ride only | **SOUND** |
| 3 | Right to second order, first miss fourth | **SOUND WITH LIMITS** |
| 4 | In a wide box C_kp tends to c_k c_p | **SOUND WITH LIMITS at second order; NOT SHOWN as stated** |
| 5 | Program, logs, HOLDS, BORNE OUT | **UPHELD WITH LIMITS** |
| 6 | (4) set aside for wide flows | **Line applied correctly; "wide flows" NOT UPHELD as a finding** |
| 7 | Uneven ride sits in moving pairs, as dear as trios | **NOT SHOWN** |

## FINDINGS (most serious first)

**1. [decides claim 1] A common ride of any law does not cancel.** (page.md:286, :292.) With k + p + q = 0 the factor of C_kp is chi(k+p) = chi(-q), the *conjugate* of chi(q), not chi(q). So (4) over the true Theta under a ride is the product over legs of chi(-k)/chi(k). It is 1 when the ride's law is the same forwards and backwards about its mean (Gaussian, any symmetric law, any fixed speed), and not otherwise [H]. A two-valued skewed ride (V = 2 one time in three, -1 otherwise), legs (1, 2, -3), a = .3: ratio .67 - .75i, exact 1 (`ride.py`) [K]. The first miss is in the ride's third cumulant, times k p q. So "exact for a common ride of any law, no number" must read "of any law symmetric about its mean". The six equations for six powers are right (r = 1, s = -1), but they rest on the same substitution: for a skewed ride *no* product of powers of c and C passes both. Conjugated averages are outside the family, and nothing forces the family.

**2. [decides claim 4 and the words "wide flows"] More partners alone don't remove the product's miss.** The page's second net differs in two ways: finer short waves, and the four long waves gone. I ran it with the same four long waves kept (`match.py`, own draws, 6000 a half) [K]:

| mean Theta = .5, product's rms miss | small net | fine net, same four long waves | fine net, every size widened |
|---|---|---|---|
| s² = 0 | .056 | .022 | not run |
| s² = 4 | .019 | **.020** | .003 |

Mean C/(cc) - 1 at s² = 4: +.013, +.015, +.002. Trios per band wave: 9.5, 27.5 on the first two. So with a few strong long waves (an uneven ride) the product doesn't approach (4) as partners multiply; it does when the long waves multiply too, or when they are empty. "Only merging and swapping bring two legs back" is a second-order count and is right there [H, K]; the miss that stays is beyond second order, and I did not identify its mechanism. The page never measured C_kp at all, only Theta. The sentence for others (page.md:15, "in a small box the product looks worse than it is in a wide one") holds only for a box widened at every size.

**3. [decides claim 7] The one uneven ride run here is held by pairs in place.** In the s² = 4 cells (4) misses by nothing above noise on both nets (-.0004, +.0005 at .5), while the product misses by .02. Whatever the four long waves do that the product lacks, C_kp *in place* carries it, to these ages (Theta >= .47). "It sits between different pairs, where (4) doesn't look" (page.md, section 12) is by hand and nothing here shows it. An uneven ride also moves single swirls to other waves. The cost has no count on the page: a moved pair carries (k, p, d), more than a trio unless d is restricted, and "form W's count" was made for another object.

**4. [limits claims 3 and 6] What "second order" assumes.** Confirmed exactly: the second derivative in age of (4) equals Theta's to 1e-15 on nets of 26 to 444 waves at equal energies, degenerate trios too (`second.py`, `degen.py`) [K]. The reason: with Gaussian zeroth order, linking all three legs takes four couplings, so (4) misses at fourth order [H]. The page's one line ("the push on a trio is a sum over its legs") doesn't say Gaussian. **In a flow with a mean exchange it need not hold:** as a grows, Theta tends to |<u_k u_p u_q>|² over its value at age 0, which is not zero there, while every C_kp/c_k on the right of (4) goes to nothing. That is second order in the coupling, and no average of one or two swirls holds it [H]. The exchange is what the project is after.

**5. [limits claim 5] Small faults in the text.** All three logs replay identically [R]. Lines c3094bb precede results add21ed; the wide lines precede `dividing_wide.log`. HOLDS (.0014/.055, .0010/.012, -.0010/.019) and BORNE OUT (.023 <= .028) are right by the lines. But:
- Where the log shows -0.0010 or -0.0011 for (4) (s² = 4, and the whole wide run) the cross-half product is negative: noise floor. The table's ".001" and "stays at .001" are not measured values.
- "The four longest, |k|² = 1" are in fact |k|² = 1 and 2.
- Trios with two equal legs (2 of 84) are left out without saying.
- "Four times the trios a wave" is 2.9 (9.5 to 27.5).
- The program was pushed with its first results, not with the lines; its choices (leaving out, noise removal) can't be shown to have come first.

**6. [limits] Late ages.** "Positive type unknown, nonsense where c passes zero" is owned, and it happens here (`late.py`, 8000 draws) [K]. s² = 0: c falls to -.11 from about age 3; s² = 4: from age .8. Once legs have |c| < .1 the estimated (4) runs away (median miss .06 to 1.5, worst 1000), though Theta itself is then near zero. Noise in c is about .01, so whether the exact ratio stays finite isn't known. As estimated, it can't be integrated over all ages.

## Open questions
- **Is the comparison with the plain product fair?** As a diagnosis, yes: both use the flow's own averages. But (4) is handed three measured functions per trio to give one; the product uses one a swirl, and shares them.
- **What do exchange and energies feel?** Integral of Theta to Theta = .5, mean over trios, product: s² = 0 +2.6% (rms 3.2%) small, +1.0% (1.4%) fine; s² = 4 -0.4% (1.0%) small. (4): under .05%, rms under .5% [K]. Nobody ran a closure, so nothing is known about energies or stress. Ages past .5 not counted.
- **A version between pairs and trios?** Each pair (k, p) belongs to exactly one closed trio. So (4) replaces one unknown of a trio by three of the same number: it was never smaller, wide or not. That is a firmer reason to leave it as a closure than claim 4. "I have no smaller version" reports the author; the page shows no argument that none exists. I looked for none.
- **Late ages:** finding 6.

## Choices
Owned: products of powers, independent ride, equal energies, level .5, diagnosis with measured c and C. Not owned: a ride law symmetric about its mean; unconjugated averages only; Gaussian start as the ground of second order; degenerate trios out; the second net dropping the long waves is named but its effect was not tested.

## WHAT THE RESULT MAY CLAIM
- Among products of powers of c_i and C_ij only (4) can pass strangers and a common ride; it does for rides symmetric about their mean.
- From an independent Gaussian start it is right to second order in the coupling.
- On these plane Euler nets, to mean Theta .3 (small) and .5 (fine), (4) is within noise (about .002); the product misses by .007 to .061.
- With partners multiplied *at every size* the product's miss falls fast. So it does with the long waves empty.
- (4) is no closure and no reduction in the number of unknowns.

## WHAT IT MAY NOT CLAIM
- Exactness for a ride of any law.
- That (4) is useless for wide flows, or that many partners alone make the product enough.
- That an uneven ride sits in pairs that change waves, or what following them costs.
- Right to second order in a developed flow with exchange.
- Anything on energies, stress, walls, viscosity, shear, stirring, three dimensions.

## NOT CHECKED
Novelty and the source of the formula; positive type; a finer step or more draws for my own nets (their half step moves nothing to four digits); the fine net with every size widened at s² = 0; between-wall counts; a proof of claim 2 beyond n = 4 (there, continuity forces the log of chi to be quadratic plus linear [H]; two non-Gaussian symmetric laws fail by number [K]). No closed file opened, no wall flow solved, nothing refused.
