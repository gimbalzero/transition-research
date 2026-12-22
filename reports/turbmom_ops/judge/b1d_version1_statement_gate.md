JUDGE REPORT  mode=GATE  item=B1D version 1 statement  commit=b427351f (main 2b4911e)

**VERDICT: NOT TESTABLE as written.** It becomes **FROZEN WITH LIMITS** once the wordings at the end are in the file verbatim. A diff check is then enough; no new gate is needed.

**Reason.** The six numbers and nearly all forms are the declared ones. But the page gives a wrong wall-speed condition for part of Couette-Poiseuille, names no start for the mixing layer, does not say what happens when its mid-gap jump leaves an input with no solution, and mislabels five calibration rows.

## FINDINGS (most serious first)

1. **[decides] Couette-Poiseuille wall speed.**
   - Section 2.1 says "U(0)=0, U(2h)=U_w" for all 18 rows. That is right for KKH (one wall fixed).
   - CPQS walls move at −U_w and +U_w (`data/couette_poiseuille_cpqs/README_source.txt`). Cheng's move at ±U_c (R43). The difference across the gap is therefore 2U_w or 2U_c.
   - Reading A (the page) and reading B (the data) differ by a factor of 2 in wall-speed difference on 7 rows.
   - Cheng's Re = √(Re_c²+Re_M²) is not defined on the page. Corenflos' h is the full gap (`rows.json` note), which the page also omits.

2. **[decides] The mid-gap jump can leave an input with no solution (Q7).**
   - I compared the two splits as τ₂→0⁺, in the log-layer limit with damping off. The upper-half integral ∫ is 1.414 with the mid-gap split and 0.866 with the whole gap.
   - ΔU therefore jumps up by about 1.37 u_τ. If ΔU otherwise rises with τ₁, a band of (U_w, G) has no solution. A bracketing solver would "converge" on the jump itself.
   - CPQS rows sit near zero wall stress by design. I did not evaluate whether any row falls in the band.
   - This was paper arithmetic on the rule, with no row, data or target. The coordinator should decide whether the register counts it as a screen.

3. **[decides] Mixing-layer start is not stated.**
   - "A smooth step (Q3)" is not a start. The record has two: `freeshear.mixing_layer` uses tanh(η/(0.08L)), L = 1.5(1−r)/(1+r); the marched path uses tanh(y/0.05). SPEC has a third.
   - No result records whether the mixing-layer solution is unique.

4. **[decides] Calibration: the five CPQS rows are mislabelled.** See point 4.

5. **[limits] Q6: a likely cause is on the record, but the page says "not known".**
   - R18's 0.066 is from n = 1201 only, with first-order upwind convection.
   - R60 and `validation/turbmom_unify_entrain_mlgrid.log` show the sibling solver 10–20% above its grid limit at n = 1201, converging at first order. R50 calls the marched 0.058 step- and grid-converged.
   - This is a candidate cause, not a proof. At r = 0, SPEC section 9 records "not converged".

6. **[limits] r_b contradicts itself.** The table defines r_b as the "outer bound". For the annulus inner region that would give r/r_o in the second argument. The collapsed formula and `sigma.parallel` ("r_b = r_w") use the owning wall.

7. **[limits] Wrong citation for injection.** The page cites the `principle.py` docstring. That text says "in general the stress field of the laminar flow", which is reading B. The support for reading A is R50 and `sigma.py`:817-819.

8. **[limits] "Six numbers" is not the full ingredient list.** The registry (`constants/principle.json`) also lists as "chosen":
   - the 1% edge level;
   - the edge reference point;
   - the ownership and mid-gap split;
   - the carry of q to the round jet;
   - the start edge 3.0.

   The semi-local damping form and Pr_t = 0.90 come on top.

9. **[minor]**
   - Mid-gap was first coded in `2da6de7c` (12-08 16:54), eight minutes before the KKH, CPQS and Corenflos files. The page cites no commit; citing R50 (12-09) alone would make "before" false.
   - The annulus "before" is two minutes (07:09 against 07:11).
   - `freeshear.symmetric` defaults to q = 0, a trap for the round jet that the page does not mention.
   - "The blown wall has τ̂ > 1 by construction" holds only if Vτ₁/ν > G.
   - R50's remark that Couette-Poiseuille gives l = Dκdτ̂^p is false for one-signed unequal stresses. Its formula governs.

