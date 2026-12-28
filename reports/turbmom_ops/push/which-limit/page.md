# Does anything force one way of applying the limit? (Hadumod, 28 December 2026)
**JUDGED (Reglind, `judge/push_which_limit_derivation.md`, 28 December 2026): UNSOUND as worded in four places, the core survives.** These words replace the text below:
- "If change is measured by a quadratic ruler Q on the present side, the limit in small steps is dG/dt = (L - h - QΛ)G. None of the demands tried forces Q. Using only W and R, relabelling with independent systems gives the R-measure; so does 'only takes'. Such a limit can't also let a motion that empties, but still remembers, fade from the others. That is a clash between demands on the repair, not in the fluid. Scaling a whole net by one factor breaks the independence of unrelated systems. What depends on the ruler should be shown for several."
- Strike "every least-change limit"; "the same trace for every ruler" (the ruler also chooses the direction cut); the entropy argument as a reason for 4A; and "call the spread the closure's own uncertainty": several rulers are a check of sensitivity, no error bar (Q = F lay outside the range of α = 0, ½, 1 in 71 of 80 random states).
- One factor per unrelated block isn't excluded, only one factor for a whole net.

**HINT: one hand, unjudged. Candidates, no evidence.** Read at 6713a372. No flow solved; no solved cell, experiment or simulation is used as a reason.

1. **Nothing I tried forces one limit, and two natural demands exclude each other** (No-go I). *"Relabelling motions changes nothing"* selects nearest in the R-measure; *"a motion without energy can't matter"* forbids it.
2. The choice is one matrix, a **ruler Q**: energy is Q = 1, the R-measure Q = R. Every R^α between passes the exact demands I tried. That is a hidden knob, with α as its number.
3. **Scaling the whole answer falls:** it lets one flow cut the memory of another that has nothing to do with it.
4. The statistics behind the closure ask for a third ruler, the strangers' pushes; taken seriously, for no limit at all, and then slow carrying does harm.
5. On paths no version is right. The error in the first slope has the same trace for every ruler; only its side effects are chosen.

## 1. Setting
R = R(t) > 0, W = G R(s)^½, limit W W^H <= R, b = R^-½ W with singular values σ. In small steps, least change measured by |Q^-½ dW|² gives

    dG/dt = (L - h - QΛ) G,   Λ >= 0,  Λ (R - W W^H) = 0                      (*)

With one motion per wave all rulers agree. They differ only where a cut direction v isn't an axis of R.
**Blind to the ruler** (by hand): energy per trio, second order at fixed age, uniform carrying, the proof of possible averages, and the real symmetries (they keep energy, so they allow every R^α).
**"Nearest to the truth" is blind too.** The exact C at fixed places obeys the limit, so each nearest-point map brings you closer to it *in its own ruler*.

## 2. Candidate 1: relabelling changes nothing
**Core.** *Which mixtures of velocities we call "motions" is bookkeeping, not fluid.*
**Mechanism.** The averaged equations and the inequality keep their form under u -> T(t)u, T invertible. The energy ruler doesn't.
**Forms.** 1A, at once: W' = R^½ clip(b), each σ -> min(σ, 1). 1B, small steps: (*) with Q = R.
**Selection (proof by hand).** Assume covariance under T at t and at s; joined independent systems stay independent; idle where not needed.
- Covariance gives W' = R^½ F(b), F(UbV) = U F(b) V. Joining gives a rule for each σ alone, φ(σ), with φ = σ up to 1.
- Above 1, φ is still free (say 1/σ). *Either* small steps with φ continuous, *or* "nearest in every norm that ignores rotations of b" (Mirsky), leaves only the clip.
- Joining is exact for the fluid (two channels side by side). Without it, scaling the whole answer survives; with it, it falls.
- With the energy ruler the nearest point also depends on the norm (`norms.py`, up to 2%): a second hidden choice.

