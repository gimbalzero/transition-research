## 12-26, can a pair closure be solved once, where height is the only size? (Honorine's team: Theobald, Auberon, Philippine, Rosalba, Leocadie, Eudoxie, Eustace; judges Octavian, Severine, Hedwig)
**Question.** In the layer with U' = 1/(kappa y) nothing but height has a size. Can form 1c be solved there once, so that kappa comes out at a cost without speed in it?

**Reasoning.** Measure velocity in V = u_tau/kappa. The mean flow is then given, and kappa is read off at the end.

    U = ln y,   R_k = k^-2 r(theta; ky, ky'),   nu = y/B:      kappa² = I + 1/B,   I = - int d²k <uv>
    far:   stress beyond ky = K falls as K^-1.2 (estimate)
    near:  int dtau S_p u = 0 for p -> 0 has the solutions 1 and ln y (first order);  partner sums converge only for u -> const
    cap:   (L - h - N - mu R^-1) g = i s g, mu > 0:  one motion that would fade without the cap can last with it

A larger wave's slip forgets a no-slip wall only as 1/ln(y/y_v), to first order. So kappa may reach its limit as slowly as that.

**Outcome.** The problem is closed on paper: `HINT` for the whole (two routes, one check). Memory pages: `JUDGED`, sound with limits. Report: `JUDGED`, upheld with limits twice, the first version and the corrected one (`judge/log_layer_report_audit.md`, `..._2.md`; their wordings bind). **1c was not solved, no kappa was computed:** four of the seven checks set before the solve miss. On one made-up, pushed case the rounds find a state without the cap and return to it from 30% off, but it holds negative averages, so it isn't a possible one; with the cap they find none in 60 rounds. Whether the cap or the dropping of negative motions does it is open.

**Broke on.** My rounds held gain and loss too, against the plan I had frozen. My known state needed a push that takes energy out. My cut of slow partners pushed on uniform slips. I scored the energy check on another line than the frozen one, and blamed the cap for what our handling of negative motions may do. The judge found the last two. And a push computed while another was still switched on came out as zero: ten minutes of a forbidden solve.
**Taught.**
- A made-up steady state is only as good as its push. Look at the push's sign first; if it takes out what it gave, choose another state.
- When averages go negative, look where. Ours did so first where the net was known to be wrong; a better net made it less, not nothing.
- Test a cut on what must cost nothing, not only on energy.
- Before saying "it is A", check that nothing else was switched on together with A.
- Reread the frozen plan before writing the solver, and its lines before writing the table.
- Follow a swing as long as the plan allows before giving it a word: ours shrank for 15 rounds, then grew and shrank by turns to the end.
- Let a script refuse what the plan forbids. Ours printed the zero push and ran on.
- When two programs differ, give one step's input as a formula and compare that step alone. It took an hour and cleared three steps; the gap itself stayed.
- Two programs that agree after slips were found by comparing them are no blind agreement. Say so.
- A colleague's page had two of our faults already. Read the neighbours first.

**Closed.** Nothing about 1c. The cut q(py) q(py') on all three legs as harmless. **Unsure.** Whether a scale-free state of 1c exists; whether its memory ends; the 1/ln term; whether the cap or the dropping of negative motions makes the search hard; what leaks when there is no cut.
**Files.** `push/log-layer/` (report, notes, plan, derivation, nogo, check, ages, drain, program, settings, checks/, second_hand/).
