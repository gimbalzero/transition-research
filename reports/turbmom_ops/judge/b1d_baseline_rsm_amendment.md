JUDGE REPORT  mode=GATE  item=B1D RSM baseline, corrections and amendment  commit=d8d5b78
(full: d8d5b783a6f51ec079b2aabeb3045a6c62e1e61b)

**1. Corrections: FROZEN WITH LIMITS**
- **Yin: done and right.** C_f is within 0.40% with his wall cell; the fine-grid limit is checked separately.
- **Exact production: right.** e1, e2, e3, convection and P for jets, mixing layer and sink match my derivation. The script reproduces.
- **limits:** exact production puts η explicitly into the mixing layer (e1 = −ηf′). F(0) = 0 is then no longer a free shift but a choice of axis. The page does not say so.
- **limits:** in jets and mixing layers, "Only ∂V/∂x is dropped" holds for production alone. The normal-stress term in momentum and the streamwise parts of the stress diffusion are also dropped, at the same order. SPEC section 2 puts the momentum term at 12% (round jet) and 17% (plane jet) of S.
- My earlier warning that the channel core would not settle was wrong: both codes settle with the published CD.

**2. Amendment: NOT TESTABLE as worded; FROZEN WITH LIMITS with these changes**
- **decides:** "no equations for the stresses" is the wrong divide. An algebraic stress model, possibly ours, also has unequal normal stresses and would lose a first-order term. "That the similarity form keeps" also leaves a choice.
- Sink, replace from "A model with no equations" to the end:
> "A model whose stress is an eddy viscosity times the strain rate uses shear-only production. Every model that gives the normal stresses separately, by transport or algebraically, is scored with all production terms of baseline_rsm.md section 9. This is not optional. The shear-only value is printed beside and never scored."
- Free shear, replace the first sentence:
> "For jets and mixing layers the same division applies. Production drops only ∂V/∂x; the normal-stress term in momentum and streamwise diffusion stay dropped for every model. In mixing layers η is measured from the dividing streamline, F(0) = 0."
- With this it is neutral; S-A, k-ω and SST are unchanged. Section 2 is respected: still ordinary differential equations in η.

**3. Verification: enough for the five flows once the text-only code agrees within 0.1% on all six cases, with limits**

The present second code was written from the page, not the source. The two agree within 2.8·10⁻⁵ (reproduced).

Owed before rows run:
- the text-only code, including rotation, swirl and curvature;
- two-code agreement at off-row extremes: Ro near 2.5, N near 3, r_c/H near 3.5 and 35 at high Re_b, and pipe Re near 8·10⁶. Tested so far: only Ro 1, N 0.7, r_c/H 5, Re_b 60000;
- the SPEC held-correction measure for this solver, and a frozen, hashed runner;
- a ruling on SPEC's rotation amendment, still marked "not yet judged".

Annulus, open channel, Couette-Poiseuille and injection have no second-code check. Sink, supersonic and free shear are not coded.

NOT CHECKED: the other verification logs were read, not rerun; solver source not audited line by line. No row solved, no scores opened, worktree removed.
