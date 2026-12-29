LINES  six cards  (Jofrid)  commit=23e0e0c

Written before any test is run; hand algebra only.

## 0. Common to all

**Step 0, before any net.** One trio, A=(1,−.3,−.7), losses (5,1,1), one swirl stirred, two not (each choice in turn), exact draws. The program must reproduce dT/dt = L T + Σ A_a<u_j²u_k²> within its noise. A form that gives numbers is run here first, with the *whole table* of averages up to four ("not supplied" if it gives none) and unknowns taken against given.

**Common test (carrying).** Plane flow, box 2π, vorticity. Small waves 5≤|k|≤8, their exact couplings among themselves, nothing outside kept. Losses |k|²/42 (about 1 at |k|=6.5). White stirring on 5≤|k|≤6 only (the rest unstirred), power set so that the carrier-free rms vorticity is about 1. Settle 10 time units with no carrier; carrier on at age 0; read at ages .25, .5, .75, 1, 2.
Carriers are given large waves, never fed back, with both exact terms (they carry the small waves; the small waves' velocity acts on their vorticity). Random phases per draw. S = rms carrier velocity gradient.

| Run | Carrier | Changes against |
|---|---|---|
| 0 | none | |
| P | size 1 (waves (1,0),(0,1)), lasting, S=3 | 0 |
| R | P, sign reversed every .25 | P: turns back |
| N | P, new phases every .25 | P: lasts less, no turning back |
| Q | size 2, lasting, S=3 | P: size, at equal gradient |
| Q' | size 2, lasting, S=6 | Q: strength (velocity as in P) |

Repeat all at S/3. Strength is equal at every instant by build.
Read two shares against run 0, same stirring noise: **s_tri**, the fit of on-trios to off-trios (Σ T_on T_0 / Σ T_0 T_0, the two factors from independent halves of the draws), and **s_F**, the same for the small-to-small energy flux across |k|=6.5. s_F hangs less on which trio is called the same, so it decides; s_tri is printed.
Steps .01 and .005 with the same noise. Nets: 4 (seeds 1–4), each 4096 draws in 8 batches; double until the batch error e of s_F is ≤.025, up to 65536; still above: *no decision*. Nets differing among themselves by more than 2e: go to 8 (seeds 5–8). Check: a uniform ride must give s=1. About 1.5 h on 4 cores.
**Differ** means |Δs_F|>.10 and >3e. **Same** means |Δs_F|<.05. Between: no decision.

| Claim | Says | Contradicted by |
|---|---|---|
| A | R and N keep more than P; Q about as P | R same as P |
| B | nothing about which carrier costs more; only that θ (mean age) = T/B under each | section 2 |
| C | at equal S the finer-grained-relative carrier (P) costs less than Q: loss(Q)/loss(P) well above 1 (asymptotically 4) | losses differ by less than a factor 1.25 |
| D | the order of losses follows the order of the give-away rates Σσ (F1's formula on the run's own T and R) | two runs with Σσ within 10% and s_F differing, or ordered the other way |
| E | P, R, N, Q all the same; Q' loses more | P and R differ |
| F | nothing: any result agrees | nothing |

E and D's F2 both say persistence has no say: **this run can't tell them apart.** A and C both say history matters; only the size pair (P, Q) separates them.
If all runs are the same, carrying is too weak here: no decision for every claim.

## 1. Card A (net separations)

- **Form A: parked.** By hand: Φ=Σk_i·V(x_i). With x₁=x₂=x₃, Φ=V·(k+p+q)=0: no carried loss at all. With x_i apart, a uniform sweep hurts. The positions decide everything and nothing gives them.
- **Form B: parked.** For given independent carriers of short memory it is the known transport of correlations in a white-in-time carrier (diffusion in separations): exact there, so no test can stop it there. Elsewhere the spread's shape is chosen, and real carriers aren't handled. Takes more than it gives.
- **Form C: parked.** No coefficient, so no T.
- **Claim: no decision.** Test: common test. Stopped: drop net separation as the measure. Not stopped: it is the measure worth closing. No decision: more draws.
- Against the claim: two carriers with the same *whole spread* of net separations, past viscosity, and unequal loss. Not against it: the drift-curve miss (.81 against .57), which uses one number of the spread.

## 2. Card B (answer to a reversal)

By hand, on one stirred damped trio: dT/dt = −Σd T + B, so T = B/Σd at every strength. Reversing its coupling ends at −T (u → −u), so the claim applies and needs θ=1/Σd.
- **A, A2: form dead.** Twice over: B·θ/T−1 = 4(A_bA_cE_a+…)/3d², not zero; and with waves at weak exchange θ is off by 1−(ω/d)², since the mean age of e^(−Ds)cos ωs isn't its area.
- **B: form dead** (same first line; it mends only the waves).
- **C: form dead** (same θ; also the rate jumps when a sea is added, M5). Also: if its L holds viscosity, weak exchange comes out half.
- **G: form dead** on M2 (single swirls' memories, the card's own row).
- **Claim: no decision on paper** (G can't be tried on the lone trio). The area ∫g = T/B is an identity; everything claimed is that mean age equals area.

**Test (seconds).** The many-copy (random-coupling) limit, an exact flow with many partners: its closed pair equations, derived by the runner from the governing equations and checked by one direct many-copy draw. g(s)=Σ A_a G_a C_b C_c(s)/B. Card's trio and energies, equal losses d = 4, 2, 1, .5. Print R=(∫g)²/∫s g. Claim: R=1. **Stopped** if |R−1|>.05 and >5 times the change on halving the step and doubling the end time, at any d. Not stopped: R within .05 at all four. No decision: the tail isn't converged.
Stopped: the claim is dead (lone trio and many partners, same assumption: scatter of lifetimes equals their mean). Not stopped: run the reversal of one trio on the common net in P and R (θ against T/B, line 10% and 3e).
Not against the claim: θ having no source yet; its cost.

## 3. Card C (only bending leaks)

- **F1: form dead as a full rule.** It charges finer carriers nothing and holds only for d≪k; a rule with a border isn't one. The card says both.
- **F3: parked.** |r|=1/k against π/k changes w(1) 34 times; nothing forces either.
- **F4: parked.** Exact and not closed: the equations in carried labels.
- **Claim: parked.** That a linear map leaks nothing is exact for linear waves. But "loss" is defined with the carrier known, per place; the momentum law needs an average, where the card's own numbers give a loss that doesn't fall with d/k.
- **Own test: none.** The d/k→0 statement is a local expansion; no run within reach would change what is done. The pair P, Q is a hint only (d/k .15 to .3).
- Against the claim: a cost along local maps, swirl on swirl, not falling with d/k at fixed strain. Not against it: s_tri falling for a slow carrier (relabelling).

## 4. Card D (loses as members give energy away)

- **F1: form dead.** Near equal energies, departure δ, losses of order δ: T(ν+Σσ)=S with σ∝|T|, so T∝√δ and the memory grows without limit. The exact net forgets at a finite rate there (the card's .014) and T∝δ.
- **F3: form dead** (settles to F1).
- **F2: form dead** on M2, although the card marks it passed. A ride is a partner z coupling a wave's two quadratures with A_x=−A_y, so (−A_xA_y)₊R_z>0 enters σ_x and changes θ and T. It passes only if the ride is struck out by hand.
- **Claim: parked.** Net give-away misses the to-and-fro that makes forgetting; gross give-away counts carrying. No third definition is on the card.
- **Test:** the common test's Σσ row (net give-away). F1 gets exact T and R, which is generous. Stopped: drop net give-away as the measure. Not stopped: a gross transfer in fluid coordinates is worth deriving. No decision: draws.
- Against the claim: sharing lost while no member gives energy away under *every* definition offered. Not against it: the Kolmogorov constant (measured; decides nothing); F2's sweeping.

## 5. Card E (present gradient sets the rate)

- **A, B, C: form dead on M5**, although the card marks it passed. Add small homogeneous strangers whose pair averages push nothing: the exact dT/dt is unchanged at that instant; Γ jumps, so dT/dt jumps by −ΔΓ·T≠0 (C's derivative is the same expression).
- **Claim: dead.** Every form the card allows has the present surroundings in the rate, and meets this fault. Assumption broken: that carriers act on the exchange's rate at once, not through what they build up.
- Also free: the factor one, turning in or out, the ground covered.
- **Own test: none;** every outcome leaves the same action. Its column in the common test costs nothing.
- Fairness: M5 also fails eddy-damped closures that read their rate from the present spectrum; it is still an identity of the exact flow. A rate built up from nothing for newcomers would be another claim.

## 6. Card F (only the tie with a further pair)

- **A, B, C: parked.** dT/dt = L T+S+D is the exact next equation of the chain with the fourth average split as Gaussian plus rest (the quasi-normal split). No state can contradict it; D has no rule of motion, so one unknown per trio and pair is taken to give one T. M1–M7 "yes" are passes by build.
- **Claim: parked.** "D is forgetting" is a name: D has either sign (on the record's lone trio the remainder is +.387 against a source −.277). It is not a loss.
- **Own test: none.**
- Nothing counts against it as written; it would if it said D always works against T.

## V.md (seventh claim)

**M4 decides against it**, where the pull is a uniform gradient run out and back, total deformation fixed, duration to zero, no walls, viscosity negligible on the squeezed waves: the exact flow returns every average, exchange included, while "the most ever pulled" stays. The same holds for pulling by given large swirls reversed fast, couplings having no time to act. For short finite durations, continuity still contradicts "restores none".
Outside M4: (a) if "pulled" excludes the mean's gradient, only the carrier case speaks; (b) that *some* of a slow excursion can't be had back (couplings or viscosity acting meanwhile) is untouched and may be true. The claim goes beyond that.

## Fairness

- Fixed-wave trios count relabelling as loss: fair to A, not to C. Hence s_F decides.
- Reversal alone favours history rules: N changes lasting without turning back.
- "Equal strength" by gradient favours E; Q' gives the velocity reading beside it.
- A plane has no stretching: a pass here says nothing about 3-D.
- Any closeness figure added by a runner stands beside *all energies equal* (T=0) and *pairs with whole memory*, or "not supplied". None decides here.
- No line sits near a number on a card: they compare runs with each other, or a claim with the value it names.

## Not checked
No program run. Cards' numbers taken as printed. Run costs are estimates.
