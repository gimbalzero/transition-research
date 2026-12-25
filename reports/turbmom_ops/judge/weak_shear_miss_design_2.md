# Which of choices 1 to 6 breaks? (Ingeborg, DESIGN 2, 21995520, screen-grade)

**This setting answers only in part, and probably not for weak shear.** First:
- **"Too little late" isn't shown with given stirrers.** The form also fades through waves the exact problem lacks. Over kept triads only (`own.log`), g is 0.870/2.054 against 0.745/1.907: too *high*, and from a t=3 to 6 it gains 1.184 against 1.163. The emptied wave wasn't rerun so. Weak shear has no missing waves: another matter.
- "Local, choices 1 to 6" is conditional: D0 had no outcome, so chance remains; P2 moved C1 and C2 against my prediction.

## 1. What each choice replaces
M=stirring operator of one draw, U(τ) its exact propagator.

| Choice | Exact quantity | Here |
|---|---|---|
| 1 loss on legs, Gaussian source | the same stirrers acting again inside a triad | only with 6 |
| 2 memories multiply | average of U⊗U*, against the product of averages | yes, given 3 |
| 3 grip lost by pressure | W=P⟨exp(-C0 τ) U⟩P, C0=carrying without pressure | formula yes; claim only with 2 (an outside force holds the stirrers, so "pressure alone" isn't exact) |
| 4 shared equally | the weak swirl's half | the stirrer's half: **no** |
| 5 stirrer's own memory | 1 by decree | **no** |
| 6 Gaussian, independent stirrers | Gaussian against fixed strength; independent copy against same draw | yes |

The plain averaged response ⟨U⟩ is the wrong partner for G: it also forgets by carrying, which cancels between legs.

## 2. The chain
dR/dt=viscosity + ∫K(τ) R(t-τ) dτ, K(τ)=⟨M [memory(τ)] M⟩, outer pair contracted with ⟨a a*⟩=P/4:
- **F** form, fading over kept triads
- **W** product W⊗W*
- **B** ⟨U'⊗U'*⟩, joint, U' from an *independent copy* of the stirrers
- **X** exact: same stirrers

F→W: fading formula (3, 4). W→B: product (2, with 3's claim). B→X: same stirrers again (1, 6).

**Neighbour** (20 waves, |k|²=2, 3; 3000 draws), g at a t=6:

| Stirrers | F | W | B | X |
|---|---|---|---|---|
| any polarisation | 2.288 | 2.709 | 2.246 | 2.513 |
| linear | 2.288 | 2.722 | 2.303 | 2.574 |
| Gaussian strengths | 2.288 | 2.737 | 2.318 | 2.713 |

Steps +17%, -18%, +11% of X: **large faults cancel**; the total can't name a choice.

**Predictions for the 50 waves** (% of exact g at a t=6)

| If it breaks at | F→W | W→B | B→X | stirrers renewed |
|---|---|---|---|---|
| 3, 4 | large | small | small | gap stays |
| 2 | small | large | small | gap stays |
| 1, 6 | cancel or small | | large, differs by polarisation | gap shrinks |
| missing waves only | small | small | small | - |
| *my expectation* | +15±8 | -30±10 | +10±5 | shrinks |

## 3. Runs, to be frozen (R3: section 5)
**R1.** The chain on the 50 waves; three kinds of stirrers; round start and four loaded pairs; a t=1, 3, 6.
**R2.** Stirrers drawn anew every 1 and 2, triads restarted: maps multiply exactly. F, B, X.

**Readings,** each step in % of X:
- **One choice group:** one step above 10%, same sign for all three kinds of stirrers, the others below 5%.
- **Cancelling faults:** two steps above 10%, opposite signs. No single choice is named; replacing one alone could make the form worse.
- **Sum of small faults:** no step above 10%, same signs, total above 10%.
- Otherwise undecided. Loaded energies: same words, limits doubled.

**Controls:** F returns 0.870/2.054, with all fading 0.728/1.677; X returns 1.907±0.006; all K agree at τ=0; carrying alone gives W=1; two seeds and two steps within 2%.
**Cost:** the neighbour took 5 minutes; 50 waves perhaps an hour: save progress.

## 4. Averages that don't fix the answer
In the neighbour, polarisation hardly enters before the last step: loaded (1,1,0) at a t=3 is 0.40 and 0.41 in B, but 0.39 and 0.22 in X. So:
- F→W and W→B can be read whatever the polarisation.
- B→X counts against a form only as far as all kinds share it. The spread between kinds is a floor for any closure on averages; report it beside every miss.
- Renewal every 1 removes most of it: g 0.977, 0.969, 0.969.

## 5. Would it carry over to weak shear?
Not by itself. Frozen stirrers are the extreme of "the same stirrers again": in the neighbour F is 9% low with steady stirrers, 6% renewed every 2, 3% every 1. Σ in weak shear is low by half.
**R3:** same waves, k(t)=k - S t k₁ e₂, exact linear motion, stirrers P_{s(t)} a_s kept round, S=±0.05, central difference. Σ_box=-Σ_k [R₁₂ + ½ k̂₁k̂₂ R_ii]/(S × energy) at a t=1, 2, 3; steady and renewed; F, W, B, X. Stirrers off: F=X to 1e-6.
- F/X at most 0.8 in all kinds, renewed too: the fault carries over, and the step that closes it names the group.
- At least 0.9: it doesn't. The cause is then outside this setting: mutual action, 5, half of 4, or the simulation.
- Between, or mixed: undecided.

## 6. Seen
The reports, Eleonora's programs and logs; `near3.py` (20 waves only).
