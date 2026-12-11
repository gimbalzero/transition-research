# Discriminator DESIGN report for Result 99 (Couette core length), stored verbatim

Requested by the parent on 2026-12-11 at commit 817c2be. The agent read HEAD 59712fe. The report follows unchanged.

---

DISCRIMINATOR REPORT  mode=DESIGN  commit=817c2be (I read at HEAD 59712fe; the only change since then is one line in verification.md)
CLAIM: The Couette deficit of D7 is caused by Λ in y/h>0.4. It is not caused by the near-wall Λ, by the outer cap as such, or by energy transport.

The claim as worded mixes two things. In Couette, cpflow's cap is W = 1 (half-gap). That gives Λ = 2.86y/√(1+(1.43y)²). This length is already 8–13% short at y/h 0.3–0.4 and 29–43% short at 0.7–1.0. So "core length" covers two pieces: (i) removing the cap's shortening, and (ii) the DNS length's excess over 2.86y beyond y/h 0.4. Each run below changes one of the two.

RIVALS
A (claim): the DNS excess over 2.86y beyond y/h 0.4 is the cause. D36: the active length is 2.86y up to 0.4, then 15–27% longer.
B (cap as such): the cause is the shortening below 2.86y, much of which lies in the core. The scorecard principle (−7.0/−6.3) is close to an uncapped estimate.
C (near-wall/blend): Λ_DNS/y is 1.98 at y/h 0.05 (Re_τ 509) and 0.87 (Re_τ 170). Model ν_t/DNS is 0.83 at y/h 0.1. This would explain why the oracle is worse at Re_τ 170.
E (energy transport): the DNS core imports energy (k_a goes from 4.0 to 5.0–5.2), while the model's k stays flat at 4.1.
S (solver/treatment artefact): the principle and cpflow differ by about 9 points.
L (low-Re): at Re_τ 170 and 258 the DNS core length is at or below 2.86y (Λ/y 2.4–3.0).

DISCRIMINATING RUNS (all in cpflow, D7, Couette at Re_τ 509 and 989, n 800/1600, yp1 0.3, compared against cpflow default D7 −16.02/−14.76 and the oracle −3.88/−2.91)
R1 cap-none: the existing `cap="none"` option, so Λ = D·2.86y everywhere. No code change.
R2 core-only: oracle with Λ_u = 2.86y for y/h ≤ 0.35, Λ_DNS for y/h ≥ 0.45, and a linear blend between. At y/h 0.4, Λ_DNS/2.86y is 1.03.
R3 near-wall-only: the frozen R98 blend up to y/h 0.10 (DNS length from 0.10), and 2.86y beyond with no cap.
R4 energy-only: R1's length, with ν_t scaled by √(k_a,DNS/k) for y/h > 0.4. This needs a new option. Optionally add R4b: R2 with σ_k 0.5 and 2.

Predicted drag error % (509/989). The first row is my ν_t-integral estimate:
| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| estimate | −7.3/−6.5 | −4.1/−3.4 | ≈R1 | −6.5/−5.7 |
| A | ≤−10 | ≈oracle (±1) | ≈R1 | ≈R1 |
| B | within 1.5 of oracle | R2−R1 <1.5 | ≈R1 | ≈R1 |
| C | — | — | R3−R1 ≥2.4 | — |
| E | ≈R1 | R2 short of oracle | — | ≥3 gain over R1 |
| S | far from −7.0/−6.3 (>2.4) | | | |

How the estimate was made: U_c+ shift = Δ∫dy/(ν_t+1/Re_τ), using R98's logged ν_t profiles (step 0.1 in y/h), with k held fixed. It reproduces the oracle within 0.3 points at Re_τ 509/989 and within 2–3 points at 170/258. So the uncertainty is about ±1 point at high Re and ±3 points at low Re.

Separations:
- R1 against R2 separates A from B. The estimated gap is 3.2/3.1 points, only just above the 2.4-point noise. The expected outcome is mixed: removing the cap gives about 9 points, and the core excess gives about 3.
- R1 against the scorecard principle separates S. Expect agreement within 1 point.
- R3 on Couette at Re_τ 170/258 separates C and L. Estimates: R3 −17/−10.5 against R1 −4.0/−4.3. At Re_τ 509/989, R3 is unlikely to separate anything (≤1 point), and my coarse grid misses y/h 0.05–0.10.
- R4 against R1 separates E. The estimated gain is about 0.8 points, below the noise. Only a gain of 3 points or more would support E.

Pre-register this criterion for A: R2 within 1 point of the oracle, AND R2−R1 ≥ 2.4 points, at both Re_τ.

CONTROLS AND BASELINE
- Channel LM 1000 with the same R2 and R3 forms (channel Λ_DNS, held beyond y/h 0.9) must stay within 1 point of −0.85/0.00.
- R1 changes the channel, as expected: report it, but do not use it as a control.
- Both grids must agree within 2% in C_f.
- The default path must stay bit-identical (tests).
- State every number against cpflow default D7, the scorecard principle (−7.0/−6.3) and k-ω 2006 (−13.3/−12.5).
- Read the targets as in R98 (last DNS row).

RESIDUAL AMBIGUITY
- Splitting the cause into "length" and "energy" depends on how ν_t is factored. Λ_DNS = C_D k_a^1.5/ε, so ν_t,DNS = C√k_a Λ/2 fixes the product. With total k (D34), more of the cause moves into the length. No run removes this. DNS core ε together with separate measurements of transport (triple correlations and pressure) would.
- Where the oracle's residual sits is unclear. My integral puts about 2.6 points at y/h 0.1–0.4 (Re_τ 509) and only about 0.6 points beyond 0.4 at both Re_τ. A ν_t-oracle split by region would show this.
- There is no measured spread on the targets.

SEEN
- R98 log (all tables), the R98 audit, the D36 log (Couette predicted/measured 0.99→0.79 at y/h 0.3–0.7), D36/D35 in the derivations, scorecard rows 55–60, cpflow.py.
- Estimates I computed with python on the R98 log ν_t and k (no solver run):
  - oracle reproduction −3.6/−3.1/−19.8/−10.4
  - R1 −7.3/−6.5 (170: −4.0, 258: −4.3)
  - R2 −4.1/−3.4 (170: −5.0, 258: −4.9)
  - R3 at 170/258: −17.0/−10.5
  - R4 −6.5/−5.7
  - cap removed only for y/h ≤ 0.4: −14.2/−13.1; only for y/h > 0.4: −9.3/−8.4
  These numbers pre-empt R1–R4, so the judge should treat those runs as partly seen.

NOT CHECKED
- How the principle solver (sigma.py) handles the length in Couette.
- The ε reduction.
- Profiles finer than the logged y/h 0.1 step.
- How the k equation responds to changes in the length (it is nonlocal).

---

## Parent reply (2026-12-11)
- I accept that the original claim mixes two things. R99 asks two separate questions: (1) how much of the
  deficit is the cap, measured as R1 against default; (2) once the cap is removed, does the core excess carry the
  remainder, measured as R2 against R1 and against the oracle.
- Every run is frozen with its estimate as the prediction. The estimates were computed with k held fixed, so the
  solver runs test whether the nonlocal k response changes them. They do not test the claim blind. The
  reservation says so.
- R3 at Re_τ 170 and 258 is kept as a diagnostic for C and L. R4 is kept with a new option; R4b is dropped to keep
  the run small.
