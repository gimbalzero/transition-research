EXAMINER REPORT  mode=EXAMINE  commit=75e12a4d09e83fccfe9646cb100629906596c26d
Dagrun, on paper, stage of seeds. No measured number used; 0 wall-flow solves; no closed file opened; nothing in the repository changed. No lines were committed beforehand beyond D1-D10. I read the judge's strength test (as pointed), which already calls 4.C and 5.1 blind as written, so my D7 there is not independent.

**Result:** no core is declared dead. 5.1 and 5.2 fail D1 and D4 as written. Several "blind" rules on D7 contain a closure with c set to 1.

## Failures (algebra, core or wording, cost of repair)

**5.1 span tension**
- **D1.** Laminar Couette, U=Sy: the seed's own formula gives σ_xy = S²y(2H−y)⟨..⟩, which varies with y, so it is not a solution at any speed. It strains the core, since laminar flow stretches spans too. Repair: an onset rule with ν, a new central piece.
- **D4.** −uv ∝ y¹. The same formula shows it; numerically on U=ln(1+y) the exponent is 0.985, then 0.996. It hits the weight da db/L², not the core: a weight vanishing like a² at the wall end would give y³, but would then be chosen by this demand.
- **D7.** A mean-only tension Δ|Δ|h, written for c=1. With w=cu' it would be Δ|Δ|h/c² (giving κ/c), but nothing in the seed puts c there. Repair needs a swirl equation.

**5.2 doubling journeys**
- **D1.** Journeys end in any shear (the addendum says so). Core strain: coasting "under mean forces only" holds no ν.
- **D4.** Near the wall w=Sy/(1+√2) and m∝w, so σ_xy = w²⟨|n_y|√(1+n_x²)⟩/2 ∝ y². Integrating the journeys gives exponent 2.00. It hits coasting without pressure or continuity. Repair: add them, a new ingredient in the journey.
- **D7.** "Ends at twice the thrown energy" stands for the other swirls' action with no c. Blind as written.

