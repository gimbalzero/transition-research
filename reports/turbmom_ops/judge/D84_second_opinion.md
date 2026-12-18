JUDGE REPORT  mode=DERIVATION  item=D84  commit=2ad9b011ab6c5354f426b233b13c39ba9863586e
VERDICT: UNSOUND
The overlap identities survive, but the amended existence and joint-limit claims exceed the proof.

FINDINGS (D denotes reports/turbmom_derivations.md, N and E the numeric and exact turbmom_d84_kappa scripts)

1. D14233–46, 14390–94, 14564–85, claims/D84.json:221–227. Non-uniqueness is weaker than an open interval. A regular expansion at one boundary supplies neither global continuation in λ nor preservation of stress bounds along it. If existence for every coefficient is built into A84.1, it is assumed. The amended subsets make the examples meaningful, but excluding incompatible limits does not identify a unique maximal subset. F1 is analytically soluble (S+ = 2/(1+√(1+4ℓ+²))), absent from N. Neither F3a nor F4 has an exhibited joint wall member. Non-identification within a family does not exclude a parameter-free member (D14312–14, 14508–11).

2. D14258–68, 14426–31, 14572–81. W3 gives isotropic normal stresses 2k/3 ~ y², incompatible with v² ~ y⁴ even within limit 1. Its unique wall-free low-Rt decay exponent is 5/2, never the listed Saffman 3/2 (N162–76). F1/F2 supply no normal stresses for a Schwarz check. Fixed coordinate covariance does not prove 2-D material frame indifference. In particular, for planar anisotropic R and added spin W, P = −AR−RAᵀ changes by −[W,R], so the IP production combination changes by −(1−C2)[W,R], whereas the transformed material derivative gains [W,R]. E161–72 supplies no rotating-frame balance. L84.6 is unestablished.

3. D14335–39, 14373–81, E98–144. Differentiating the fluxes gives 3c₃ε₁y²/σ_ε and 8c₃a₂y³/σ_k at earliest. For ω ~ By⁻² the leading turbulent flux is constant, hence relative O(y⁴) under regular expansions. p(p−1)=6β*/β_w gives p=2 at ratio 3. Daly–Harlow O(y⁶) presupposes v² ~ y⁴. These orders are conditional. In the displayed F3a equation, if Cε2 f₂ tends to 7/5 also at the wall, destruction diverges as y⁻² while viscous diffusion stays bounded and production is O(y). The regular ε expansion then fails. E checks only diffusion and the k balance. Distinct wall damping is allowed but joint compatibility is unproved.

4. D14588–14615, E217–47. The dilation works for effective diffusivities multiplied by λ (both k–ε denominators divided by λ), with the stated exclusions. Front exponents, existence and conservation of homogeneous integral invariants survive rescaling. “Any condition” fails since front speed scales by √λ and flux amplitudes change. Inequalities can intersect at one point. No omitted exact amplitude constraint established here. Instantaneous blocking alone gives no finite-time transport level. Inhomogeneous rapid distortion and flux realizability remain open. D14458–61's high-Re necessity does not follow.

5. Both python tools/verify_logs.py --jobs 1 replays passed separately with pinned packages. N.log:5–41 shows maximum relative grid differences 0.00015 (four fixed-σ* W3 fits) and 0.00014 (three W2 fits). Only fine-grid wall diagnostics are printed, joint W3 has one grid, and decay has one integration. D84.W3's checks allow 0.01 and 0.0005 versus stated 0.006 and 0.0002 (JSON:236–250). N3–7 still assigns W3 to F3a contrary to D14624–27.

6. E44–52,68–81,115–126,155–198, N49–59,180–195,232–54. P=ε and constant overlap stresses give the stated κ² scalings. Crow fixes C2=3/5. Wall and decay ratios follow from limits, cw1 from overlap consistency. W3 α, β*, high-Re ratio, σ*, σ, damping scale and blend, W2 κ, m=2 (wall order given linear ν̃), cb1, cb2, σ, cw2, cw3, cv1, F1 A and κ, F4 C1, Cε1, Cε2 and ce are witness choices or reference inputs except where constrained above. No data calibration demonstrated here. RNG premises and Baumert ζ=1 correctly fall outside L84. The committed prior_art_reports/d84_kappa_impossibility_before.md:20–22 gives 1986 Cμ=0.0837 versus recalled 0.0845 and distinguishes the calibrated 1992 extra term.

WHAT THE RESULT MAY CLAIM: Formal positive-imbalance scaling and discrete numerical non-uniqueness under reduced tests.
WHAT IT MAY NOT CLAIM: Joint L84 satisfaction or a class-wide impossibility.
NOT CHECKED: External texts, unsolved variants or continuous existence. No blind prediction or measurement band applies. Freeze 7111cd4 precedes scripts 17fa761 and amendments 5e7d314.

Differences from the first judge

I agree with rev1 and rev2 on overlap scaling, the grid distinction and the absence of solved standard F3a and F4 witnesses. I disagree that the wall interval and joint limits survive as stated. The sample-to-interval inference, normal stress, decay and frame issues affect the theorem itself. At 2ad9b01, D84_derivation_rev3.md repeats rev2 verbatim plus seven lines of git output (lines 64–70). I could not verify a distinct third ruling.

UNSOUND
Required fixes by finding number
1. Unsupported interval and class inference.
2. Incomplete limit accounting and invariance claim.
3. Conditional wall compatibility.
4. Excess dilation and necessity claims.
5. Numerical scope and evidence labels.
