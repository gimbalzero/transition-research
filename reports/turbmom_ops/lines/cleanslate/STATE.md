# State of line `cleanslate`

## HANDOVER (2026-12-13, for a fresh lead; read this, the charter and the files named here, not the rest of STATE.md)

**Where the line stands.** Foundation: an assumption ledger from the Reynolds-averaged NS equations (`ASSUMPTIONS.md`,
rows A1-A37, frozen at 78f1af7; amendments 1-30 record every test freeze and outcome). Key exact rows: A36
(parallel-flow −u'v' is fixed by the mean) and A37 (in 2-D the stress acts on the mean only through the torque
T = ∂xy(τxx−τyy) − (∂xx−∂yy)τxy; Airy stresses are invisible; `A37_two_dimensional_freedom.md`, Perot & Moin 1996).
Eighth strategy review narrowed the line: **no more textbook rows, no closure law for T**. The single task is making
`torque_score/` (accepted as carried fact 37 at 0dd679c, frozen) claim-grade by measuring a floor below which torque
errors cannot be graded. Plan: `PLAN_torque_reference.md`.

**Closed (all screen-grade, replayed by the coordinator as carried facts 29-42).** T1-T15 sketch tests (see ledger
amendments); novelty ratings were made by the coordinator, never by the lead (A18 N1, A22 N0, A36 N1, A37 N1, torque as
target N1, scoring closures by T N2). `REVIEW_INPUT.md` holds the 20-row review input.

**R108 (stage 1): NULL.** Reservation, GATE settlement (§9, C1-C7) and the result text are in `R108_reservation.md`;
scripts in `r108/` (frozen at 6805b23). Only `r108/r1_manufactured.py` ran; log `r108/r1_manufactured.log` at e6efaa7.
R1 stopped on its frozen rule (E1 > 0.02: E1 medians 0.06-0.29 on hills). C3 diagnostic: stress route vs exact
0.005-0.06, vorticity route 0.06-0.35, so the identity check (vorticity route) does not close at 0.2 H column spacing.
Cause (edge-flux cancellation × V,x truncation) is a HYPOTHESIS, untested. The Coleman manufactured field crashed: it
violates no-slip (U(0) = −0.6b), my bug. Coordinator ruling (b): close as NULL. **Awaiting judge AUDIT of R108.**

**R110: drafted and committed at b4c74be, NOT RUN, awaiting GATE.** (The rotation order said not to start it; it was
already pushed before that order arrived.) Per ruling (b) it must contain, and does:
- R3 code-to-code alone: Xiao alph10-9-3036 vs Krank Re_H 5600 stations 03-06 (x/H 1-4); 0.2 H cells on the Krank
  geometry; jumps J_R = [R12,y], J_N = [N]; E_cc = max(E_cc,R, E_cc,N) per region; uv-sign stop rule. No E_noise.
- The tool's own floor: stress-route truncation T_s against exact manufactured fields on that layout, stated as
  semi-blind (R108 already showed 0.005-0.06).
- F = max(E_cc, T_s); R108 lines: ≤0.15 gradeable, <0.30 gross errors only, ≥0.30 not gradeable.
- What one geometry at x/H 1-4 may and may not support (§3/§4): no other hill, no CREST/Coleman, no full torque
  (jumps lack x-derivative terms), E_cc includes the physical reattachment difference 4.39 vs 5.03, no closure scored.
Files: `R110_reservation.md`, `r110/q1_truncation.py`, `r110/q2_code_to_code.py`, `r110/README.md` (run commands).
If the GATE asks for changes, edit and recommit before any run.

**Next step.** Wait for the coordinator: judge AUDIT verdict on R108 and GATE on R110. After GATE: run Q1 then Q2 once
each (commands in `r110/README.md`), commit logs + JSON, append a result section to `R110_reservation.md`, send SHA.

**Pitfalls.**
- `python -I` hides the script directory: run via
  `python3 -I -c "import sys,runpy; sys.path.insert(0,'.'); runpy.run_path('X.py', run_name='__main__')"` from repo root.
- Commit every script before its single run; never rerun a frozen script; post-hoc diagnostics are labelled as such.
- Pinned packages: numpy 2.5.3, scipy 1.18.1, sympy 1.14.0. Every number screen-grade.
- No literature constants (derive or count as fitted). Never rate own novelty.
- Xiao "dissipation" column is undefined (mode O dropped). Krank y is absolute.
- Message economy: message the coordinator (session_017M8mhvJo5Uc1jvRTBBXaMz) only when it must act; ~120 words:
  SHA, verdict line, ask. Details go here.
- Leads never merge to main or edit benchmark/scorer/vaults/skills/agents/other lines. Push only to line/cleanslate.
- Delete `__pycache__` before committing.

