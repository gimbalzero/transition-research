# Lines added after reading the card (38bb87fc), before computing. Gideona, 2026-12-26
Expected beforehand from hand work, so not blind: L2's non-uniform and a > 1 cases, L3, L5 and L6. Not known: L4.
- **L1, (E):** own populations, one with viscosity and one with a mean shear that varies. Pass: account closed to 1e-6. Miss: (E) is wrong there.
- **L2, (B):** steady population; S weighted with a l³. Broken if the average S exceeds 2/(2-a) times the mean shear by more than 0.02. Where mean shear varies: mean shear of a patch is measured as S is (12 ∫yU dy/l³).
- **L3, section 2.3:** counts n >= 0 at finite size giving the asked stress to 1e-6, for two mean profiles with the same stress.
- **L4, (1a) with many sizes, made-up K** (seeds spread in size and place, a soft viscous cut). *Settles:* residual below 1e-8, two starts agree to 1e-4. *Log law comes out:* also y U' even within 10% over a factor of 5 in height, and moved by less than 5% when the viscous size is halved. *Sizes set by the cut:* more than half of the stress comes from sizes within 1.5 of the smallest that lives, or of the largest that fits. A made-up K can show that settling is possible or that it isn't automatic; never that the real K settles.
- **L5, form 2:** the card's steady energy line, inviscid, to 1e-6. Doubling every patch (C3 halves) may change nothing.
- **L6, (4):** the same assumption (swirls line up with the local gradient) applied to the momentum stress too. If a first-order term is missing from (4), "growth² = -Delta k²" stands only without it.
- **L7:** 4/35 and 8/35 by own integration, to 1e-3.
