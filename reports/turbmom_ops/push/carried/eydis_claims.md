# What could be claimed about the large swirls together? (Eydis, 30 December 2026; half a page asked for by Ada)
**HINT, by hand, unjudged. No equations of a new form.** Marit's page unread. Follows section 2 of [eydis.md](eydis.md): some claim on the joint law is needed.

**First, the tied flows aren't only made up.** In an endless flow whose far places are strangers, any *few* waves become Gaussian strangers, whatever the flow is like at a place. [Kraichnan & Chen 1989](https://digital.library.unt.edu/ark:/67531/metadc1184741/) say it of "any small net of Fourier modes ... whatever the departure from Gaussian statistics in x-space" (scan, spelling mended). What carries and strains a small swirl is the sum of *all* large waves at its place. So two flows can agree on every small group of waves and differ in just that sum. **A wide box is a reason for strangers among few waves, and no reason at all for a Gaussian sum.** Groups of waves can't see it; a law at a place can.

**Cost if false,** read from (1) there. For weak turning, T loses s²/g² on average and gets back < s⁴ >/g⁴. So a wrong law of the sum costs (F - 3) (< s² >/g²)² of the exchange, F the sum's fourth average over its second squared. At < s² > = g² Gaussian against two-valued is .656 against .500, about a quarter.

| | Claim in words | Reason a fluid might give | Wrong if | Cost if wrong |
|---|---|---|---|---|
| 1 | *Large swirls are strangers to each other.* | many weak trios | they share a pattern or a past, as a streak and its rolls do; or by the paragraph above | as above; no power of size |
| 2 | *Their sum at a place is Gaussian.* | many contributions of like strength | few carry most of it; gradients come in bursts | as above |
| 3 | *A small swirl feels large ones only through the speed and gradient at its place.* The speed then drops out exactly. | it is small beside them | sizes are alike | a power of (small size / large size) for each large one: computable. For like sizes order one |
| 4 | *What it feels is the gradient's history along its path, and that has a law of its own.* | the law is eight numbers in time, not all waves | the law needs the pressure of the whole flow (it does) | the claim then moves into that law: version 6's ground |
| 5 | *Each size feels the next larger one's gradient; still larger ones only carry it.* | gradients grow towards small sizes | large gradients last longer and add up; or mean shear is strong | a share that falls size by size; the step between "next" and "larger" is a dial unless taken to zero. Version 5's ground, not developed here |
| 6 | *Large swirls stand still for as long as a small one lives.* | they are slower | sizes are alike | the ratio of the two lifetimes |
| 7 | *Between walls the large ones are one kind of pattern, streak and rolls, with one strength.* | walls and shear pick shapes | several kinds live side by side; away from walls | unknown. Version 4's ground |
| 8 | *The joint law is the likeliest one with the known averages.* | none from the fluid | - | it is 2 again, or it needs a ruler: idle |

**How they stand to each other.** 3 is the only one whose error shrinks by itself with size. 3 makes the ride exact for any law, and leaves the gradient at a place. Then one of 2, 4 or 5 is still needed for that gradient. 1 and 8 don't reach the sum. 6 isn't needed if the state is held.
**My order, for its reasons and not for any result:** 3, then 4. 3 says how wrong it is; 4 asks for the law where it lives, at a place and not in waves.
**The hard spot is the same for all:** swirls of like size, where 3 costs order one and nothing here helps.
**Not checked:** papers beyond the one quoted; whether F for a fluid's gradients is far from 3 (known in print to grow at small sizes, from memory; no number taken).

## What each claim would let a rule with memories do that pairs can't (added after the ruling, 30 December; HINT, unjudged)
**The point.** Pairs average each leg of a trio apart and multiply. But the legs are carried by the *same* large swirls. With exact single memories the product is right only if one leg is turned. Two legs turned by one frozen swirl, losses 1 in all (`eydis_memory_check.py.txt`): exact .719, legs apart .546 (Gaussian). So a rule needs the memory of the whole trio. The claims say how to build it.

| | With memories, the claim allows | Still missing |
|---|---|---|
| 1 strangers | the trio's memory as a product over *large swirls*, all three legs together, in place of a product over legs. The ride drops out | order of turnings that don't commute (strain); the law of each |
| 2 Gaussian sum | the trio's memory from pair averages alone: single legs' losses plus the terms *between* legs. For a ride these cancel to nothing, as they must | strain in closed form beyond second order; feeding from bursts |
| 3 speed and gradient at a place | take the speed out exactly; all three legs then share *one* gradient's history, and their motion in it is known exactly. One average over one matrix in time, not over all waves | that history's law; like sizes |
| 4 a law for the gradient | closes 3: the rule can compute what it was told | the pressure (version 6) |
| 5 next size only | 3 with one gradient a step | the step (version 5) |
| 6 large ones stand still | **read the law off the memory itself:** one leg's memory is < cos st >, which holds the whole law of s. Then < cos² st > = (1 + < cos 2st >)/2: .719, exact. **It needs a claim after all: that the *same* swirl turns both legs** | what is shared between legs; turnings that don't commute; a decaying memory mixes law and loss |
| 7 one pattern | the trio's exact motion in the pattern, averaged over its strength | what else is there |
| 8 likeliest | nothing beyond 2 | |

**What I take from it.** (i) 2 is the cheapest: it needs no more than pairs hold, and mends the ride. Its terms between legs are what pairs leave out. *It isn't new:* the trio kept whole is in our record (`../riding-pairs/`, form W), without an end of memory at strong exchange and without proof of possible averages. (ii) **Corrected the same evening:** a single memory holds the law of what turns *that* leg, and not what the legs share. Two strangers with the same law, one a leg, leave both single memories unchanged, and then .546 is right and .719 wrong. Our record has this as a proof for rides: three legs' own two-time averages can't tell a common ride from three separate ones (`../../judge/push_pairs_high_speed_derivation.md`). So the law can't be read off single memories alone; a memory of the whole trio, or a claim on what is shared, is needed. For a uniform ride the claim is no guess, since all legs ride alike. (iii) Like sizes stay open in every line.

