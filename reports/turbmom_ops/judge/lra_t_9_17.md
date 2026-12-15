JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T 9.17  commit=0baab61
VERDICT: SOUND WITH FIXES
The Jensen lemma is correct under its stated hypotheses, and the code does compute g as exp(−∫ energy-weighted Rayleigh quotient). But the entry stretches the lemma to the real operator, and the split check never isolated "rate spread". Rival a⁵ also lacks several validity conditions and a complete A6″ gate, all of which are needed before any freeze.

FINDINGS (most serious first)
1. The split check does not measure the Jensen gap. The NOTES rule (4d1a7a0, 05:09; the run was launched at 05:09:48 from 34d1bcd, and fp81 is identical there) treats everything left after LIFTUP=0 as "spread of damping rates". The remainder also contains three things the lemma excludes and 9.17 says are "measured": the non-normal and non-commuting parts of A7+S1(τ), differential advection (the D_τ phase cancels mean advection only where it commutes with A7 and S1), and the pressure projection. None of these was measured separately. The reading 0.259 ≥ 0.244 is consistent with the rule as written (question 2: yes). The label "mainly the spread of damping rates" is still an attribution, not a measurement.
2. Overclaim about the direction. 9.17:1527 says "A6 is biased short whenever the damping rates are spread", and NOTES 05:18 says "biased short by construction, in a known direction, at every angle … structural property". Both rest on hypotheses that the operator does not meet:
   - S1 is not self-adjoint and has positive eigenvalues (9.10).
   - S1(τ)=Σ G_q(τ)SA_q + H_q(τ)SB_q changes its eigenbasis with τ.
   - The SBP4 A7 is self-adjoint in the norm H4·ξ, not in g.w, the weight used by m and η (fp81_a6_gate_resolved.py, lines `_Wd = _H4 * g.xi` and `Wd = np.tile(g.w, 3)`).
   Committed data also has m below g: by 4-13% at τ=0.25 at the a″ state (9.11 corrections), and 0.984 against 0.985 at the a‴ n32 state (9.12 step 3). The title "Why A6 is biased short" claims more than a sufficient mechanism under idealised hypotheses.
3. a⁵ has an unstated assumption. In 9.2, both Q (correlation) and G (response) enter, and under A6 both are g. In a⁵, the R-weighted correlation projection m_k is also used as the response weight. That is an FDT-type identification, not part of A6″ as stated ("Q_p ≈ m_p R_p"). Its stated fuller version, Q_p = G_p R_p, still contains it. It must be listed as its own ledger item, with its fuller version or a declaration.
4. a⁵ validity conditions are missing (lessons.md:119-129 requires no shortcut frozen with an unknown size):
   - No boundedness or tail rule for m at each outer iteration and at the fixed point. The step-5′ criterion is max m ≤ 1.01 and |m(20)| ≤ 1e-2. F8's g(s_max) < 1e-6 has no analogue for m, yet the measured m(20) is up to 2.5e-3, so θ is truncated.
   - No criterion for convergence of the lagged (R, m) iteration.
   - No grid requirement. Step 5′ found m not grid-converged (|r64/r48−1| = 3.0%, 2.7%, 2.1%), yet the plan smokes at n48.
   - The operator response diverged at n32 (fp72). The entry never says that m may be unbounded at a⁵ states, where S1 is built from a longer memory, or what follows if it is.
   Only "θ<0 → INVALID" is stated.
5. The A6″ gate is incomplete. "N and Γ at one angle … threshold 10%" leaves open which angle (earlier gates used every angle, and the largest gap is at π/2), which norm, which solved state (n, window), and what happens if the threshold is exceeded. Whether the operator-triad fuller version keeps per-triad energy conservation and F≥0 is also not stated.
6. Errors in the lemma's text:
   - The weight w_i=⟨e_i, W R e_i⟩/tr(WR) is wrong. The weight that reproduces m=Re tr(WGR)/tr(WR) is e_i†W R W e_i.
   - "ln m = −⟨λ⟩τ + ½Var τ²" holds only for λ independent of τ. With S1(τ) there is a −½⟨λ′(0)⟩τ² term. It cancels in ln m − ln g, so the conclusion stands.
   - "Equality iff all λ_i equal" should say equal on the support of w.
7. The lemma's η is incomplete. 9.17:1522 gives the a‴ rate as "η_A7 plus … a_k(q) (9.8)". The code (memory.solve_g with B=…, called with B in fp81) also includes the shear-weight term B@H_q, and Σb<0 (9.11 corrections). I checked that η = −Re tr(W P(G7+S1)R)/tr(WR), using the same W-orthogonal smooth space as the Sl·S operator (markov.A6Modes, solve.sol_basis_smooth). So "exactly the energy-weighted Rayleigh quotient of A7+S1 (+shear weight), excluding L" is correct. "= Σ w_iλ_i" holds only under the diagonal hypothesis.
8. Evidence scope is left out.
   - Step 5′ item 7 says the fp81 numbers describe A6 only at the interpolated n32 a‴ background, made with the old G7. 9.17's "Measured" does not say this.
   - The "1.12-1.38 at n64" values are not from a deciding grid while n80 is pending.
   - The split (0.259, "29%") is n48 only. The margin above 0.244 is 0.015, close to the n48→n64 shift at π/2 (+0.013 in r_full).
   - At φ=0, 1.096 against 1.087 is within that grid error.
9. Smaller points:
   - "Longer memory raises θ" assumes a⁵ memory is longer at its own fixed point. A larger ∫m also strengthens S1 damping, so this is not established.
   - The known MLRA failure, memory too long at low Re (GRH 1992, 9.8 addendum), is not recalled for a rival that lengthens memory.
   - The limit a⁵ → a⁗ (scalar, L-free generator) is not stated.

WHAT THE ENTRY MAY CLAIM: Under commuting, W-self-adjoint, diagonal generators, the scalar memory is a Jensen lower bound on the energy-weighted memory. At the interpolated a‴ n32 background (screen-grade), the operator memory is longer than g at every angle. Removing lift-up lowers the π/2 excess from 0.366 to 0.259 (n48).
WHAT IT MAY NOT CLAIM: that rate spread is measured to dominate; that A6 is biased short in general or by construction; any sign for the non-normal part; grid-converged sizes; that A6″ is a⁵'s only remaining shortcut.

NOT CHECKED: I did not re-run the fp81 logs, because each takes more than 10 minutes. The noliftup and n64 variants need env settings that verify_logs does not pass, and its tolerance (absolute 0.1) is coarser than the 0.015 margin, so a re-run could not confirm the split anyway. I did not read 9.2's triad derivation beyond lines 469-490. I did not check that ops.solenoidal matches the smooth_projector columns exactly. I did not check the prior art.

Files: /home/user/transition-research/reports/turbmom_ops/first_principles/DERIV_LRA_T.md (1513-1564), /home/user/transition-research/reports/turbmom_ops/first_principles/NOTES.md (1122-1147), /home/user/transition-research/reports/turbmom_ops/first_principles/fp81_a6_gate_resolved.py, /home/user/transition-research/reports/turbmom_ops/first_principles/lra_t/memory.py
