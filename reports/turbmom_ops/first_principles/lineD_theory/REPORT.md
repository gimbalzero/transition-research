# Line D (theory) report, final, 2026-12-13

Everything here is screen-grade: nothing goes into the scoreboard, README, ledger or a numbered result. Three
questions were asked. Q1: where the replacement rate comes from. Q2: what the factor of two is. Q3: what the prior art
is, read in full. Files: `Q1_replacement_rate.md`, `Q2_factor_of_two.md`, `Q3_prior_art_in_full.md`, `NOTES_D.md`,
the freezes `LOOPD1-3_FREEZE.md`, logs `fpD*.log`, five subagent reports (`agent_report_*.md`, stored verbatim).

## Q2, the factor of two: answered and checked independently
- Derived: the Gaussian short-time curvature of the Lagrangian correlation has two equal pairings, so the LRA
  response equation needs a factor 2 (the derivative of a square in the pressure). In the convention
  `<u_i u_j> = int Q_ij d^3k` the printed equations (21), (23) of Yoshida, Ishihara & Kaneda (2003) lack it.
- **LOOPD1 (frozen, blind on K_o): PASS.** `K_o = 1.722` with the factor (published 1.72), 1.367 without.
  `I = 1.187`. Converged (two resolutions agree to five figures).
- Independent check (subagent, own code): AGREE with every step. Its numbers: `K_o(2) = 1.7223`,
  `I = 1.1874`, `Ihat = 2.2022` at two resolutions. The rerun of `fpD1` is byte-identical to its log.
- Corrections it made, now in Q2:
  - The decay rate 2.07 is a finite-`xi` value; the asymptote is 2.16.
  - "Printed equation is short" holds only in that convention: a different normalisation in the paper is not excluded.
  - It is one blind test plus two supporting consistencies, not "three independent confirmations".
  - A 0.5% gap with Gotoh & Kaneda's 1.73 is unexplained.
- Limit: Kaneda (1981, 1986) were not obtained.

## Q1, the replacement rate: what is proved, what is argued, what failed
**Proved within the model:**
- With a fixed hazard the long-time state is the renewal eigenstate (it is the Malthusian root).
- The growth rate equals twice the shear-stress fraction exactly. So "maximum growth" is "maximum `-uv/q^2`", and the
  ceilings 0.114 (uniform) and 0.127 (coupling) cannot be beaten by any choice of `s`.
- In the uniform form an interior maximum exists whenever the linear flow grows only algebraically.

**Counter-examples:**
- Exponential linear growth (destabilising curvature): the maximum moves to `s -> 0` or does not exist (LOOP6).
- Time: selection by competition needs 160-340/S, but the data have total shear 10-30.
- Cascade exchange between size classes removes the selection argument.
- Coupling: the long-time state is the uninvadable rate, not the diagonal maximum.

**Argued, not proved:**
- Existence and uniqueness of the coupling-form fixed point.
- An interior maximum for the coupling form.
- That the maximum is unique.

**Direction factor `3 n.R.n/q^2`:**
- The contraction `k.Q(q).k` is in the equations (Gaussian curvature and LRA).
- The equal weighting of straining modes, the scalar rate and isotropic re-injection are not.
- Verdict: partly supported, not derived.

**LOOPD2 (invasion test, frozen): FAIL as frozen.**
- Self-check C1 failed: the exact identity `lambda = 2(-uv/q^2)` holds to 0.25% for `s <= 1` but is off by 21% at
  `s = 4`, probably under-resolved lifetimes. That cause was not tested.
- C2 and C3 pass, and there is one crossing.
- The uninvadable rate is `s_E = 0.499` against LOOP4's 0.45: inside the frozen tolerance of 0.05 by 0.001.
- The state at `s_E` passes the Rogers-Moin and Tavoularis-Corrsin criteria.
- Reading: the two rules differ by 11% in `s` and hardly at all in the stresses. Maximum growth is not exactly the
  long-time state of the coupling form.

