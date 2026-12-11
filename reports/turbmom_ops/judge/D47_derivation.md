# Judge report: D47 (DERIVATION mode)

Stored verbatim. Derivation by the former `nonlocal` lead, branch `line/scalesource`, commit 42ecff8 (backlog I9).

## Report 1 (2026-12-11)

```
JUDGE REPORT  mode=DERIVATION  item=D47  commit=42ecff8
VERDICT: UNSOUND
The ν-free, single-intensity core (L1-L3) is correct. But the class named in the falsifier includes ν, and I built a closure in that class that fixes κ. The counterexample breaks A1, which the entry says no counterexample could do. The list of scale sources is only asserted to be exhaustive, and the class does not say whether spatial derivatives of the intensities count as members, so membership cannot always be decided.

FINDINGS (most serious first)
1. Counterexample inside the stated class (D47 §6, derivations.md:4118-4120; §3 "Viscosity supplies only ν/u_τ", :4090-4091). The falsifier's class is "τ, intensities, S and ν". I worked in plus units with z = κy⁺ and took ν_t = (q²/S)·G^p with G = νS/q² (the group L1 allows), p ≠ 0, h constant. Momentum then gives q⁺² = A z^{2β}, with β = p/(2−2p) ≠ 0. In the energy equation, production is 1/z and dissipation is a function of z alone. Diffusion appears as κ²·T(z), with T ∝ z^{4β−1} ≠ 0. I chose g(G) as a sum of two powers of G (positive, local), with one coefficient set by a target κ0, so that 1/z − D(z) + κ0²T(z) ≡ 0. A log layer with any κ ≠ κ0 then leaves a residual (κ²−κ0²)T(z) ≠ 0. So S = u_τ/(κ0 y) is a solution and no other κ gives one: κ is determinate. The price is intensities that drift with Reynolds number (q⁺ ∝ y⁺^β). Nothing in 𝒦 or A1-A3 excludes that, although it is unphysical. The claim that a counterexample "would break A2 or A3" is wrong: this one breaks A1, read as a statement about the closure (A1 is worded as a property of the flow). §8(c) admits the viscous case is "not worked out", yet §3 and §6 state it as settled. Done by hand algebra; I ran no script for it.
2. The list of sources is asserted, not proved (:4082-4091, "at high Re only these remain"). No argument shows the five sources exhaust the possibilities, and sources 3 and 4 are not defined as disjoint. Item 1 above is one omission (singular dependence on νS/q²). A second is a term in the second derivative of the intensities that is not a divergence. Write ∂y = (S/u_τ)∂ξ with ξ = U/u_τ. Then a term like (q³/S)q″ contains (S′/S)q_ξ, which equals S·(−κ q³q_ξ/u_τ²) in a log layer, so κ appears explicitly. I did not show that consistent solutions exist with varying anisotropy. Even so, item 2 of the list covers only "higher derivatives of the mean", not of the intensities.
3. Class membership is undecidable (:4074-4076, A3 :4098). The class never says whether gradients of τ or q_i are admitted, yet its own diffusion term uses ∂y q². By the ξ-substitution I checked: closures with first derivatives and divergence-form transport stay degenerate. Non-divergence second derivatives are not covered by L1, which counts no derivatives.
4. L2 is proved only for one intensity at constant q (script: Pi = q/u_τ only). "Several intensities add only more ratios" (:4076) is not checked. With n intensities, momentum fixes one combination and A2 no longer makes Π constant, so the diffusion terms do not drop out. I checked on paper that, under the ξ-substitution, the ν-free system with divergence-form transport is autonomous in ξ with no S left. So the conclusion holds there, but the entry's proof does not cover it.
5. Screen-grade numbers in a shared derivation (:4108-4113). "max/min 1.10-1.12" and "spreads 1.6 and 3.3" come from the I7 audition, which the backlog marks screen-grade with "numbers stay on the branch". They are used to explain a result ("which is why the coefficient was flat"). The disclaimer at :4114 does not cancel that use. The S3/S5 results (:4115-4116) are stated as fact with no screen-grade tag.
6. L4 fixes κ only for a given q (κ = C²(q/u_τ)³/c). The I7 energy equation is not checked, so "the source does supply the missing scale" is shown only for the momentum equation.
7. Citation: von Kármán 1930 (:4086) is not in reports/turbmom_ops/papers.md. Pope 2000 is.

WHAT I VERIFIED: I ran `tools/verify_logs.py --jobs 2 validation/turbmom_d47_scale_source.py`: OK at 42ecff8. I re-derived L1 (null space τ^(−1/2)q; with ν the second group is νS/τ, the same as νS/q² once τ ~ q²), the constant-q energy residual S·q²(m−g) in L2, L3, and the κ formula in L4. Pressure-strain (rapid ∝ Sq², slow ∝ εa_ij), time-derivative terms and Lagrangian history terms all vanish or stay homogeneous in S in steady parallel flow: no counterexample there. Anisotropy ratios with divergence transport: no counterexample (finding 4). The entry claims no prediction and calls itself a class statement: honest on that point.

WHAT THE RESULT MAY CLAIM: in a parallel constant-stress layer, a steady ν-free closure that is single-intensity and S-homogeneous (in which ν_t, ε and the diffusivities depend only on τ, q and S, with divergence-form transport) leaves κ undetermined. Under A2, either no equilibrium exists or every S(y) is a solution.

WHAT IT MAY NOT CLAIM: that the result holds for the class with ν; that the five (or four) sources are exhaustive; that a counterexample must break A2 or A3; that viscosity "cannot" fix the log layer; that the multi-intensity case is proved; anything supported by the I7 or S3/S5 numbers.

NOT CHECKED: whether the solutions in item 2 exist; the scout's corollary on velocity-difference criteria; the I7 branch and the nonlocal sketch files (not in this worktree's scope); prior-art novelty.

Files: /tmp/claude-0/s/755704392552/scratchpad/wt_d47/reports/turbmom_derivations.md (D47 at 4058-4135), /tmp/claude-0/s/755704392552/scratchpad/wt_d47/validation/turbmom_d47_scale_source.py and its .log.
```

