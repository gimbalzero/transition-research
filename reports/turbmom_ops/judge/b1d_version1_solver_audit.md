JUDGE REPORT  mode=AUDIT  item=B1D version 1 solver  commit=5b43a60d

**VERDICT: NOT UPHELD as it stands, because of one fault in the Corenflos branch of Couette-Poiseuille (5 rows).**
The fault reports "no solution" where a solution exists, and whether it does so depends on the starting friction velocity, which is taken from the rows' targets. Every other coded flow solves the frozen page and agrees with the second code. The adapter is upheld with limits.

`main` moved from 411233e to 8a2a5cd while I worked. Its SPEC now fixes the curved-channel bulk mean and requires finer grids. The branch meets neither.

## FINDINGS

**1. [decides] `_cp_flowrate` misses real solutions, and the target can decide the status.** `src/turbmom/b1d_v1.py`:239-254, with `all_roots` :114 and :121.
- The outer scan over G returns NaN where no wall stress fits. `all_roots` skips every interval that touches a NaN, so a root between the last finite scan point and the edge of the gap is lost.
- The scan points sit at fixed multiples of the start stress, which comes from the row's centres.

Off-row, Re_q = 6000 (moving-wall Re_τ, or the message):

| Re_w/Re_q | start u_τ 0.04 | 0.05 | 0.055 | 0.06 |
|---|---|---|---|---|
| 1.1586, n = 400 | 31.13 | "no root" | 31.13 | 31.13 |
| 1.1586, n = 1600 | 31.13 | "no root" | 31.13 | 31.13 |
| 1.275, n = 400 | "no root" | "no root" | "no root" | 13.29 |

- At 1.275 I solved the first code's own two equations directly. A solution exists with residual 0: 13.2825, 13.2918 and 13.2924 at n = 200, 800 and 3200. The second code's equations give the same one.
- Doubling the grid does not cure it, so the record would read "unconverged". The page allows that only when the jump leaves no τ₁.
- The true no-solution band is Re_w/Re_q = 1.184 to 1.280 at Re_q 4500, and 1.177 to 1.270 at 5500. One row condition (input ratio 1.183 at Re_q 5020) lies close to its lower edge, so the fault can matter on a real row. I solved no row.
- `v1_solver.md`:92-94 says the start "moves only the first guess" and that friction velocities "centre a search". Here they decide the answer.
- The committed check could not see this: it has one Corenflos case and one start u_τ (0.05).