**LOOPD3 (LRA-derived direction factor, frozen): FAIL as frozen.**
- Self-checks K3 and K4 failed: the binned machinery converges to 2.3-2.7% against the 2% limit.
- Every scored criterion passes:
  - The derived factor selects `s = 0.45`.
  - Straight shear: Rogers-Moin -6, +11, +7, -19%; Tavoularis-Corrsin -1, -5, +5, -6%.
  - S-bend mean errors: 5.5, 13.1, 2.5, 13.0% (limit 15%). Both bend changes are right in sign and size.
- It is not better than LOOP12's guessed factor (3.0, 10.1, 3.0, 13.7%), so the two are not separated.
- The uniform rate is clearly worse (22.6% on `vv`, 22.3% on `-uv`).

## Q3, prior art: answered as far as lawful copies allow; checked independently
- Eight sources were read in full. Weinstock (2013) is unread: there is no open copy.
- Independent check: PASS WITH CORRECTIONS (24 of 31 claims supported). Fixes made:
  - Two factual errors: the growth-rate comparison, and "one paper" for the misprint.
  - Two overclaims: "very probably Weinstock's direction-only form", and the unscoped "no model run on these data".
  - Nearer work added: Zhu et al. (2019) per-wave-vector relaxation, Mann (1994), Townsend (1970), Maxey (1982).

## Novelty of each element (N0-N4 scale of `novelty.md`; standard depth; nothing above N2)
| Element | Rating | Must not be claimed |
|---|---|---|
| Exact Kelvin-mode (RDT) linear core | N0 | anything new about it |
| E1a uniform whole-mode replacement | N1 (moment-equivalent to a per-direction Rotta relaxation; Zhu 2019, Mann 1994; Weinstock unread) | a new mechanism; the equivalence as checked (it is my derivation, unreviewed) |
| E1b direction-dependent hazard, renewal form | N2, nearest work not excluded | new before Kassinos (2026) and Weinstock are read in full |
| E2 rate by maximum growth | N2, nearest not excluded (extremum closures unread) | that it is derived, or that it operates in the data (Q1: it is a max-shear-stress rule, too slow to act) |
| E3 rate `3 s n.R.n/q^2` | N2 | that it follows from Navier-Stokes; that the LRA weight improves it (LOOPD3) |
| E4 carried rate; curved shear and S-bend tests | carried constants N0/N1; the test on these data N2 | that no published model was run on these data |
| E5 size-carrying version, no fitted number | N1-N2 (Mann 1994 lifetime) | anything: it failed its frozen test (LOOP13) |
| LOOPD1 factor 2 | N0/N1 (Gotoh & Kaneda 2023 have the right kernel) | a result; at most an erratum-level remark |
| Q1 identity `lambda = 2(-uv/q^2)` and its corollaries | N1 (energy equation, elementary) | a new theorem |
| LOOP6 negative (max growth fails under destabilising curvature) | N2 | generality beyond these models |

## Limits
- Every number is from a lumped inviscid model and is screen-grade.
- LOOPD1 is blind only on `K_o`. LOOPD2 and LOOPD3 were not blind: the data had been seen.
- Two of three frozen tests failed on their own convergence checks. Their physics numbers stand only as numbers.
- Weinstock (2013), Kaneda (1981, 1986) and the extremum-principle literature are unread.

## Assumptions that broke
- LOOP9's untraced factor came from the printed equation, not from the reduction.
- LOOP11 step 2 ("competition between sizes yields maximum growth") fails on time scale and on class conservation.
- "The diagonal maximum is the long-time state" (LOOP4) holds only to within one grid step.
- The renewal and binned-direction numerics are converged to 2-3% (and 21% at large `s`), not to 2%.

## Next
1. Before any rerun, raise the time resolution of `fp7`'s renewal at large `s` (new freeze) and check C1.
2. Read Weinstock (2013) and Kassinos (2026) in full, then extremum closures (Malkus, Busse, Tao), before any novelty claim.
3. If the rate question continues: take `s` from a response time with `I = 1.187`, not from maximum growth.
4. A flow that separates the weights (strong curvature or rotation) is needed. Straight shear and the S-bend cannot.
