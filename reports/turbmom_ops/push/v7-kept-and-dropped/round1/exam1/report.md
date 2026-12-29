EXAMINER REPORT  round=v7-1  part=1  commit=a62edb7  (Gudlaug)

Section A of `lines.md` and "T3 B". S2's claim is another examiner's and was not touched. Lines applied as written. All numbers screen-grade.
29 December 2026, UTC. No wall flow solved, no homogeneous-shear data used, no closed file opened.

## Verdicts
| Form | Verdict | What decided it |
|---|---|---|
| A4 F1 | **parked** (retired as new: it is DIA) | paper: same equations term by term; not a physical death |
| A4 F2 | **parked** | paper: nothing forces the recorded quantity |
| A4 F3 | **form dead** | imbalance 1.46, 1.48 → 1.51, 1.47 (and 2.19, 2.22 → 2.24, 2.20) at 4x draws, half step; exact 0.002 |
| all A4 | parked on size | 7e9 numbers against 1e9 |
| T3 A-all, A-x, A-x2 | **form dead** | paper: order-one push where the exact limit has none |
| T3 B | **no decision** (can't tell) | passes 100 at H ≥ 4, but times disagree and growth rate doesn't double |
| T3 C | **parked** | needs E(k); nothing computed |
| S2-A | **form dead** | runs off at D = 5, 6, 7 at both steps; errors grow with D |
| S2-B | **form dead** | random uniform ride: factor 0.956 exact, 1.2e-4 in the form |
| S2-B′ | **parked** | not built; about N³ memories |
| S2-C | **form dead** (corotation rate only) | bound -uv/K ≤ 0.133; free layers show 0.25 to 0.32 |

**Cores:** A4 parked. T3 parked. S2 no decision here (its claim is the other examiner's; A, B, C failing don't count against it, and fail for three different reasons).

## A4
**F1.** For one trio, u_i' = -d_i u_i + A_i v_j v_k - ∫Γ_i u_i, with independent records v having the solution's own two-time averages C.
A partner's mean response to a push from u_i gives Γ_i = -A_i (A_j G_j C_k + A_k G_k C_j). The push A_i v_j v_k has correlation A_i² C_j C_k.
The equations are linear in u for given records, so G' = -d G - ∫Γ G and C' = -d C - ∫Γ C + ∫Q G (plus forcing). These are the DIA equations of `judge3/checks.py.txt`, every term.
Records need not be Gaussian: only C enters. Assumption on record: partners are independent. It inherits DIA's ride fault.
*Replay* (`f1dia`, settled state solved on a lag grid): case R fed .293 (card .295; exact 0). Case P .38, 6.20, 1.90 (card .38, 6.18, 1.90).
Two-trio q = 15, 30, 60: all nine card figures replay, with couplings (-2,1,1) in both trios, which the card does not state.
"Worth another look if": nothing as a new form.

**F2.** The card itself calls the recorded quantity a free choice that changes the answer. So it is not one equation. Worth another look if something forces the quantity.

**F3, paper.** What y pays to the other trio is a pair-closure expression (self-made C and G, second order). What that pair receives in its own live run
is the exact three-body average (all orders). They agree to second order. No identity ties them beyond it. So the line sends it to the run.
**F3, run** (`f3.py.txt`, line's set-up, rebuilt from the card). The card doesn't say how the partner's answer G is had. I ran two readings and both fail, so the missing detail doesn't decide.

| | 20000, h .01, seeds 1, 2 | 80000, h .005, seeds 1, 2 |
|---|---|---|
| exact, one pair minus the other | -.035, +.002 | .000, -.002 |
| F3, G = C/C(0) | 2.19, 2.22 | 2.24, 2.20 (+105 to 108% of what the live pair gets) |
| F3, G from the partners' own equation | 1.46, 1.48 | 1.51, 1.47 (+61 to 63%) |

Second reading: live fed energies .24, 1.20 and y loses 6.3, as the card has (.24, 1.20, 6.1); its "10 to 22%" is the imbalance over y's whole loss (mine 23%).
Exact: y loses 5.95, fed .297, 1.49 (card 5.9, .298, 1.49). Limits: echo found by 8 passes and held fixed while draws and step were refined; memory cut at age 6.
Broken assumption: the followed trio alone keeps exact three-body motion; the same trio heard by y is a taped pair. Both sides of one exchange are computed differently.
*Which trio is followed* when a swirl sits in many: the card does not say. Unforced. Worth another look if both sides of every exchange come from one expression.

**Size.** 400 x 100 x 100 x 100 x (C and G, 9 components) = 7e9 does follow. The 1e9 for a direct simulation is per instant and from memory. Park, not death.

## T3
**A-all, A-x, A-x2: form dead.** Take swirl speed to zero at fixed St, wall-free. The exact motion is then linear rapid distortion. A long wave grows at κ|ω| ≤ about κq,
so over a fixed St it does nothing: κq/S = (κℓ)(q/Sℓ) → 0. The form's condition ω² ≥ 0 is unchanged if q is scaled, so its push has the same effect on the shape at any q.
It adds an order-one change to an exactly carried linear part. Size: at St 8, R22/q² is .14 with the push (card's log) against .018 without (rerun of `t2`: stiffness crosses zero near St 1.7 and reaches -.15).
Broken assumption: the wave acts fast enough to hold the state on the fence. Worth another look only if the wave's time is shown short against 1/S, which the long-wave premise denies at small q.
**A-x and A-x2** also have no solution as written: ω² < 0 persists on two grids (c.log, c2.log; f.log, g.log). Read from the card's logs, not rerun.

**T3 B: no decision** (`t3b.py.txt`; H+1 distinct phase groups by the cosine symmetry). H = 1 reproduces the card's t7 numbers.
St at which max |g|/S passes 100:

| κq/S | H | base step | half step | 72x144 directions |
|---|---|---|---|---|
| 3 | 1 | not by 20 (62) | not by 20 (62) | |
| 3 | 4 | 15.2 | 15.2 | 17.5 |
| 3 | 8 | 11.0 | 11.6 | |
| 3 | 16 (extra) | 10.6 | 9.3 | |
| 10 | 1 | 16.3 | 16.2 | |
| 10 | 4 | 12.0 | 11.2 | 17.7 |
| 10 | 8 | 9.5 | 9.6 | |
| 10 | 16 (extra) | 4.0 | 4.8 | |

- Not NOT STOPPED: it does not stay under 100. Not DEAD: times differ by far more than 10% across H, and the log rate at 100 (.12 to .92) never doubles the rate at 10 (.34 to 46).
- Rate used: ln 2 / (time from L/2 to L). That choice is mine. The average rate from 10 to 100 is lower still than the rate at 10.
- Not converged in H: earlier with every doubling, and the top harmonic holds a large part of |g| (often a fifth to a half). Directions not converged either (at St 16, κq/S=3, q² 31 against about 5).
- A flaw in the line: |g| jumps sharply first, which makes the rate at 10 huge, so "doubled" can hardly be met. The 10% clause alone already gives CAN'T TELL.
- At H = 1, κq/S = 3, growth after St 12 is nearly linear (about 7 per St): the card's "runaway" there was its stop at 30, not an acceleration.
- **Spanwise stiffness:** unpushed, negative from St 1.7 to 20 (-.02 to -.12 of q²). Pushed, every phase crosses at St 2.0 and first returns to ≥ 0 between St 4 and 10; some phases go negative again later (logs).
- Missing for a verdict: a solution converged in harmonics and directions, and the number κq/S.

**T3 C: parked.** No push, no E(k).

## S2
**S2-A: form dead** (`s2a`, card's own program, h .001 → .0005). Exact fed energy .001 and falling; D = 2, 3, 4, 8 give 0, .20, .44, .98. D = 5, 6, 7 run off at t 3.86, 2.24, 1.90, both steps.
Scaled eigenvalues below -.01 survive: -55 (D=8), and in the second case -.29 (D=4), -8e3 (D=6), -.097 (D=7). Broken: the Gaussian weight. Worth another look with a weight that keeps the table possible.

**S2-B: form dead.** A uniform random speed is a Galilean boost in every realisation, so equal-time energies and fluxes cannot change. The form averages legs apart: with k=1, p=q=10, vt=0.3 the factor is 1.2e-4, not 0.956.
- About the line: it names R1, but R1 as written in `requirements.md` is a *constant* speed, which B passes. The random demand follows from it realisation by realisation, so I find the line sound. It condemns Eulerian DIA too.
- The card's entry is wrong for a fixed ride: with k+p+q = 0 the legs' phases give exactly the carried phase, and a Gramian-based cut is unchanged by an imaginary shift (paper; the cut was never run). So fixed: exact; random: fails.
Broken: legs averaged separately. Worth another look with memory belonging to the trio (that is B′, which fails size).

**S2-B′: parked.** One sentence, not built, fails the size demand.

**S2-C: form dead, this rate only.** Plain shear, corotating: a' = Ss - λa, b' = -a', s' = (b-a)S/2 - λs + (4/15)KwS. Steady: s = (4/15)Kw x/(1+x²), x = S/λ, so -uv ≤ (2/15)K with Σw = 1.
The bound also needs every w_n ≥ 0, which the card does not state. Free thin shear layers in `data/free_shear_agard` (`s2bc`): Bell and Mehta mixing layer, last station, |uv|/K = .32;
Gutmark and Wygnanski plane jet, y/y_half 0.8 to 1.2, .27 to .28. Both ≥ .2 by more than a third. These are measurements of self-similar layers, where the strain seen by the fluid changes slowly; the bound is the steady one.
Broken: the corotating rate. Worth another look with another objective rate, if something forces it. Weights, rates and K stay ungiven.

## Where cards don't replay
- Nothing numeric that I reran failed to replay, apart from the "fixed ride fails" entry (S2-B).
- Fence: 2/15, three waves -1/3, min ω² .133, .078, .041, .009, -.017, 27 moments, other drives, A-all means: replay (means from its logs).
- Not stated on the cards: F1/F3 two-trio couplings; how F3 gets G.

## Not checked
A4: one-rate version, ride spread W, F3 at q = 15 and 60, F2 numerics. T3: A runs not rerun, push slopes (+.12 per s², -.05 per St), H = 8 on fine directions.
S2: compressibility (the other part), the second trio case at D = 2, 3, 5, the balanced cut.