**2. [decides for the curved channel under today's SPEC] Bulk velocity.** The code holds the gap mean, ∫u dr/(r_o − r_i), as default (`CURVED_BULK = "gap"`). `main` now defines the r-weighted mean as the scored one, with the plain mean printed beside. At 5b43a60d the code does not do that. I checked both integrals by hand and both are right.

**3. [limits] A coarse pair can pass and finer grids then fail. Yes, shown.**
- CPQS form, Re = 4500, P = 0.0035163: the record passes on [200, 400] with 377.39 and 377.375. At n = 800, 1600 and 6400 the code says "the residual changes sign only at a jump".
- The cause is the band edge moving with the grid: 0.0035173, 0.0035165 and 0.0035162 at n = 200, 400 and 25600. The window is about 0.01% of P wide.
- `main`'s SPEC now asks every solve to go on to 3200 intervals with a label. `_start_record` stops at the first passing pair.
- I found no false pair elsewhere.

**4. [limits] The second start is empty on several flows.**
- Supersonic: `mult` is stored in `memory["mix"]` (:341) and never read, so both starts are the same computation. `v1_solver.md`:37 says "the same" as the root search, but it is one expanding bracket with no scan for a second root.
- Cheng, KKH, CPQS and the single-wall flows use lowest root against highest root. That is a stronger test than ten times ν_t.
- Mixing layer: the starts are identical by construction, which the page discloses.
- Jets and wake: empty, as the page says.
- "Starts differ 0.0" in part C is therefore not evidence of uniqueness for supersonic or free shear. In my checks Re_τ rose steadily with Re_b at Mach 2.5, and ΔU rose steadily with τ₁ in the plane gap at the one (Re, G) I scanned.

**5. [limits] Free-shear domain doubling is asserted, not tested.** For the mixing layer the record copies the value (:819-820). For jets the doubled domain is cut at the edge. The page's argument (l = 0 outside) is correct, but "domain test passed" should not be claimed.

**6. [limits] The separate derivation of the mean equations is not in any committed file.** Only `v1_solver.md`:24-29 reports it, so I give it no weight. I read the mean equations in the code against the page and the momentum balance myself and found no error.

**7. [minor]**
- A failure other than `NoSolution` (a singular matrix, a failed bracket) stops the part instead of moving to the next grid. The adapter then refuses the file, so it is loud.
- "r = 0.02 and 0.8 were seen to converge" is in no log.
- The split of passes by calibration list needs `beside_text` called by hand. Passes on rows a reference fails, which SPEC section 9 asks for, are not produced.

## RULINGS

**1. Does the code solve the frozen page?** Yes, except finding 1.
- Correct: six numbers; length with min(τ̂^p, 1) and unlimited τ̂ in the damping; the split; mid-gap; the jump clause in KKH and CPQS; the ξ_e = 3 start; the tanh start; q = 0.352 in the round jet.
- Also correct: CPQS difference 2U_w; Cheng's Re_c and Re_M with the frictionless wall owning nothing; τ = a + b/r² with strain dU/dr − U/r and no q.
- No hidden option found.

**2. SPEC section 8.**

| Flow | Exact laminar | Manufactured, order | Two starts | Second code |
|---|---|---|---|---|
| channel, pipe, open channel, Couette, annulus | pass | 2 | pass | pass |
| KKH, CPQS, Cheng | pass | 2 | pass | pass |
| Corenflos | pass | 2 | **fails off-row (finding 1)** | agrees where the first code finds a root |
| rotating channel, rotating pipe, curved channel | pass | 2 | pass | pass |
| supersonic channel, pipe | pass | 2 | empty | pass |
| sink flow | pass | 1.9 (Re_θ only, not H) | pass | pass |
| plane jet, round jet, plane wake | pass | 3.7 to 3.9, or round-off | empty, disclosed | pass |
| mixing layer | numerical reference | 4 (end residuals at fixed edges) | empty, disclosed | pass |

- `tools/verify_logs.py` reproduces both logs. The version 1 and adapter tests give 47 passed, 6 skipped.
- **Mixing-layer reference: acceptable.** The equation is Blasius-type and has no closed form. My own collocation solve gives S = 0.05025543, against their reference 0.050255434 and the solver's 0.050255477. Call it a "numerical reference" and keep the note beside the score, because the frozen scorer's table prints a plain "pass" under "laminar exact solution".
- **Second code: not spoiled.** The values its author saw were targets, another model's error and older values of our rule. It has no adjustable quantity, its methods differ from the first code's, and the two agree to 1e-5 or better at my points. It checks numerics and formulas, not the page's equations.

**3. Steering by a target.** I found no sign of tuning. The six numbers are frozen, and tolerances and grids are generic. Changing the start u_τ from 0.03 to 0.08 moves answers at n = 400 by less than 5e-5. The exception is finding 1, where a target can decide the status without intent. The first code's author had read the rule's known errors; that stays a disclosure.

**4. False convergence.** Coarse pair: yes, in a very narrow window (finding 3). Jump reported as a solution: no. Six pressure gradients in the band, at Re 4500 and 9000, were refused on three grids and both starts, and the second code also finds no solution at the one I gave it. The opposite error does occur (finding 1).

**5. Adapter.**
- **Byte-identical: yes.** I ran the two golden-hash tests against `main`'s old tools (411233e) and they pass there too. In a joint document the reference columns and answers equal those of the reference-only document.
- **`tools/b1d_score.py` unchanged.** SHA-256 64b34a73…9f99d on both.
- **"not run" with "held back" in a separate file: right.** It is SPEC section 9's own word, and a record for that flow is refused.
- **F4 leaving the joint headline for every column: right.** That is the reference models' headline on the 117, which SPEC asks for.
- **How to report the scores:**
  - The references' 119-row result comes from their own document only.
  - Version 1 is quoted as "x of 117, final check not run; 13 of the 117 cannot run; 50 are calibration rows, y passes outside them".
  - The comparison comes from the joint document, labelled "without F4, 117 rows", for all four columns.
  - Do not quote the joint table's "all" line. It prints "of 119" for version 1 with "117 run" and counts F4 for the references.
  - Do not quote the scorer's fitted-row table for version 1. It shows 45 of the 50 calibration rows as "no label".

**6. My off-row checks.**
- 37 cases over all coded flows. 34 of them agree with the second code to 1.4e-5 or better on the finest grid I ran.
- The other three: at annulus α = 0.9 the second code's root search failed, so there is no comparison; at CPQS 4500/0.0040 both codes find no solution; Corenflos at ratio 2.17 was not compared to the end (ratios 0.8, 2.15 and 2.5 agree).
- Wall flows fall at second order up to 25600 intervals. The mixing layer converges less regularly: up to 2.5e-4 off on the scored 400 grid, inside the limit.

**7. May version 1 be scored now?** "Yes" means the solver allows it once the three reference columns are in and judged. No flow is "single-code".

| Flow | Rows | Status |
|---|---|---|
| channel 5, pipe 12, open channel 6, annulus 12 | 35 | yes |
| plane Couette | 6 | yes |
| Couette-Poiseuille: KKH 6, CPQS 5, Cheng 2 | 13 | yes |
| Couette-Poiseuille: Corenflos | 5 | **not run** until finding 1 is fixed |
| rotating channel 12, rotating pipe 5 | 17 | yes |
| curved channel | 10 | **not run** until the bulk mean follows SPEC |
| injection/suction | 2 | not run (held back) |
| fully rough 7, transitional 6 | 13 | cannot run |
| supersonic channel 4, pipe 3 | 7 | yes; second start is empty |
| plane jet, round jet, plane wake | 3 | yes; print the other branches |
| mixing layer r = 0, 0.6 | 2 | yes; the page's two-code condition is met at r = 0.05 to 0.75; r = 0 itself is untested |
| sink flow | 6 | yes |

In practice nothing should start yet. The records carry the solver file's hash, the adapter refuses a mix, and a version is scored once.

## SMALLEST LIST OF WHAT MUST CHANGE
1. The Corenflos search must find a root next to the no-solution gap, whatever the start u_τ. Add an off-row check on both sides of the band with several starts.
2. The curved-channel bulk mean must follow `main`'s SPEC, with checks A, B and D rerun for it.
3. The grid sequence must go on to 3200 with the two labels, as `main`'s SPEC now says.
4. `v1_solver.md` must correct what the start does, the empty second start for supersonic, and the domain claim.

A difference check of these is enough.

## WHAT THE RESULT MAY CLAIM
- Off-row, two codes agree within 0.1% on every coded flow where both return an answer.
- The reference models' output is unchanged.

## WHAT IT MAY NOT CLAIM
- That every defined flow is solved as the page says.
- That the start never matters.
- Uniqueness for free shear or supersonic flow.
- An exact-solution check for the mixing layer.

## NOT CHECKED
- Any benchmark row, any distance from a target, mixing r = 0, and the jets and wake without the off-row source term.
- Injection/suction. Its data directory and the vault stayed closed. I did read SPEC, page and beside-score text that mentions the flow, and I printed none of its row data.
- A full Corenflos record to 25600 intervals inside the missed window (tested to n = 1600).
- The reference solvers, and whether their scores are in and judged.
- Sensitivity of the curved channel to the two means.

**Housekeeping.** The path you gave, `/tmp/claude-0/s/755704392552/scratchpad/judge_v1`, already existed and holds another agent's `chk.py`, so I left it alone. I used `judge_v1_solver_audit` beside it and removed only that worktree. I fetched the branch, which was not in the local clone. My scripts and outputs are in `/tmp/claude-0/s/755704392552/scratchpad/jv1s`. The check script starts its own pool of 4, so I briefly exceeded the 2-process limit.