## Report 2 (2026-12-11, revision 1 at 23e3246)

```
JUDGE REPORT  mode=DERIVATION  item=D47  commit=23e3246 (revision 1)
VERDICT: SOUND WITH LIMITS
The narrowed statement holds only if the turbulent stress equals u_τ² exactly, with the molecular stress dropped. L2 assumes this without saying so, and once the term is restored a closure inside 𝒦₀ fixes κ.

FINDINGS (most serious first)
1. Unstated hypothesis in L2, with a counterexample inside 𝒦₀ (derivations.md:4065-4066 vs :4076; A1 :4087). Item 2 states the governing equation as ν dU/dy + τ_t = u_τ². L2 then writes "q² m(Π) = u_τ²" and so drops νS. L1's Π = q/u_τ uses the same step (τ = u_τ²). A1 makes only the closure ν-free, not the momentum balance. I kept νS (plus units) and took a 𝒦₀ closure: m = 1, g = Π², h = 1, so A2 holds and m(Π*) = g(Π*) at Π* = 1. Momentum then gives S = 1 − Π². With Π = 1 − p, energy reduces at leading order to (ln S)″ = 2S². Its first integral is (ln S)′² = 2S² + C. Only C = 0 gives an algebraic S, namely S = 1/(√2 (y⁺+y₀)). That is a log layer with κ = √2 fixed. In general κ² = (G′−F′)/H at Π*, where F = Π²m, G = Π²g, H = Π³h. Here q⁺ tends to a constant (p ~ 1/y⁺), so the "intensity drift" cost in 5.5 does not apply. Done by hand algebra; no script run for it. Reading A (τ_t ≡ u_τ², the inviscid overlap) gives the theorem. Reading B (item 2 as written) gives a determinate κ. The entry must state reading A as a hypothesis. This is the counterexample you asked me to look for; report 1 also missed it.
2. Leftover overclaims in the script (validation/turbmom_d47_scale_source.py docstring and comments). L2 is still described as "the most general closure built from those quantities". L4 still says "showing the source supplies the missing scale", and a code comment still says "several intensities add only more ratios Pi_j". These contradict the entry's narrowing (report 1 findings 4 and 6).
3. Item 5.5 (:4098-4100) reads "can make κ determinate, at the cost that q⁺ then depends on y⁺". That cost is shown only for the power-law construction. 8(b) correctly says it is not general, but 5.5 reads as general, and finding 1 is a case without drift.
4. Citation: "von Kármán's length" (:4095) still has no entry in papers.md (I grepped: no match).

Report 1 items: 1 resolved (recorded as escape 5 and in 8(b); falsifier now restricted to 𝒦₀). 2 resolved (item 5 headed "Conjecture (not shown)", "neither proved exhaustive nor disjoint"). 3 resolved: 𝒦₀ now excludes gradients of τ and q and fixes the transport form, so membership is decidable. Small gap: "production" is not defined; L2 takes it to be ν_t S², and any S-homogeneous form gives the same result. 4 resolved in the entry (5.7, 8(c)) but not in the script (finding 2). 5 resolved: a grep finds no "1.10", "1.12", "1.6", "3.3", "max/min" or "spread" in D47, the S3/S5 results are gone, and §7 says "not used". 6 resolved in the entry (:4107). 7 is partly open (finding 4). Heading, status line and statement match the narrowed claim apart from finding 1.

(d) Check V is labelled honestly: "momentum step only" and "energy step ... not re-checked". q² ∝ (Sν)^{p/(p−1)} agrees with report 1's β. Its symbol p is declared positive, so p < 0 is not covered and p = 1 is singular. Minor.

WHAT IT MAY CLAIM: in a parallel layer where the turbulent stress equals u_τ² (molecular stress neglected), a steady 𝒦₀ closure leaves κ undetermined. Under A2, either no equilibrium exists or every S(y) solves the equations.

WHAT IT MAY NOT CLAIM: the result with the governing equation of item 2 as written (with ν dU/dy); that a determinate κ requires the closure itself to depend on ν, or requires intensity drift; anything about multi-intensity closures, the exhaustiveness of item 5, or source 2's energy equation.

NOT CHECKED: numerical integration of finding 1's ODE (hand asymptotics only; I ran no new script, per my brief); report 1's energy step for the viscous escape; prior-art novelty; files outside D47, the script, the log and papers.md. Ran: `tools/verify_logs.py --jobs 2 validation/turbmom_d47_scale_source.py` at 23e3246: OK.

Files: /tmp/claude-0/s/755704392552/scratchpad/wt_d47/reports/turbmom_derivations.md (D47 at 4058-4126), /tmp/claude-0/s/755704392552/scratchpad/wt_d47/validation/turbmom_d47_scale_source.py, /home/user/transition-research/reports/turbmom_ops/judge/D47_derivation.md
```