## POINT 1. Are the "defined" forms the declared ones?
**Yes, except where noted.** All cited function lines are correct.

| Form | Evidence | Verdict |
|---|---|---|
| Two-wall split at zero stress | in code at `0bca3219`; text in R50; `sigma.parallel` | declared |
| Mid-gap | R50, registry | declared |
| Curved channel | script at `0bca3219`: strain dU/dr − U/r, τ = ar + b/r², no q | declared |
| Supersonic | `compressible.py` `_length`; R22 | declared; power law to Sutherland is a fluid property |
| Jets, wake | R18, R50; similarity equations re-derived | declared |
| Mixing layer | same equation and edges in both codes | form declared; start missing |
| Sink flow | R86 "momentum-balance flux / tau_w"; ODE re-derived, correct | form declared; similarity version is an exact rewriting |
| Injection/suction | never written down for this flow | follows from R50, first use |
| Rotating channel and pipe | R28 "without the factor"; R20 "no curvature term" | declared |

Nothing was invented and presented as old. The page itself says injection was "never implemented".

## POINT 2. Roughness
**"Cannot run" is right for all 13 rows (7 + 6).** Every form on record is an option with an added fitted constant: d0 in R39, c_v in R49. SPEC section 9 bars added options.

**The line is right, but the page's reason is wrong.**
- Ω does not enter the scored streamwise equation at all.
- The consistent test is whether the rule, the exact mean equations and the row's wall conditions close with nothing missing. Rotation passes. A rough wall fails: the origin of d and the wall condition are not given.
- R39 does print a "Smooth principle" column on rough rows. It is a comparison there, not a declared rough-wall form.

## POINT 3. The nine questions

| Q | Ruling for version 1 |
|---|---|
| 1 | **Reading A, defined.** R50: τ is "the forcing-set (momentum-balance) total stress". Where the two differ, the scored path uses the balance including v dU/dy (`sigma.py`:817). B belongs to the 2-D duct (R19) |
| 2 | **Momentum-balance stress.** (τ_w + y dP/dx) belongs to the "region" closures (R56 amendment 1, R59) |
| 3 | **The wide edge is part of version 1: ξ_e = 3 exactly, not 2.88.** A narrow second start is neither declared nor required by SPEC. The ×10 start is then an empty test for jets and wake (it only rescales S), and R50's other solutions must be printed with the score. Mixing layer: R18's tanh start |
| 4 | **`sigma.length`**, with min(τ̂^p, 1) and unlimited τ̂ in the damping |
| 5 | **No (r/r_w)^q.** R17 declares none, and q is a transverse-curvature factor (R25). `sigma.parallel` also has the wrong strain for this flow |
| 6 | **The form is defined.** Under SPEC section 8 both mixing rows are "not run" until two codes agree within 0.1% |
| 7 | **Declared mid-gap.** The jump stays as a property of version 1, with the no-solution clause below |
| 8 | **Line upheld, reason replaced** (point 2) |
| 9 | **Curved channel 10 and supersonic 7 are calibration**, and so are CPQS 5 |

## POINT 4. Calibration rows
- **The 28 on record are right. The 17 proposed are right:** `0bca3219` and `c877685a` each committed form, data and outcome together.
- **CPQS (5 rows) must be added.**
  - The page says "before" and cites `633fdde2`. But this data set's Table 1 entered at `87fd8e2d` with R32's outcome. Its README says it is the same simulation set.
  - R50 cites R32 for "a wall without friction owns nothing". That commit printed the rejected alternative (−35 to −41%) beside it. Just before it, `principle.py` still read "distance from the (nearest) wall".
  - Against: R32 says the rule was already in use, and the `0bca3219` code does behave that way.
  - The record resolves such cases as calibration (A2, A5).
- **Total: 50 calibration, 54 not** (Superpipe 6, annulus 12, Couette-Poiseuille 13, rotating channel 12, rotating pipe 5, sink flow 6).
- KKH, Corenflos and Cheng stay outside: their data came after the split rule.

