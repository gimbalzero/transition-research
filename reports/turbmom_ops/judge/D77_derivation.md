# Judge report (verbatim): D77, DERIVATION at 1c4e53eb

Stored as returned by the judge on 2026-12-16.

JUDGE REPORT  mode=DERIVATION  item=D77  commit=1c4e53eb
VERDICT: SOUND WITH LIMITS
The algebra holds and reproduces, and the negative conclusion stands. But the entry overstates three things: how general its negatives are, how exact its brackets are, and how far the regularity conflict reaches. The ledger wording below must be narrowed.

FINDINGS (most serious first)
 1. The regularity conflict depends on how it was posed. E3, Q2 and §8(i) (derivations D77 §3, §5, §8) are derived in the inviscid limit with D = 1, and they rely on A77.1's clause that ν_t is "finite, non-zero". In the coded rule at finite Re, D = 1 − exp(−d_w⁺√τ̂/A) (src/turbmom/sigma.py:131) gives D ∝ ζ^½ at the centre plane, where the stress is viscous and S ∝ ζ. Then ν_t ∝ |ζ|^(2p+2), which is even-analytic for p = 0, 1, 2, …. So p = 1 is regular, lies inside ½ < p < 3/2, and gives W(1) = +3.46. Q5 lists the vanishing-ν_t option for the jet, but E3 leaves it out for the channel and pipe. The conflict therefore needs the measured non-zero centreline ν_t, not regularity alone. "Regularity asks p = −½" and "no single power meets regularity and the wake sign" hold only in the inviscid limit with ν_t ≠ 0. My own algebra, not checked by the script.
 2. "The exact conditions contradict each other" (§5, Result for p) is mislabelled. Of the three conditions, E5's wake sign is a data reading. E4 is hypothetical: in the coded rule τ̂ comes from the momentum balance (sigma.py docstring "tau = |tau_balance|/tau_w,own"), not from the solution. Only E3 is a consequence of the governing equations, and only under A77.1.
 3. The lower bound p > ½ rests on a margin of +0.27 (log, line P8). That margin uses the rule's own fitted κ 0.401 and B 5.06 (from A 25.2), and it compares Re_τ 2004 data with an infinite-Re W. With κ 0.40 and B 5.5 my arithmetic gives −0.22, so the sign can flip. The entry does not disclose that the bracket depends on the fitted κ and A. q > 0 (margin 1.41) is robust to this.
 4. "Not derivable" is stated in general (title, §5, §8, claims Rp/Rq/Rc), but what is shown is narrower: not fixed by conditions P1–P8, Q1–Q6, C1–C8, K1–K3 and A1–A4 within the coded algebraic form. P7 (marginal stability), K2 and A3 are dismissed by assertion with no computation ("no condition the author could write down"). For κ and A, nothing beyond K1 and the monotone B(A) was attempted.
 5. "c > 1 (exact)" (title and claim Rc) is proved only for the linearised far plane wake similarity solution (E8 and E9). c is also used in the boundary layer (Y_e = y_r + c(y_1% − y_r)), in jets and in the mixing layer, and no proof is given there. The monotonicity of σ/κ² in c is checked at only six points.
 6. The check script covers the symbolic steps E1, E4, E7, E8 and E11. It is weaker elsewhere:
    - E3's exponent relations S ∝ ζ^(½−e) and ν_t ∝ ζ^(e+½) are hard-coded, not derived.
    - E6 checks (1−η) − (1−η) = 0, which is a tautology.
    - P2/P4, Q2, Q5, C3–C5 and K1 are print statements only.
    - Q4's wedge construction (angle βy/R) is written into the code without stating why.
 7. E8 is genuinely independent of the solver. It is the exact solution of the solver's own ODE (sigma.py:_shoot_f, w = ξf; Λ = κH(Y+ξ, Y−ξ)), and it reads no solver output. σ = 0.0695 matches turbmom_d59_compare.log:13 (0.0695/0.0695), and ξ_1% = 1.574. This checks the algebra and the code only, as the entry itself says. The claim that the log was opened after E8 was evaluated cannot be verified: both are in one commit.
 8. Order of work: 470599a is a strict ancestor and holds §0 only. It contains no derived values beyond the disclosed known outcomes (p = 0, p = ½, q = p), and the P5 outcome is declared as "worked out in the head". Every §0 condition is addressed in §5, none was added afterwards, and no fit is presented as a derivation. C7 is correctly ruled inadmissible.
 9. Scope gap: the registry on main (constants/principle.json) also lists s = ½, the 0.5 mixing-layer centre level and the min() structural choice. D77 does not examine any of these. The count "six independent" is not reconciled with the registry, which is absent at 1c4e53eb.

WHAT IT MAY CLAIM (ledger wording): within l = κDyτ̂^p(r/r_w)^q and the linear edge branch, the conditions listed in §0 do not fix p, q, c, κ or A. W(p) = −H_{½−p}/κ is exact for the inviscid rule. The far plane wake has the closed form E8. Y cannot equal the velocity front for a linearly vanishing length. c > 1 holds in the far plane wake. c is a single constant with the 1% threshold. A maps one-to-one onto B. For κ 0.401 and A 25.2, the measured Re_τ 2000 signs give ½ < p < 3/2 and q > 0.

WHAT IT MAY NOT CLAIM: that the constants cannot be derived at all; that regularity alone conflicts with p > ½; that "exact conditions contradict"; that c > 1 is exact for the boundary layer, jets or mixing layer; anything about s, the mixing-layer level or min().

NOT CHECKED: Millikan, Malkus and Galbraith (cited from memory or second-hand). Whether the measured centreline ν_t is non-zero within the data spread. Monotonicity of σ(c) beyond the logged points. That the data README bands agree with the values read.
Ran: git merge-base/show/diff on 470599a and 1c4e53eb, and `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d77_constants.py` → OK. This used a temporary worktree under the scratchpad, since removed.