Parent note: finding 4 is out of date. von Kármán (1930) was registered in the paper register on main at a49983d, after the judged commit was cut.

## Report 3 (2026-12-11, revision 2 at 5190e1c)

```
JUDGE REPORT  mode=DERIVATION  item=D47  commit=5190e1c (revision 2)
VERDICT: SOUND WITH LIMITS
Statement 1 is now complete under A0-A3, and Statement 2 is mostly worded with care. But the heading and item 6 still state the result without A0, and the F1 numbers have no committed convergence check.

FINDINGS (most serious first)
1. The heading and the falsifier still contradict F1. Heading (derivations.md:4250): "a single-intensity, S-homogeneous, ν-free closure leaves the log layer undetermined". It carries no A0. Item 6 (:4319-4320): "Falsifier: a closure in 𝒦₀ with a determinate log layer. L1-L3 say none exists under A2." F1 is a closure in 𝒦₀ that selects κ. Both sentences claim more than Statement 1.
2. "Determinate" is stronger than Statement 2's "selected if a log layer exists". 5.5 (:4306-4307) says "F1 is a determinate κ with no drift", and 8(b) (:4326) says "items 5.5 and 5a show a determinate κ is possible". Statement 2 itself (:4283-4287) is properly conditional: it says "can", "exists only if the inner solution lands on C = 0, which F1 does not show", and it rests on one example stated as existential.
3. The wall boundary conditions are not stated, and the "inner/outer" framing hides that the question can be decided. Momentum q⁺² = 1 − S⁺ is exact from the wall, so the F1 ODE and its first integral hold over the whole layer, with S = 1 at the wall. I evaluated the first integral there: w²(S=1) = 1/3 + 2C. A zero-flux wall condition (w = 0) gives C = −1/6, which is not the separatrix. On C = 0 the wall flux is nonzero (|w| = 1/√3) and S′ is singular at the wall. The entry flags existence as open (:4286, 8(b′)), but it does not say which wall conditions are meant, and "outer equations" (:4285) is a misnomer.
4. (c) Convergence: the committed script runs one tolerance with one method (LSODA, rtol 1e-12). The log shows no two-resolution check. I reran four ways (LSODA at 1e-12 and 1e-9, DOP853, Radau) and all agree to 4 digits: C=0 gives 1.4172/1.4145/1.4142, and C=1e-8 gives 1.4174/1.4291/3.0863. So the numbers stand, but the project rule is not met in the committed log.
5. Labels: "y+ − y0 = 1e2…" in the log and "10², 10³, 10⁴ wall units" at :4280 are values of the integration variable, counted from S = 0.05 at t = 1. They are not wall distances, because no wall is constructed. The script prints a stale "revision 1" header. Its docstring omits F1 and V. Docstring L4 asserts that every free shear layer has U″ = 0 "inside its stress-carrying region", which the script does not show.

Checks I made myself:
- First integral: re-derived by hand from m=1, g=Π², h=1, ν kept: S²(1−S) = ½((1−S)S′/S)′, and w ww′ gives w² = 2S² − (8/3)S³ + S⁴ + 2C. It is correct.
- κ_eff: on C=0, κ_eff = √(2 − 8S/3 + S²)/(1−S) ≈ √2(1 + S/3). At t=1e2 (S ≈ 0.0063) this gives 1.4172, which matches.
- The general formula κ² = (G′−F′)/H is marked "not re-derived here" (:4281-4282) and is listed in 8(b′). That is adequate.
- (a) Statement 1 is complete: under A0, Π*²m(Π*)=1 has a unique root by A2, so q is constant, transport vanishes and the energy residual is S·q²(m−g). A0 sits in the statement (:4273-4275) and in the table (:4292). "Production" is now defined (:4264).
- (e) Report 2 finding 2 is resolved: a grep finds no "most general", "supplies the missing" or "more ratios". Finding 3 is resolved: 5.5 now limits the drift cost to the power-law construction. Report 2 finding 4 (von Kármán) is in papers.md:427.
- verify_logs: OK.

WHAT IT MAY CLAIM: under A0 (molecular stress dropped exactly), a steady 𝒦₀ closure under A2 has either no constant-stress equilibrium or an arbitrary S(y), so κ is undetermined. With the molecular stress kept, one 𝒦₀ example has a one-parameter family of solutions, of which only C = 0 is logarithmic, with κ = √2 and q⁺ → 1.

WHAT IT MAY NOT CLAIM: the heading or item 6 without A0. That F1 produces a log layer, or that κ is "determinate", from any wall condition. That F1's behaviour is generic in 𝒦₀, or that the κ² formula is established. That the ODE numbers are convergence-checked in the committed log.

NOT CHECKED: an independent quadrature of y(S) (my brentq bracket failed, so I used the asymptotic expansion instead); items 5.6, 5.7 and 8(c)-(e); prior art; files outside D47, the script, the log and papers.md.

Files: /tmp/claude-0/s/755704392552/scratchpad/wt_d47/reports/turbmom_derivations.md (D47 at 4250-4336), /tmp/claude-0/s/755704392552/scratchpad/wt_d47/validation/turbmom_d47_scale_source.py, /tmp/claude-0/s/755704392552/scratchpad/wt_d47/validation/turbmom_d47_scale_source.log, my rerun script /tmp/claude-0/s/755704392552/scratchpad/d47chk.py
```

Parent note (2026-12-11): revision 3 (2484df2) applies report 3's five fixes. It was not sent to the judge again. The parent replayed the log at merge and checked by reading that the heading and the falsifier carry A0, that the wording is "selected, if a log layer exists", and that the entry states that with a zero-flux wall the example produces no log layer.