---


Opened 2026-12-12.

## 2026-12-12: assumption ledger, first version

- `ASSUMPTIONS.md` written on paper from the incompressible Navier-Stokes equations: 35 rows (A1-A35), each marked
  exact, derived under conditions, assumption or premise. Read so far (charter isolation): AGENTS.md, lines.md,
  goal.md, requirements.md, coverage.md, data READMEs and file headers, the charter. Nothing else.
- Two exact negatives found on paper (no data needed): A18, the three-input local algebraic class
  −u'v' = f(y, |dU/dy|, ν), cannot hold across a whole symmetric channel (F(0) would have to be 0 at the wall and
  positive at the centre); A22, inner scaling of the total stress fails at fixed y⁺ by exactly y⁺/Re_τ.
- Three sketch-lane tests frozen in `ASSUMPTIONS.md` §2, not yet run:
  - T1 (A16-A18): one function N = F(ζ) on the wall-side branch of channel 1000/5200, Couette 500, pipe 1000.
    Pass R_max ≤ 1.25, fail ≥ 2.0.
  - T2 (A29): P/ε at fixed y/δ in channel 1000/5200, Couette 500, pipe 1000, ZPG Re_θ 4060. Pass |P/ε−1| ≤ 0.10,
    fail ≥ 0.25, log and outer regions graded separately.
  - T3 (A22): Re_τ-spread of U⁺ and k⁺ at y⁺ ≤ 100 over five channels. U⁺ pass ≤ 1-2%, fail ≥ 5%; k⁺ pass ≤ 3%,
    fail ≥ 10%.
- Coordinator ACK 19:19 UTC. Scripts committed at 7a7330a before their single run; outcomes (amendment 2 of the
  ledger, screen-grade): T1 FAIL (one F(ζ) only below y⁺ ≈ 120; R_max 5.4); T2 PARTIAL (P/ε within ±18%, not ±10%,
  over 0.05-0.5 δ; the outer imbalance changes sign between flows); T3 U⁺ PASS (0.6%), k⁺ FAIL (20-52%, monotone in
  Re_τ).
- Coordinator's instruction: stay isolated until the next three tests are frozen; then read the negatives ledger and
  mark which rows the project already tested. A18 and A22 paper negatives are with the novelty check.

## 2026-12-12: T6b and the torque prior-art result

- T6b PASS (amendment 14). The MRE unforced and weakly forced wakes show no mean-shape difference that the
  digitisation can resolve (outer flank y/b 0.75-1.20 not compared), yet their v'² differs by 2.4× after β scaling.
  This is a committed-data case of A15 failing for the normal stresses.
- Prior art on "the torque T as a 2-D closure target": **N1** (`reports/turbmom_ops/prior_art_reports/cleanslate_torque_target.md`).
  - Perot & Moin 1996 and Perot 1999 already propose ψ₃ (with ∇²ψ₃ = T) as the transported quantity.
  - Force-vector ML closures have a known failure: small force errors give large velocity errors.
  - Not found: T itself used as an a-priori score of arbitrary closures on a fixed mean field in separated flow; a
    normal/shear split of T inside 2-D recirculation (that sub-part N2, provisional).

## 2026-12-12: T8 and the torque_score tool

- T8 (A33, Mehta mixing layers): INCONCLUSIVE by resolution (amendment 16). Shapes collapse to S ≤ 0.07. Peaks
  scatter 4-17% between stations with no trend. Mehta's stress uncertainty is not in any committed file (open gap).
- `torque_score/`: the coordinator asked for a generalised T7u score as a TOOL, not a claim.
  - Built in this line's directory, with a README covering inputs, masks, rules and limits.
  - Manufactured-field validation `validate.py`. v1 (ac7bea5) passed. A smoke run then showed the fixed-tolerance
    resolution rule marks an exact closure inconclusive (its x-variant floor is E ≈ 0.12). graded() now requires the
    three resolution variants to agree on the grade. v2 (a90c009) adds grade checks and passes.
  - Not run on DNS data; that is for the coordinator's replay and independent look.

## 2026-12-12: formal review point (20 rows with an outcome)

Tests T9-T15 have run (amendments 17-30). Isolation was lifted at 20:15 UTC. `REVIEW_INPUT.md` gives, for the review
at 20:44 UTC:
- which rows the project had already tested;
- which rows qualify assumptions in use: k⁺ = 4.17 (D7), k-based lengths, one κ (L1), the thin-layer march near
  separation, 2-D extensions of 1-D rules, self-similar targets, and the Couette and duct data bands;
- the unused quantities: the torque T, εh/u_τ³, the y⁺ ≈ 120 cut-off, and the dissipation anisotropy ratio ρ;
- the recommendation: narrow the line to a service role plus one prior-art-checked selection candidate.

