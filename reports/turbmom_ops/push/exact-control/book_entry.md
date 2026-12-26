# Lab book entry: C-exact, the exact equations on the bench's waves (Cressida, 2026-12-26)
**Question.** Form 1c is followed in real time on a small set of waves. If its swirls die there, is that the closure, or is the set too small to hold swirls at all?

**Reasoning.** Cut the exact equations to the same waves and modes, with P the projection on them:

    du/dt = P[ u x omega + U and U' terms + nu lap u ]          each draw
    dU/dt = 1 + nu U'' - d<uv>/dy                               one mean flow, <uv> averaged over the draws

Since P is an orthogonal projection and u.(u x omega) = 0, the cut exchange between swirls neither makes nor loses energy, exactly. What the swirls gain, -<uv>U', the mean flow loses. So the energy budget closes on the cut set as in the full equations, and living or dying is decided by the equations, the set of waves, the start and the common mean flow; no closure for the exchange enters. A closure stands for averages over endless draws; 128 draws from the same Gaussian start stand in for them. A control without the exchange between swirls (E0) shows what the linear terms and the mean flow do alone.

**Outcome.** "Lives for 20 units" in all three runs (half the step, other draws): the exact equations on the same waves keep swirls alive for 20 units, on average over the draws; 128 of 128 alive; from this start, in this box, on this net, without plane-average swirl, one mean flow for 128 draws. The control hadn't died by 20 units, but had 0.115 of its energy left against 0.56 to 0.57, and was falling 9.6% a unit. To t = 30 (no new word): on average over the draws <uv> stayed above 10% of the wall stress to 30 units in all three runs; 128 of 128 alive in each, from this start, in this box, on this net, without plane-average swirl, one mean flow for 128 draws; the control hadn't died by 20 units.
**Label:** screen-grade; plan judged (frozen with conditions), result judged: upheld with limits (`judge/push_exact_control_audit.md`).

**What broke.** The idea that this set of waves can't hold swirls at all, for 20 units and from this start. What a word of form 1c then allows is in wording E of `judge/push_bench_real_time_gate.md`.

**What it taught.** With the exchange between swirls cut off, from the same start, and with the mean flow free to adjust, the energy fell to about a fifth of what it was with it, and was still falling. My reading, not a result: the exchange is what a closure has to get right here. Not shown: a steady state, life for good, real channel flow, other starts, boxes or nets.