## POINT 5. Could two people get the same number?
**Not everywhere.** The places are:
- CPQS and Cheng wall speed, and Cheng's Re;
- one-signed Couette-Poiseuille near zero stress;
- mixing-layer start;
- jets and wake, if a different iteration lands on another branch;
- annulus r_b;
- the round jet, if q is left at the code default.

I found no fork in the channel, pipe, open channel, Couette, rotating, curved, supersonic and sink-flow equations.

## POINT 6. Injection/suction, from the equations only
**Defined.**
- VU' = G + τ' gives τ = τ₁ + VU − Gy.
- Where τ = 0, U' = 0, so τ' = −G < 0. The stress can cross zero only once and downward, so the split is unique.
- With τ known at a point, the closure gives U' directly, so the equations close.
- **Limits:** this is the first use of the rule with wall-normal flow. The author discloses seeing one row's target while writing, so the choice of form was not blind. I saw no target of this flow.

## SMALLEST WORDING FOR EVERYTHING OPEN
1. **Couette-Poiseuille.** "KKH: U(0)=0, U(2h)=U_w. CPQS: walls at −U_w and +U_w, difference 2U_w. Cheng: walls at ±U_c, Re_c = U_c h/ν, Re_M as in R43, Re = √(Re_c²+Re_M²), bottom-wall stress set to zero. Corenflos: h is the full gap; speeds as defined in the data README."
2. **Q7.** "One-signed stress: mid-gap. 'Exactly zero' applies only where zero stress is an input. If no τ₁ meets the row's inputs because ΔU jumps at τ₂ = 0, the row is 'unconverged'; a bracket that closes on the jump is not a solution. Two roots are 'not unique'."
3. **Q3, jets and wake.** "First iterate ξ_e = 3, N = 0.3 κ H(3+ξ, 3−ξ); then ξ_e ← ½ξ_e + ½cξ₀₁. The solution is R50's upper branch. The second start is ten times N and cannot detect other branches; R50 amendment 3 records them, and this is printed with every score."
4. **Q3, mixing layer.** "First iterate U* = ½[1 + tanh(η/(0.08L))], L = 1.5(1−r)/(1+r) (R18); second start: ten times its ν_t. Uniqueness is not known."
5. **Q6.** "Both rows are 'not run' until two codes agree within 0.1%. R18's 0.066 is from n = 1201 only, and R60 found a sibling solver 10–20% high at that grid."
6. **r_b.** "In parallel flows r_b = r_w. In the round jet r_b is the edge radius, and q = 0.352 must be passed."
7. **Q1.** "τ is the momentum-balance stress (R50; `sigma.py`:817-819). First application to this flow." Remove the docstring citation.
8. **Q2, Q4, Q5.** Replace "recommended" by "version 1 uses".
9. **Q8.** "A flow is defined if the rule, the exact mean equations and the row's wall conditions close with nothing missing. Rotation does. A rough wall does not: neither the origin of d nor the wall condition is given."
10. **Section 3.** "CPQS: `87fd8e2d`, with the data and outcome. Mid-gap: `2da6de7c`, then R50."
11. **Section 4.** "CPQS 5, clause (b). Total 50; not calibration 54."
12. **Section 1.** "Six fitted numbers, plus the choices the registry lists as 'chosen'."

## WHAT THE RESULT MAY CLAIM
- Version 1 has a stated form on 106 rows and none on 13.
- It therefore cannot pass all 117.

## WHAT IT MAY NOT CLAIM
- Blindness on any row.
- That "before" in section 3 means the data were unknown.
- A unique free-shear solution.
- Any response to rotation.
- "Six numbers" as the whole ingredient count.
- That injection was a form declared in advance.

## NOT CHECKED
- No benchmark row was solved and no script was re-run, because the task forbids solving rows. No code was shown to reproduce these equations.
- The cause of the 0.066 / 0.058 difference is not proved.
- Whether a CPQS or Corenflos row falls in the no-solution band.
- Uniqueness for the sink flow and the mixing layer.
- Corenflos' README definitions beyond the `rows.json` note.
- `data/channel_injection_suction` and the vault were not opened.
- Git times show commit order only, not when data were first seen.
