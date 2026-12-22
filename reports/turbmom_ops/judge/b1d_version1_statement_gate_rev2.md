JUDGE REPORT  mode=GATE rev2  item=B1D version 1 statement  commit=9044e1b

**VERDICT: the correction is right and must go in before version 1 is scored. With the wording below the page stays FROZEN WITH LIMITS, and it is still version 1.** Without it, the ten curved-channel rows would be solved with a wrong mean equation.

**My own error.** My first report listed "τ = ar + b/r²" as the declared form and found no fault in the curved-channel equation. I had compared it with the script and not derived it. The rev1 difference check did not catch it either.

## 1. WHICH FORM IS EXACT
**τ = a + b/r².**
- Fully developed azimuthal momentum: 0 = −(1/r) ∂p/∂θ + (1/r²) d(r²τ)/dr, with τ the viscous plus Reynolds shear stress.
- With ∂p/∂θ constant across r, r²τ = (r²/2) ∂p/∂θ + b, so τ = a + b/r² with a = ½ ∂p/∂θ.
- The printed form gives (1/r²) d(r²τ)/dr = 3a, a force per volume that is uniform in r. It would be exact only for a flow driven that way.
- So I checked how the reference simulation is driven. I fitted r²τ from the files' own viscous plus Reynolds stress over 0.1 < y/H < 0.9, on six off-row cases. No model, wall value or target was used.

| Case (r_c/H, Re_b) | rms misfit / max, a + b/r² | rms misfit / max, ar + b/r² | best power n in a·rⁿ + b/r² |
|---|---|---|---|
| 3, 5000 | 0.14% | 1.26% | 0.1 |
| 3, 20000 | 0.08% | 1.32% | 0.0 |
| 3, 40000 | 0.05% | 1.33% | 0.0 |
| 6, 5000 | 0.13% | 0.52% | 0.2 |
| 6, 20000 | 0.05% | 0.63% | 0.1 |
| 6, 40000 | 0.04% | 0.63% | 0.1 |

The simulation is driven by a pressure gradient constant in θ, as the exact form assumes. The solver branch integrates azimuthal momentum with weight r dr (`b1d.py`:93), which is the same balance.

## 2. MAY THE FROZEN PAGE TAKE IT?
**Yes, as a correction of a mean equation, not of the rule.**
- The six numbers, the length, the split, the strain dU/dr − U/r and the absence of (r/r_w)^q are all unchanged.
- SPEC section 2 admits a flow only if its mean equations reduce exactly, and every model's rows use the same momentum balance.
- SPEC section 9 says any change that can move a row makes a new version. That does not bite here: no version has been scored, and the fault is shown without a row's target.
- "Declared on the record" protects choices of the rule. It cannot protect an algebra error in Navier-Stokes.
- With a + b/r² the split still works: τ' = −2b/r³ has one sign, so there is one crossing, and τ̂ ≤ 1 on each side.

**Conditions**
- The page records the change as made after the freeze and before scoring, with its reason.
- The author's off-row estimate (about 1% and 0.5% in C_f) goes on the page. I did not check it. Whether the register counts that solve as a screen is the coordinator's call.

## 3. CALIBRATION LABEL AND RESULT 17
**The label does not change.** The ten rows stay calibration under clause (b): the governing choices were still first fixed at `0bca3219` with the outcome shown. The total stays 50.

**Result 17**
- Its sentence that the balance "gives the total stress exactly, τ(r) = a r + b/r²" is false for this flow.
- Its printed model errors, wall ratios and velocity-peak positions belong to the wrong stress. They should be marked pending. They would need a fresh run of all its cases with a + b/r², and β = 2.30 would need its one-case refit.
- Its qualitative finding, that the wall split is wrong without a curvature term, is not shown to fail. I do not certify it either.

**The same expression is in**
- `src/turbmom/rotcurv.py`:80
- `validation/turbmom_curved_channel_ri.py`:27
- `validation/turbmom_curvature_law.py`:30
- `validation/turbmom_marginal_curvature.py`:63
- `validation/turbmom_rotcurv_rule.py`:87
- `validation/turbmom_azimuthal_annulus.py`, which states it in its header (Result 26)

Results resting on these need the same mark. Results 20 and 28 carry β = 2.30 only in their factor-on columns. None of this touches `principle-c1`'s six numbers. Today's C2 screen takes its stress from the simulation and is not affected.

## 4. EVERY MEAN EQUATION IN SECTION 2, RE-DERIVED
"Symbolic" means a sympy check against the governing equation; "by hand" means derived on paper.

| Flow | Result | How |
|---|---|---|
| channel, open channel | correct | by hand |
| pipe | correct: (1/r) d(rτ)/dr constant gives linear τ | symbolic |
| annulus | correct: τ = −Gr/2 + C/r | symbolic |
| plane Couette | correct | by hand |
| Couette-Poiseuille | correct; Cheng's Re_c and Re_M in R43's frame also correct | by hand |
| rotating channel | correct: mean streamwise Coriolis term is 2ΩV = 0 | by hand |
| rotating pipe | correct: no axial Coriolis term; r²τ_rθ constant and regular on the axis gives zero swirl in the wall frame | by hand |
| **curved channel** | **wrong; a + b/r² is exact** | symbolic, plus simulation |
| injection/suction | correct: τ = τ₁ + VU − Gy | symbolic |
| supersonic momentum | correct for uniform force per volume and uniform pressure, as SPEC sets | symbolic |
| supersonic energy | correct as the total-energy balance, neglecting fluctuations of viscosity and conductivity | by hand |
| plane jet, round jet | correct, both w expressions | symbolic |
| plane wake | correct in the small-deficit limit | symbolic |
| mixing layer | correct: (n f')' = −F f' | symbolic |
| sink flow | correct: ((1+n) f')' = −K(1−f²), and τ̂ follows by integration | symbolic |

**No other mean equation in section 2 is wrong.**

## SMALLEST WORDING FOR THE PAGE
1. **Section 2.1, table row:** "τ = a + b/r²; (ν+ν_t)(dU/dr − U/r) = τ; no (r/r_w)^q".
2. **Section 2.1, curved-channel bullet, add:** "The stress is exact from d(r²τ)/dr = r ∂p/∂θ, with ∂p/∂θ constant across the gap (a = ½ ∂p/∂θ). Corrected after the freeze and before any scoring: the page first printed τ = a r + b/r², copied from Result 17's script, which is not the balance of this flow. The rule is unchanged."
3. **Section 3, curved-channel row:** "`0bca3219`, R17 (split, strain and no q first fixed there; its stress formula was wrong and is corrected here)".
4. **Section 6, add:** "Result 17's printed numbers use the wrong stress and are pending a re-run. On one off-row case the author finds that the two forms differ by about 1% (convex) and 0.5% (concave) in C_f."

My first report's curved-channel line is superseded by this one.

## NOT CHECKED
- No row was solved, no model was run and no committed script was re-run.
- The size of the effect on any C_f.
- The solver branch beyond the lines on set-up, output and the azimuthal weight. I did not read its second code's azimuthal operator.
- Whether other results cite R17's numbers beyond the scripts listed.
- `data/channel_injection_suction`, that flow's part of `tools/b1d_rows.py` and the vault were not opened. No target of that flow was printed this time.