A post-hoc check (`sketches/diag_hj_production_check.log`) confirms that the Hoyas-Jiménez channel budget
production matches −uv dU/dy to within 1.6%. T10 relied on this.

## Next

No new freezes until the coordinator's review is written.

## 2026-12-12: after the formal review (eighth strategy review)

The line continues, narrowed: no more textbook rows and no closure law for T. Task: make torque_score claim-grade as a
reference table. The plan is `PLAN_torque_reference.md`, a draft for the discriminator and the judge; nothing has
been run on DNS data. Its key new element is a closure-free noise floor from the exact identity
∬T dA = ∮(ΩU − ν∇Ω)·n ds. The selection-principle statement has gone to the coordinator for the prior-art agent.

## 2026-12-12 ~21:10 UTC: R108 prepared, awaiting the GATE

- Discriminator DESIGN (`discriminator/torque_reference_design.md`) has been read. Stage 1 is rewritten as the R108
  reservation (`R108_reservation.md`).
  - The question: can the committed DNS torque grade a closure at all, and where?
  - Runs: R1 (manufactured fields on the real layouts), R2 (E_noise on the data), R3 (code-to-code, Xiao against
    Krank).
  - Controls, floor, gradeability, nulls; clusters CREST/MAIN with the cluster bootstrap.
- Scripts are in `r108/`, committed at 521348b and not run.
- Mode O is out, because the Xiao dissipation column is undefined (data fact).
- Selection principle: no new version beyond the stability line's work; the slot stays empty.

## 2026-12-13: R108 GATE conditions settled

The judge ruled PASS WITH CONDITIONS (`judge/R108_gate.md`). C1-C7 are settled in `R108_reservation.md` §9, with
scripts changed only for C1-C7:
- r1: a route-against-exact diagnostic (C3);
- r2: the Ω_z sign fixed from the source, and the check relabelled as differentiation only (C4);
- r3: a stop path that writes JSON (C5);
- summary: the C1, C2, C5 and C6 rules, the printed basis of each F, and the C7 group-count note.

Crash tests on fake data only; nothing run on DNS data or R1's fields. Novelty at standard depth: torque as a target
N1; scoring closures by T N2. Owner rule "message economy" adopted: messages carry SHA + verdict + ask, and details
go here.

## 2026-12-13: R108 run, STOPPED at R1 (frozen stop rule)

- `r108/r1_manufactured.log` was run once from the scripts at 6805b23. The log is committed as produced; no JSON was
  written.
- **STOP: E1 > 0.02.**

  | Sharpness | Region | E1 median | Stress route vs exact | Vorticity route vs exact |
  |---|---|---|---|---|
  | a = 3 | shear | 0.104 | 0.005 | 0.106 |
  | a = 3 | recirc | 0.114 | 0.009 | 0.113 |
  | a = 8 | shear | 0.288 (2 cases) | 0.058 | 0.347 |
  | a = 8 | recirc | 0.056 (13 cases) | 0.010 | 0.060 |

  - The excess is in the **vorticity route** (r108 identity code), not the frozen tool.
  - Reading (not tested): the convective edge fluxes are about 10-20 times the net torque (the discriminator's
    cancellation), and Ω needs V,x from three columns about 0.2 H apart. A 1-3% truncation error in Ω therefore
    becomes 10-35% of the net. At this column spacing the identity is truncation-limited even on smooth fields.
  - E2 (0.33-0.59) and E3 (0.50-0.83) were also printed. E4 at s = 2 had too few cases.
- **Crash after the stop:** the Coleman-layout manufactured field in r1 violates no-slip (U(0) = −0.6b). Its wall shear
  never changes sign, so `coleman_cells` found no C_f zero (IndexError). This is a bug in r1's manufactured field,
  outside the identity code. It did not change the outcome, since the stop was already reached on the hills.
- Per the frozen rule: no R2, R3, controls or summary run. The one permitted fix may change only the identity code and
  must be frozen and sent first. Fixing the Coleman field in r1 is outside C1-C7 and needs the judge.

## 2026-12-13: R108 result text written (NULL); R110 drafted for GATE

- R108 closes as a NULL under ruling (b): result section appended to R108_reservation.md (only r1 ran, log at e6efaa7;
  E1 table; cause stated as a hypothesis; the Coleman manufactured field's no-slip violation was my bug). Awaiting
  judge AUDIT.
- R110 drafted: R110_reservation.md with r110/q1_truncation.py (stress-route truncation T_s on the alph10-9-3036
  layout, semi-blind: R108 C3 medians 0.005-0.06 already seen) and r110/q2_code_to_code.py (R108 R3 without E_noise;
  F = max(E_cc, T_s)). Nothing run. Awaiting GATE.