**Print.** [Bowman, Krommes & Ottaviani 1993](https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf) ask covariance of a closure as "important for the unambiguous definition of the closure".
**Weakest point.** Energy is part of the equations and may be carried along as one more tensor; then covariance selects nothing. That the repair may use R only is **assumed**.
**Kills.** Form: two independent blocks it couples. Core: 2A below shown to be an exact demand.

## 3. Candidate 2: a motion without energy can't matter
**Core.** *Add a motion with almost no energy to the net: the strong ones mustn't notice.*
**Forms.** 2A: survivors are continuous where a motion empties (judged true for the energy limit). 2B: the ruler is local in space and knows no state, wall or derivative; that is energy.
**No-go I.** *No limit is covariant, idle where not needed, and continuous where a motion empties.* Take R = diag(1, r), W = (a, sqrt(K r)); a, K < 1 < a² + K.
- As r -> 0 this goes to an allowed state, (a, 0). So the first component goes to a.
- By covariance (stretch motion two) it is the same number at every r, so it equals a. With the roles swapped, the second one stays too.
- So nothing was changed, although a² + K > 1. Contradiction.

**No-go II.** *Nor can a limit that only takes, W'W'^H <= W W^H, be continuous there:* here W' = cW with c² <= 1/(a² + K) at every r.

| a = .8, K = .9: first component at r = | .1 | 1e-2 | 1e-4 | 1e-6 |
|---|---|---|---|---|
| energy | .764 | .796 | .800 | .800 |
| R^½ | .718 | .764 | .796 | .800 |
| R^.95 | .653 | .661 | .677 | .692 |
| R-measure; whole scaled | .645 | .645 | .645 | .645 |

**No-go III.** *Asking a few motions alone can't always agree with asking all.* If it did, every v that passes alone would be unchanged. Those v fill an open set, unless every direction breaks the limit, so W' = W. An added motion can thus change the others' survivors under every limit; 2A asks only that this fades with its energy.
**Selects:** not R; in the example every α < 1 passes (distance r^(1-α)). 2B selects energy, but "no derivatives" is chosen: vorticity squared is local and state-blind too.
**Kills.** Form: a refined net whose energy-ruled survivors don't settle. Core: exact averages in which an emptying motion changes a strong one's memory.

