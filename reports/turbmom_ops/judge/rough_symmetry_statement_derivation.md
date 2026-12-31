**Section 1: SOUND WITH LIMITS.** The turning argument is right; what is drawn from it (smooth wall, three things, onset) is not proved.
**Section 4, conclusions: SOUND WITH LIMITS.** The numbers and the missed mark are fairly reported; three readings must be narrowed.

JUDGE REPORT  mode=DERIVATION  item=spectrum_inertia.md, sections 1 and 4  commit=9e4b46a6

FINDINGS
1. **[limits] Equal depths for mean and cross-flow: correct.** Isotropy gives V = F(|S|) S/|S|, so the cross-flow depth is F/S at any height, inertia included. It is exact only under an unbounded straight profile with a uniform shear held long enough.
   - "Steady" is stricter than needed: a unique long-time mean is enough, if the turn is slow against any shedding.
   - Handedness would only add a sideways part; the equality survives it.
   - A single surface qualifies only if a swirl covers many correlation lengths of it.
2. **[limits] Regular arrays are excluded.** They pass in slow flow and fail with inertia. My calculation, page's kernel, two equal waves at right angles, shear on axis:

   | R | 0.01 | 1 | 10 | 100 |
   |---|---|---|---|---|
   | mean depth | 1.500 | 1.556 | 1.877 | 2.737 |
   | cross-flow depth | 1.500 | 1.504 | 1.571 | 1.829 |

   A hexagonal set differs too (1.868 and 1.930 at R = 10). For sand and grit, evenness is an assumption.
3. **[limits] F'(S) is right** for small, slow, uniform changes. Finite changes also shift the mean depth, through F'' and F' - F/S.
4. **[decides] "A smooth wall moved down" does not follow.** Two equal depths are not a smooth wall. That also needs the same depth for streamwise changes, which the page denies, and no flow through the shifted plane. "No extra drag" further assumes that turbulence feels only these depths. The wall moves down from the crests, but **up** from the mean height, section 2's origin.
5. **[limits] The three things are not complete as worded.** Unnamed, or only assumed away: several states or shedding; finding 3's mean shift; depth driven by gradients of pressure or shear; surface patches as large as the swirls; mean-profile curvature and finite k/H. Some fit a broad reading of "too small or too quick". That any of the three *raises* the drag is not derived.
6. **[decides] The onset sentence is only a possibility.**
   - Near-wall swirls have fixed sizes in viscous units (from memory). For one shape, elements/swirls is then the elements' Reynolds number times a constant, so the contrast is empty.
   - F' - F/S depends on shape and that Reynolds number alone, with no threshold: a route of the kind the sentence denies.
   - The page does label it "a claim to be tested". The title's "why an even rough wall starts late" is not earned; only the absence of a term linear in k+ is shown.
7. **[limits] R below 10 "close to slow flow": too generous.** At R = 10, M is 38% above slow flow at 0 degrees and 24% at 45. R dM/dR is already 0.46 against M = 2.75. At R = 1 the excess is 6% and 3%.
8. **[limits] "Slow" is in doubt there too.** A wave adjusts in about 1/(nu k²), which is R in wall units. With near-wall frequencies near 0.07 (from memory), the product is about 0.7 at R = 10. Inertia and unsteadiness arrive together.
9. **[limits] "The part that can raise it, F' - F/S" is too narrow:** section 1 names two more. Its formula is correct for low, isotropic surfaces.
10. **[minor] The missed mark is fairly read.** It stays missed, and later exponents are labelled after the fact. Wall-layer scaling gives R^(1/3), and M/R^(1/3) levels off (0.742 at 10^6, 0.737 at 10^7). The law looks right; the marked range was too low.
11. **[minor]** The table also needs heights well below the thin layer at large R, not only low slope.

**What I ran.** The committed script reproduces its log exactly. My own solution (Airy functions, finite differences) agrees with M to four decimals for R = 0.1 to 10000 at 0 and 45 degrees. I re-derived section 2 by hand and found no error.

**Literature (from memory, not searched).** Drag from the difference between mean and cross-flow depths: Bechert & Bartenwerfer 1989; Luchini, Manzo & Pozzi 1991. Separate origins per velocity component: García-Mayoral and co-workers. Slip conditions with inertia: Zampogna, Magnaudet & Bottaro 2019. The turning step is the usual secant/tangent property of an isotropic law. I don't recall it stated for rough walls, which is no evidence of novelty.

WHAT IT MAY CLAIM
- "For a surface statistically the same in all directions, under an unbounded uniform shear with a unique mean state, a slow, uniform cross-flow shear feels the same depth as the mean shear, F/S, at any height and with inertia. A small, slow change of the streamwise shear feels F'(S)."
- "In that limit, a difference between mean and cross-flow depth is ruled out as a cause of extra drag. Regular arrays are not covered."
- "For low isotropic surfaces F' - F/S = ∫ E |k| R dM/dR d²k, positive in the computed range."

WHAT IT MAY NOT CLAIM
- That such a wall is, or acts as, a smooth wall moved down.
- That exactly three things are left, or that any of them raises the drag.
- That the onset is a ratio of sizes rather than a Reynolds number, or that late onset is explained. Allowed: "The onset may depend on the size of elements relative to swirls; this is not derived."
- That R below 10 is close to slow flow.
- Novelty, an onset value or a roughness function.

NOT CHECKED: the literature; steep surfaces; real grain maps; what F' - F/S does to turbulence; results above R = 10000 with my own solver.