**2.2 drift speeds, D2.** System rotation is uniform, so d(2Ω−U')/dy = −U'' and it does not change the gradient that pseudomomentum is measured against. The stated route does nothing. Wording; repair needs oblique (3-D) swirls, a further equation.

**2.3 correlation matrix, D3.** Under U→U+V the matrix is (U+V)(U+V)ᵀ+Σ. Its top eigenvector is not the old one plus V unless Σ is aligned suitably, and it is not even U before the shift. This hits the first half of the core ("the mean is the outsized eigenvalue") but not the edge claim. Repair: carry (1,u) with the mean as first moment, which gives up "there is no split". I leave the core standing on the edge claim; a strict reading of "no split" as core would be contradicted by D3.

**4.D touching eyes, D2.** For the two-dimensional spanwise-uniform eye, Coriolis is a pure pressure gradient, so rotation does not change "the vorticity that makes the eye". Wording; oblique eyes add a choice of angle.

## Algebra of 5.1 and 5.2

**5.1**
- Confirmed: the angular factor 16/(105π); σ_xy/k = 32/(21π); I converges (7.212); the h formula with rotation; the pipe's A·B; |σ_xy| ≤ k always.
- **Wrong: "σ_xy(Ω) = σ_xy(S−Ω)".** The angular weight n_x²|n_x n_y| (from A·B ∝ 1/n_y²) is not symmetric under x↔y. σ(0)/σ(S) = 2.00 by quadrature and by Monte Carlo; σ(0.2S)=0.055 against σ(0.8S)=0.034.
- Full-tensor realisability is not guaranteed in general: the bound is (4/3)k against (2/3)k needed. It holds in the flat-wall log region.

**5.2**
- Confirmed: the wall rule; the invariant m_y² + 2Ω/(2Ω−S) m_x²; the window −1/2<Ω/S<1 (by hand); k = (11/18)w² (also sampled, 0.612).
- The channel w jumps at y=H/2 (the addendum says so). Whether momentum balance then has a solution was not tested.

## Table
P passes; F fails as written; CT can't tell; P* passes once c is restored in a closure written for c=1. D9 is the number of unforced choices I count, a lower bound where there is no equation.

| Seed | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1.3 kicks, wake drag | CT | P | P | CT | CT | CT | CT | P | 4 | P |
| 1.4 invariants of paths | P | P | P | CT | CT | CT | CT | P | 4 | P |
| 2.2 drift speed | CT | F | P | CT | CT | CT | CT | CT | 5 | P |
| 2.3 correlation matrix | P | P | F | P | P | CT | P | P | 3 | P |
| 2.4 saturated swirls | CT | P | P | CT | CT | CT | P* | P | 4 | P |
| 3.2 stacked eyes | CT | CT | P | CT | CT | CT | P* | P | 5 | P |
| 3.4 pseudomomentum ledger | CT | P | P | CT | CT | CT | P* | P | 5 | P |
| 4.C balls | CT | CT | P | CT | P (averages only) | CT | F | P | 5 | P |
| 4.D touching eyes | CT | F | P | CT | CT | CT | P* | P | 4-5 | P |
| 5.1 span tension | F | P | P | F | CT | CT | F | P | 5 | P |
| 5.2 journeys | F | P | P | F | P (averages only) | CT | F | P | 5 | P |

**Notes on the CT and P* entries**
- **P* (2.4, 3.2, 4.D, 3.4).** Folding, eye width or breaking is the swirl's own nonlinearity. With c: half-width 2√(cψ/S), so ψ=Sy²/(4c), and the flux (Sy/c)² gives κ∝1/c. Breaking likewise: c|∂u'/∂y| ~ U'. It holds only if that is what closes the eye, not a passive tracer's eye. It is a scaling, not a derivation.
- **D4 for 3.2 and 4.D.** The stated size scaling gives flux ∝ y². Stress taken from the waves' own no-slip velocity fields would give y³ by continuity. The seeds do not say which. 2.4 is the same.
- **4.C D1.** "Viscous cost of one turnover" is ambiguous. With the ball's own speed, q² = E − kνq/r has a positive root for any shear, so there is no onset and D1 fails. With the released speed √(2E) there is an onset. This is an unlisted choice.
- **4.C D2.** Mixing "mean momentum U" releases the same energy at any Ω. Absolute momentum U−2Ωy would not. The seed does not say which.
- **4.C D4.** It depends on the ball's inner velocity field. A uniform flux inside each ball gives y²; a real vortex field may give y³.
- **D6.** All CT: most have no swirl-on-swirl term by size to test. In 1.3, a large slow swirl entering as a random "kick" would spread a small one instead of carrying it, the thing to check first.

**Not among D1-D10, but found**
- A steady inviscid cat's eye, ψ=Sy²/2 + a cos kx, has u'=0 and therefore zero uv. 3.2 and 4.D need a tilt or phase they do not supply, or they carry no stress.
- 2.3's edge as worded is met by every flow: the momentum equation itself is a zero-variance combination of motion and force. Laminar flow sits on the edge at every speed.
- 2.2's pseudomomentum is singular where the mean vorticity gradient vanishes (plane Couette profiles can have this).

## No core failure, fewest unforced choices first
All eleven have no exact contradiction of the core (2.3 with the reservation above). The order below is by my D9 count. The counts are judgement, and ties are real.
1. **2.3 (3):** matrix order, which zero-variance combination, which edge point. Exactness gives D1, D4, D5 and D7. It needs the mean repair and a non-trivial edge.
2. **1.3, 1.4, 2.4 (4):**
   - 1.3: noise grain, spectrum, truncation, which fixed point.
   - 1.4: gain, loss, population over paths, large paths and walls. The level is undetermined without a nonlinear loss.
   - 2.4: swirl shape and tilt, fold threshold, count, filled fraction.
3. **4.D (4-5), then 2.2, 3.2, 3.4, 4.C (5):**
   - 4.D: phases, packing, k∼1/y, angle.
   - 2.2: equation for c, handover law, amplitude, zero-gradient treatment.
   - 3.2: phase, k(y), packing, speed distribution, angle.
   - 3.4: birth rate, birth spectrum, breaking threshold, amount cut, large rays.
   - 4.C: count constant, ball shape, complete mixing, cost speed, momentum mixed.
4. **5.1, 5.2 (5, with written equations and failures of form):**
   - 5.1: weight, overall factor and measure, Δ|Δ|, share h, straight spans.
   - 5.2: energy factor 2, distance factor 2, the throw clauses, direction weighting, no pressure or ν.

## Two to grow, for difference
- **2.3:** no picture of swirls and everything exact. It teaches whether any condition besides the equations selects turbulence, and it meets the trivial-edge and D3 problems at once.
- **3.2 (with 4.D):** one concrete object whose size comes from room and which appears to feel c. Its exam is sharp: derive the eye's stress and phase, then check rotation and the wall exponent.
- 4.C is the alternative if a computable equation soon is wanted, after D1, D2 and D4 are settled on paper.

**Lab book entry.** Question: what do D1-D10 do to these seeds? Outcome (examiner's reading, on paper): 5.1 and 5.2 fail laminar and wall limits as written; 5.1's rotation symmetry is wrong. What broke: stresses built from mean-only rules with no ν. Taught: check where c hides in a geometric condition before calling a rule blind.

**Not checked:** papers, novelty, existence or uniqueness of any solution, pipe algebra of 5.2, the addendum's census and catchment seeds (not listed), 1.1 and other unlisted seeds. The D7 P* entries are scaling arguments only. My scratch directory was removed; the shared `exam` folder was left.