## 4. Candidate 3: a limit may only take
**Core.** *What stands for forgetting can't hand a swirl memory it didn't have.*
**Forms.** 3A: W'W'^H <= W W^H at every step. 3B: strangers who look like the present crowd replace a part, u -> u - Rv(v^H u)/(v^H R v) + fresh, and R stays as it is.
**Selection (proof).** (*) takes QΛR + RΛQ. For Λ = v v^H that is Qv(Rv)^H + mirror, with a negative direction unless Qv is parallel to Rv. *For all v: only Q = cR.* Outside (*) many largest matrices lie below both W W^H and R ([Stott](https://arxiv.org/abs/1612.05664), summary), and covariance is needed to pick the clip.
**Numbers.** The energy limit raised some direction in 60 of 60 random cases, the clip in none.
**Weakest point.** No-go II. Also, "only takes" isn't exact: true two-time averages may come back.
**Kills.** Form: No-go II, if 2A is exact. Core: exact averages at places whose shortfall against L - h has a negative direction.

## 5. Candidate 4: the strangers hold the ruler
**Core.** *The closure stands for a random process driven by strangers; the least unlikely correction is made by those same pushes.*
**Mechanism.** Adding a drift -m to du = (L-h)u + f costs ½ tr(m^H F^-1 m R) per unit time in relative entropy. F is the covariance of the pushes: stirring plus the exchange's gain.
**Forms.** 4A: (*) with **Q = F**, neither of our limits. 4B, one history: births equal F always, so FΛR + RΛF = F + (L-h)R + mirror - dR/dt, Λ of either sign; no limit is needed.
**By hand.** Much larger partners shuffle k into k ± q, so their F goes to cR for smooth spectra; there 4A becomes the R-measure.
**Weakest point.** 4A keeps two books: where it cuts, the actual births vanish and F doesn't. 4B mends that, but one motion in a steady state then forgets at F/2R, and F holds k²V² from large partners. So slow carrying does harm: the judged dilemma B1 again.
**Kills.** 4A: a cut direction with Fv = 0. 4B: one large slow partner. Core: exact draws whose survivors are corrected along another ruler.

## 6. Candidate 5: one history
**Core.** *What is lost stays lost, and all times are possible together.*
**Forms.** 5A: the limit on the answer, step by step (in A1 memory can return, judged). 5B: one rate A for all births, limited so that N = dR/dt - AR - RA^H >= 0; for such a rate this is necessary and sufficient (textbook).
**It can't select.** 5B leaves Q free. And three demands clash: (a) the path answer's exact first slope, (b) the limit at every birth, (c) one answer for memory and exchange. At age zero (b) needs X + F >= 0, which the exact flow breaks (judged). A1 gives up (c), the capped answer (a), no limit (b).
**The damage is common:** for one cut direction, tr m = -v^H(X+F)v / (2 v^H R v), whatever Q.
"Lost stays lost" isn't exact at places, so it can't decide between A1 and the capped answer.
**Kills.** A form that keeps (a), (b) and (c) where X + F has a negative direction.

## 7. What each demand says

| Demand | energy | R^α, 0<α<1 | R-measure | whole scaled | F |
|---|---|---|---|---|---|
| Independent systems (exact) | yes | yes | yes | **no** | yes |
| Relabelling (assumed) | no | no | yes | yes | yes |
| Only takes (assumed) | no | no | yes | yes | no |
| Empty motion harmless (assumed) | yes | yes, one example | **no** | **no** | open |

**Where I disagree with us.** Don't ask which limit is right. A result that moves with α is a result of the limit: report it at α = 0, ½ and 1, and call the spread the closure's own uncertainty.
**Field form** (all): matrices over height for each wave, no flow label or wall distance; in 2-D and 3-D over the full cross-section. **Constants:** none fitted; Q is *chosen*.
**Cheapest tests, for others:** No-go I by a second hand; `rulers.py` rewritten; the exchange on made-up averages at α = 0, ½, 1 with one weak motion added.

## 8. Archive and what wasn't checked
**Searched** (book, judge, push, ideas): covariance, relative entropy, large deviation, heat bath, singular value, lattice, only takes, R-measure, marginal. *Near:* "1c can raise survivors in one direction" (`exact_motion_form_1c`), R-measure caps can't hold a dying motion (`push_solved_averages_audit`), continuity (`push_no_border`). The ruler family, the no-gos and Q = F I didn't find.
**Print.** The energy limit is a Wasserstein projection ([Alfonsi & Jourdain](https://arxiv.org/abs/2506.23981), summary). Bowman et al.: covariance passages only. Mirsky, entropy of drifts: from memory. No novelty claimed.
**Not checked.** Any proof by a second hand; R^α beyond the one example; infinitely many motions; walls; F's large-partner limit beyond scaling; A1 with each ruler.
**Programs:** `rulers.py`, `norms.py`, with logs. Nothing refused, no closed file opened, repository untouched.

## Lab book entry (28 December 2026, Hadumod, HINT)
**Question.** Is the way of applying the limit forced? **Reasoning.** In small steps every least-change limit is dG/dt = (L - h - QΛ)G. Relabelling plus joining, or "only takes", gives Q = R. Continuity where a motion empties forbids Q = R and leaves R^α, α < 1. Relative entropy gives Q = F. **Outcome.** None is forced; relabelling and harmless empty motions contradict each other in a two-motion example. Scaling the whole answer is excluded. **What broke.** "Least change", as if it needed no ruler. **Taught.** The damage to the first slope has a fixed trace, its shape is chosen; vary α before believing what the limit touches.
