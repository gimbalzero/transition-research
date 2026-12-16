# Judge report (verbatim): D77 revision 1, DERIVATION re-review at 507a58d8

Stored as returned by the judge on 2026-12-16. The first report is [D77_derivation.md](D77_derivation.md).

JUDGE REPORT  mode=DERIVATION (re-review)  item=D77 rev 1  commit=507a58d8
VERDICT: SOUND WITH LIMITS
The narrowing is done, the order of work holds, and the negative conclusion stands (if anything it is stronger). But the "finite-Re regular set" is a leading-order set only, and labelling it regular or exact overstates it.

FINDINGS (most serious first)
 1. The regular set is a leading-order result. R1a (script `sp.limit(D/ζ^½)`) keeps only the first term of D = 1 − exp(−aζ^½), with a = Re_τ/A. The next terms of D² are a²ζ(1 − aζ^½ + …), and y = h(1 − |ζ|) adds powers of |ζ|.
    - For p = −1 this gives ν_t = ν₀(1 − a|ζ|^½ + …), which has a cusp at ζ = 0 and breaks A77.1's smoothness (derivations line 10904).
    - Every integer p gets a |ζ|^(2p+5/2) term, so under strict even-analyticity the set is empty.
    - {−1, 0, 1, …} is therefore the set of allowed leading exponents. Claim D77.R1a2 is labelled "exact"; it is conditional on A77.1 and on the leading-order expansion.
    - "No member survives" is not weakened by this.
    - This is my own algebra. The script does not check it.
 2. S1 is an extrapolation across two decades. The expansion holds for ζ ≪ 1.6e-4, but the data used start at ζ = 0.03.
    - ν_t ≠ 0 is real. I recomputed it two ways from the committed .prof: the total-stress identity gives 0.062, and −uv⁺/S⁺ from column 10 gives 0.064 at ζ = 0.03. With −uv⁺/S⁺ it stays at 0.062 down to ζ = 0.004.
    - No committed file gives a spread for ν_t; the channel README states none. "Within its spread" therefore means only that 0.06 is far from zero.
    - At ζ = 0.03 the data reject p = 1 and p = −1 through their outer scaling (my arithmetic: about 0.002 and 2.3, against 0.063), not through the core class. The entry discloses that the step to ζ = 0 rests on A77.1. The same caveat applies to "T1's data contradict" for p + q = 1.
 3. The 2.3 u_τ miss appears only in the text (2.921 − 0.35 − 0.272); no log line gives it.
    - It uses κ 0.401 (in W and in the core cut) and B(A 25.2) = 5.06. The S5 bullet in §12.3 does not say so; only §12.2 labels the 0.27.
    - The 0.35 offset is calibrated on the fitted p's own estimate. That correction was not in §11.
    - The rejection itself holds: an uncorrected 2.9 exceeds every margin in R1g (−0.22 to +0.75).
 4. Order verified with `git show`. 72f8c98b (parent 5626509) changes only derivations.md. It holds S1–S5 and T1–T4 and the disclosed expected set, with no outcomes. Two deviations after it, neither of which changes an outcome:
    - the core-cut estimate in S5;
    - T2 evaluated with S2's p = 1, although §11 makes T2 conditional on S1–S5 selecting a member, and they selected none.
 5. 0.361 is handled honestly. It was disclosed before evaluation, it is labelled not blind and not zero-constant in §12.3, in claim R1f and in log line 120, and it is not claimed as a derivation.
 6. Script.
    - `verify_logs --jobs 2` gives OK, and `check_claims.py` reports 0 failures.
    - Now derived or checked in the script: E3's exponents, E6 (from the momentum balance), P4, C3 (residuals 0) and C5.
    - Still asserted or hard-coded: K1; the jet regular-q list in T4 (the script does not reuse `nq`); the S2 bracket; and "pipe set = channel set".
 7. Status of my first-report findings:
    - Resolved: 2, 3, 4 (P7, K2 and A3 marked not attempted), 5 (far plane wake only; the 400-point check labelled a numerical witness), 7 (withdrawn) and 9 (registry scope stated).
    - 6: mostly resolved (see 6).
    - 8: stands.
    - 1: partly resolved (see 1–3).
    - The original §5 and §8 wording is still in the file, superseded by §12 as stated in §12.

WHAT IT MAY CLAIM (ledger wording)
Within l = κDyτ̂^p(r/r_w)^q and the linear edge branch, the conditions in D77 §0 and §11 do not fix p, q, c, κ or A; P7, K2 and A3 were not attempted.
W(p) = −H_{½−p}/κ is exact for the inviscid rule.
The far plane wake has the closed form E8.
Y cannot equal the velocity front for a linearly vanishing length.
c > 1 holds in the far plane wake, where c and the 1% threshold form one constant.
A maps one-to-one onto B.
With κ 0.401 and A 25.2, the Re_τ 2000 signs give ½ < p < 3/2 and q > 0. The lower bound can flip with other κ and B; q > 0 is robust.
With the coded damping at finite Re, the leading-order exponent condition allows p and p + q in {−1, 0, 1, …}. None of these gives an analytic ν_t once subleading terms are kept, and no member survives S1–S5 and T1–T4 as committed at 72f8c98b.

WHAT IT MAY NOT CLAIM
- That the constants cannot be derived at all.
- That p = −1 is regular.
- That the data resolve ν_t inside ζ < 1.6e-4.
- That 2.3 u_τ is independent of the fitted κ and A.
- Any support from 0.361.
- Anything about s, the 0.5 centre level or min().

NOT CHECKED
- The pipe ν_t cross-check against its u_z u_r column (I did the channel only).
- Millikan, Malkus and Galbraith (still cited from memory).
- Whether the R04 and R16 values quoted in S5 match those results.

Ran: `git fetch`; `git show` and `git diff` over 1c4e53eb..507a58d8; a temporary worktree at /tmp/d77judge (since removed); `python3 tools/verify_logs.py --jobs 2 validation/turbmom_d77_constants.py` (OK); `tools/check_claims.py` (0 failures); a one-off read of data/channel_dns/hoyas_jimenez_Re2000.prof to compute ν_t.
