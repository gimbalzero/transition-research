## 12-27, from paths to places: what the exchange should be fed with (Sieglinde)

**Question.** The next form reads answers on paths and uses them for averages at places, and it leaves out trios that already hang together. What is the right step, and does it make the cap needless?

**Reasoning.** On the judged start (n empty, m filled) the exact two-time average is C_nm(t,s) = R_nm(t): the new n is made of the old m. In general, at second order and without main flow,

    dC_k(t,s)/dt = W_k(t) - int_s^t F(t,r) dr,      dR_k/dt = W_k + W_k^H,   W = average push of the exchange on k, times k

The memory follows the exchange, minus what arrived after s. At places that last term is mostly sweeping; on paths the path loss h stands there. So:

    A:  dE/dt = (L + W R^-1) E,   C = E R(s)^1/2 rho R(s)^1/2,   d rho/dt = -(U^H h U) rho        then E R(s) E^H = R(t)
    B:  C = R(t) G^H                                                                             label at the later time
    C:  G and C both with their own equation at places                                           Kraichnan's direct interaction

**Outcome.** *HINT, one hand, no main flow.* R_nn/t^4: .104 as it stands, .574 with only the first missing part, .850 A, .98 B, .853 C; needed .736, exact .983. Without any cap, A, B and C stay possible on every filled start tried (12 random ones, the judged start, the committed trio); the form as it stands fails 10 of 12. A slow partner sweeps C's memory to .58 and leaves A and B alone. Energy per trio is exact in all.
**Broke on.** The first missing part put in alone: still negative, and swept. h standing at the left in A: it feeds the empty motion again. A on an exactly empty start: zero over zero, no settled number. B on a sudden addition: the exchange jumps at once. A breaks that demand too, wherever W is not zero.
**Taught.**
- The two missing parts belong together. Apart, each brings sweeping in; together it cancels.
- The cap is one half of A: "what a swirl's energy has lost, its memory has lost too". It restores both missing parts of the loss, and nothing of the gain.
- Losses can't make an average negative once the leg of k starts from R_k(t). What is left to prove is the sign of the gain.
- The gain of the form was three times too small as well: a bent swirl grows coherently.

**Unsure.** Whether the gain can turn negative with strong turning or shear. What A does to small swirls held up against viscosity, whose memory it lengthens. How to write W R^-1 where motions are empty. That a square needs memory at places, and so gives up harmless carrying, is an argument and not a theorem.
**Files.** `page.md`, `programs/`.
