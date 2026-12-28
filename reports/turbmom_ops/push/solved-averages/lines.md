# Lines: does the memory end when the averages R solve the closure's own steady energy equation? (Heilwig, examiner, mode LINE; written before any program was run)
**Known beforehand:** made-up state II, linear motion + h + old cap, true pressure, N1, nu .002, doesn't settle by age 12 (.161, .312 at 12, 24). By hand I expect a solved state to hold much more energy at low viscosity than the made-up ones (few waves, no small swirls to drain it), so partners forget fast against the main flow. That would favour an end. I don't know the outcome; the lines don't lean on it.

**Object.** Walls at +-1, no slip, fixed U = 3(1-y^2)(1+.3y^2), true wall pressure, nets N1, N2 of `age.py`, 3 + 3 and 4 + 4 motions a wave (5 + 5 once if time allows).
Settled: G(a), dG/da = (L - h(a)) G, h(a) = int_0^a (partners' carried averages C_q = G_q R_q), cap G R G^H <= R (nearest in energy). X(T) = Y + Y^H, Y(T) = int_0^T (trio terms) da. Solve 0 = L R + R L^H + X(T) + F.
Unsettled: G(t,s), all s >= 0 kept, cap G(t,s) R(s) G(t,s)^H <= R(t), dR/dt = L R + R L^H + X(t) + F from a Gaussian possible start. No last age in it.
**Stirring F:** white pushes; per wave F_k = P x (state I of `age.py`: k^2 exp(-k^2/2) exp(.05 L'), possible, no shear in it), total input P over all waves. Same F at all viscosities. P = .3 first. *Ladder, fixed now:* if no steady state is found, P = 3; if the main flow isn't the larger source, P = .03. No other P.
**Viscosities:** .02, .002, .0002 in that order (.005 only in the place of .0002 if that can't be solved in the time).
**Starts:** state I and state II with energy 6. If they lead to different settled states, both are examined.

**State found:** |L R + R L^H + X + F| <= .001 (|L R + R L^H| + |X| + |F|) summed over waves, smallest eigenvalue of every R_k > 0, trio energy sum <= 1e-10. The settled iteration may damp and extrapolate; how it gets there is no part of the claim.
**No steady state found:** both starts fail within 300 marches each at every P of the ladder, and the march in real time still changes R by more than 2% over its last quarter. If only the iteration fails: no decision.
**Main flow the larger source:** tr(main flow's part of L R + h.c.) > tr F_k in more than half of the waves and in the sum. A state that fails this is reported and doesn't count for a verdict.

**Ages.** Lifetime T_k = first age at which wave k's survivor e_k = tr(G R G^H)/tr R is below 1/e^2. T = 8 x the longest T_k. If a wave hasn't fallen by 64 x the middle T_k it is called *held* and T = 16 x the longest of the others. Then the kept memory is T, 2T, 4T.
Read: *cY* = |Y(2T)-Y(T)|/|Y(4T)|, |Y(4T)-Y(2T)|/|Y(4T)| in the state solved at T; *cR* = change of the state itself, |R(2T)-R(T)|/|R(2T)| and |R(4T)-R(2T)|/|R(4T)|, each solved anew; survivors e_k; largest answer in the R-measure |R^-1/2 G R^1/2|; growth rate of L - h(last age): largest real part of its eigenvalues, per wave (< 0 in all: nothing small can come back once the partners are dead; > 0 in one: a small rest will grow until the cap holds it).

**ENDS** = all of: both cY <= .02; both cR <= .02; every e_k <= .01 at all ages from T to 4T and <= 1e-4 at 4T; growth rate < 0 in every wave at 4T. Same with half the step.
**DOESN'T END** = the state is found at T, and at both steps one of: cY (2T to 4T) > .05; cR (2T to 4T) > .05; an e_k at 4T > .01 and at least half of its value at 2T; growth rate > 0 at 4T in any wave.
**NO DECISION** = the rest; also if halving the step changes the class, or moves R by more than 5%, or if 4T needs more than 16000 steps.
*Would it kill a model that works?* Exponential memory (EDQNM, test-field): e = exp(-16) at 8 lifetimes, ends. Kraichnan's direct interaction in unsheared flow, first form: G = J1(2x)/x, a slow, swinging tail: at 8 lifetimes e about 4e-4, ends. Viscosity alone: exp(-16) at its own lifetimes, ends. A real tail a^-1.5 in Y: cY about .05 to .1 of the tail's share, not killed by itself. Fine.

**Controls.** *Must fail:* made-up state II, N1, nu .002, 3 motions, by the same reading (R held; cR not read), and it must give .161 and .312 at 12 and 24. *Must pass:* the solved state's own R with memory off (viscosity and main flow only), at its own lifetimes. If one goes wrong: stop, void.
**Two ways:** (1) settled iteration; (2) real-time march with the whole history, own program, on at least N1 at nu .02: its last R within 5% of (1), R changing by <= 1% over its last quarter, and its oldest survivors read. If they differ by more than 10%: no decision for all.
**Step:** base at most 1/10 of the shortest T_k; half step on every cell that decides.

**Verdict for form 1 (linear motion + h + cap):**
- *ALIVE for solved states on small nets:* ENDS on both nets, at two viscosities at least, the lowest solved one included, with 3 and with 4 motions, main flow the larger source, and way (2) agrees.
- *FORM DEAD* (claim: "a solved state ends its own memory"): DOESN'T END on one net at one viscosity with 3 and with 4 motions, main flow the larger source. One solid case is enough, since the claim is "surely". Broken assumption then: "partners forget in every direction". It hits the form (h with the cap as the only guard), not the core.
- *PARKED:* no steady state with the main flow as the larger source.
- *NO DECISION:* the rest.
**Form 2 (full second-order kernel + cap):** same lines, N1 first, 3 motions, only if form 1 took under about an hour; without 4 motions no better than "no decision, leaning". **Form 3 (limit on inner legs, outer answer free):** extra, same readings, reported without a verdict.
**Printed:** only changes, survivors, ages in lifetimes, yes/no, residuals, growth rates. No bulk velocity, friction, mean or stress profile, stress-to-energy ratio.
