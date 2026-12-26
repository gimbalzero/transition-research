## 12-26, can a pair closure be solved once, where height is the only size? (Honorine's team: Theobald, Auberon, Philippine, Rosalba, Leocadie, Eudoxie, Eustace; judged in part by Octavian and Severine)
**Question.** In the layer with U' = 1/(kappa y) nothing but height has a size. Can form 1c be solved there once, so that kappa comes out at a cost without speed in it?

**Reasoning.** Measure velocity in V = u_tau/kappa. The mean flow is then given, and kappa is read off at the end.

    U = ln y,   R_k = k^-2 r(theta; ky, ky'),   nu = y/B:      kappa² = I + 1/B,   I = - int d²k <uv>
    far:   stress beyond ky = K falls as K^-1.2 (estimate)
    near:  int dtau S_p u = 0 for p -> 0 has the solutions 1 and ln y (first order);  partner sums converge only for u -> const
    cap:   (L - h - N - mu R^-1) g = i s g, mu > 0:  one motion that would fade without the cap lasts with it

A no-slip wall holds a larger wave with 1/ln(y/y_v). So kappa may reach its limit as slowly as that.

**Outcome.** The problem is closed on paper: `HINT` for the whole, two routes and a check, no judge on the paper routes themselves. Memory pages: `JUDGED`, sound with limits. **1c was not solved, no kappa was computed.** The checks before the solve weren't all met. The one that stopped us: with the cap the rounds don't settle on made-up steady states kept up by a push; without the cap they do (0.6% of production in three rounds).

**Broke on.** My rounds held gain and loss too, against the plan I had frozen. My known state needed a push that takes energy out. My cut of slow partners pushed on uniform slips. A net's top cut into the waves that take the loss.
**Taught.**
- A made-up steady state is only as good as its push. Look at the push's sign first; if it takes out what it gave, choose another state.
- Before blaming the equation, look where the averages go negative. Ours did so where the net was known to be wrong.
- Test a cut on what must cost nothing, not only on energy.
- Two programs agreed only after each had one slip corrected. Say so: it is no longer a blind agreement.
- Reread the frozen plan's method before writing the solver.
- When two programs differ, give one step's input as a formula and compare that step alone. It took an hour and cleared three suspects.
- A colleague's page had two of our faults already. Read the neighbours first.

**Closed.** Nothing about 1c. "A height-dependent cut on all three legs is harmless" is closed. **Unsure.** Whether a scale-free state of 1c exists; whether its memory ends; the 1/ln term; whether the cap or our handling of negative motions stops the rounds.
**Files.** `push/log-layer/` (report, notes, plan, derivation, nogo, check, ages, drain, program, settings, checks/, second_hand/).
