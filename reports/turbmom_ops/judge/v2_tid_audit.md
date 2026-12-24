JUDGE REPORT  mode=AUDIT  item=T-ID stage one (b1d/v2_tid.md section 10, screens/tid_stage1.txt)  commit=6feecad8 (run at 0b6dd104)

**VERDICT: UPHELD WITH LIMITS**

MISFIT is what the frozen rule returns. It reproduces twice, and no units error or factor of two causes it. It rests on chosen error sizes, on the first about four shear times, and largely on one paper (HOM25). It does not name a cause.

## FINDINGS

**1. (supports) Process is clean.**
- Between 2e5af25 and 0b6dd104, `turbmom_v2_tid_common.py`, `tid_run.py` and the input data are unchanged. The page changed only by A and B, the status line and the "twelve sets" wording the judge asked for.
- The register line (count 6) is in 0b6dd104, before the outcome commit.
- My rerun of the committed runner is byte-identical to `tid_stage1.txt`. Git shows one output commit; it can't prove there was only one run.

**2. (supports) Independent script reaches the same numbers.** I used my own tensor equations, file reading, covariance and fit; steady states by long march.

| | chi2/dof | penalty | slow runs alone |
|---|---|---|---|
| trend 1/Re | 1.547 | 24.63 | 1.056 |
| trend 1/Re² | 1.614 | 20.54 | 1.065 |

The constants agree to the printed digits.

**3. (supports) Shear number, your two messages. No factor of two.**
- **HOM25:** the file's 33.52 is S q²/ε. From its own stresses and dissipation, S k/ε is 16.76, and T-ID uses that. Its printed stress budget closes at all nine times with S = 10.
- **Energy balance, loss needed over loss used, whole history:** R&M u 1.04, w 1.01, x 1.09; HOM24 1.03; HOM25 0.97; Brethouwer A 0.99, B 0.98; HOM20 0.95. A factor of two would give 0.5 or 2.
- **Not independent:** Brethouwer A (ε from the balance) and HOM20 (same, by its file header). Brethouwer B is independent: ε is read from figure 13, scaled by the text's 18.
- **The author's claim at d1032a5b is confirmed, with a gap.** It sums from S t 2 only and leaves out HOM20. The first interval is where an input is wrong (finding 4).

**4. (limits) Two input faults. Neither changes the verdict.**
- **R&M ε/k between S t 0 and 2** is interpolated over one wide gap. The needed loss there is 1.16 (u), 1.10 (w) and 1.31 (x) times the loss used. The made-up tests allowed only 3%. These are slow runs.
- **HOM24's Re_λ column** follows its header formula, sqrt(10K/(εν)), which lacks a velocity factor. The standard definition gives 48.8 at S t 12, not 34.1.

| Corrected | 1/Re: chi2/dof, penalty | 1/Re²: chi2/dof, penalty |
|---|---|---|
| R&M ε/k closed by the k budget | 1.51, 22.8 | 1.57, 18.5 |
| both faults | 1.51, 22.6 | 1.57, 18.1 |

**5. (limits) HOM25 carries much of it.** Shares of chi2 (308):

| Runs | Share | Per number |
|---|---|---|
| R&M u, w, x | 113 | 1.1 to 2.0 |
| HOM25 | 72 | 3.0 |
| Brethouwer A, B | 49 | 1.6 |
| HOM20 | 26 | 0.7 |
| four steady states | 33 | 2.7 |
| HOM24 | 15 | 0.4 |

- By component: b_11 169, b_22 90, b_12 49. By time: S t 2 and below holds 110 of 308 (60 numbers); S t above 12 holds 71 (21 numbers).

| Left out (diagnosis only) | chi2/dof | penalty |
|---|---|---|
| **HOM25** | **1.29** | **9.1** |
| HOM25, 1/Re² | 1.32 | 9.0 |
| HOM25, both inputs corrected | 1.24 | 8.0 |
| same, 1/Re² | 1.26 | **7.7** |
| Rogers & Moin | 1.18 | 35.7 |
| b_11 | 0.82 | 12.9 |
| Brethouwer | 1.51 | 18.2 |
| any other paper, one R&M run, or b_22 | 1.40 to 1.79 | 19.6 to 32.0 |

- No single paper or component removed gives a pass as frozen. Without HOM25 the result sits on both limits and is not distinguishable from a pass.
- I did not remove b_12 or an initial state.

**6. (limits) The two fast papers disagree with each other.**
- b_11 at S t 8 is 0.425 (HOM25) against 0.36 to 0.37 (Brethouwer). At S t 12 it is 0.484 against 0.334.
- The assumed paper error is 0.026, taken from late-time scatter of four papers.
- S k/ε also differs (16.8 against about 14; 18 against 12), so part may be physics. The list can't separate the two.

**7. (limits) Dependence on the errors.**
- **All errors scaled:** chi2 passes at a factor of 1.09 (1/Re) or 1.11 (1/Re²). The penalty needs 1.78 or 1.62. So chi2 is marginal, and the penalty carries the verdict.
- **One part changed (1/Re):**

| Change | chi2/dof | penalty |
|---|---|---|
| station 0.02 | 0.99 | 20.4 |
| run 0.02 | 1.25 | 19.0 |
| paper × 1.5 | 0.93 | 12.7 |
| paper × 2 | 0.62 | 7.3 (passes) |
| drift time 8 | 1.61 | 24.0 |

- **Is that inside what the sources state? It can't be said:** no source states an uncertainty of b. Digitising (below 0.01) is far too small to do it. A paper error of 0.05 is not excluded by finding 6.
- "Stated errors" therefore means this page's chosen errors.

**8. (limits) Dependence on the time window.** All histories still start at S t 0.

| Times scored | chi2/dof | penalty |
|---|---|---|
| 0 to 8 | 1.56 | 20.0 |
| 0 to 12 | 1.52 | 21.4 |
| 0 to 4.5 | 1.59 | 16.6 |
| from 2.5 | 1.46 | 11.9 |
| **from 4.5** | **1.15** | **7.3 (passes)** |
| from 4.5, 1/Re² | 1.20 | 9.4 |
| from 6.5 | 1.06 | 7.3 (passes) |

- Late windows also have fewer numbers, so less power. The late fits move g1 to 6 to 8.
- **Log layer:** not the cause. Without it the result is 1.54, 28.1 (committed); with both inputs corrected as well, 1.50, 26.0.
- **Bounds:** not the cause. With them off, 1.53, 29.6.

**9. (limits) Uneven dissipation does not explain HOM25's largest misses.** This uses its printed budget, in units of S k. "Needed" is rapid + slow − uneven dissipation.

| S t 8 | 11 | 22 | 12 |
|---|---|---|---|
| needed | −0.108 | +0.050 | +0.079 |
| of which uneven dissipation | −0.041 | +0.032 | +0.004 |
| whole-list set gives | −0.199 | +0.100 | +0.145 |

- Taking the dissipation part out moves the target further from the model in 11 and 22, and hardly at all in 12.
- It is checked only at this run's states. No other run has a printed dissipation tensor here.

**10. (minor)**
- 7.81 is the 95% point for three numbers, but five constants are refitted. For five it is 11.07. The scored run exceeds both; the run without HOM25 exceeds only 7.81.
- HOM20's scattered first station (noise 0.030) is taken as exact.
- "ε/k is measured" overstates it: for Brethouwer A and HOM20 it comes from a balance.
- With g2 free the output prints "open: g4, counts: g4". Under MISFIT that has no meaning, and section 10 rightly does not use it.

## IS THE HEADLINE RIGHT AS IT STANDS?
"One set of this linear form can't follow the list's own shear flows within the stated errors" is correct only if read with: errors chosen on this page, five constants inside bounds, ε/k prescribed, a 1/Re or 1/Re² trend, histories from S t 0. Section 10 should not be quoted without findings 5, 7 and 8.

**Published models**
- LRR's pressure term lies inside the tested form. SSG's lies inside the fit with the quadratic term free, which has no verdict. At these errors, with measured ε/k, the published constants give chi2/dof 2.74 (LRR) and 2.71 (full SSG).
- That bears on their homogeneous pressure terms along these histories only. It says nothing about SSG or SSG/LRR-omega as complete models: their own scale equation, blending, diffusion and walls were not run.

## WHAT BROKE: CANDIDATES (neutral; none established)

| Candidate | For | Against or open |
|---|---|---|
| Shear number | slow runs alone reach 1.05; fast runs pull the set away | tied to paper; only two fast papers, and they disagree |
| Reynolds number | R&M runs separate steadily; without R&M chi2/dof is 1.18 | a trend is already fitted in two forms; at equal Re_λ of about 45, b_11 is 0.21 (R&M u, S t 14) against 0.425 (HOM25, S t 8); penalty rises to 35.7 without R&M |
| Strain history, start state | failure sits in the approach; times from 4.5 pass with 1/Re; HOM25's rapid 12 part falls from 0.42 to about 0.02 while S k/ε stays 14 to 18 | late windows have less power; fail with 1/Re² |
| Nonlinear terms | b is largest where the misfit is largest | one slow quadratic term does not help (1.54, penalty 38.4); nonlinear rapid terms untested |
| Uneven dissipation | up to about 0.05 S k in HOM25 | does not account for its misses (finding 9); unknown elsewhere |
| Dissipation-rate input | real fault in R&M, S t 0 to 2 | correcting it leaves MISFIT |
| Errors too small, or correlated between papers | paper error × 2 passes; the fast papers differ by up to 0.15 | no source gives a size |

**WHAT THE RESULT MAY CLAIM:** MISFIT under the frozen rule, with both trends, reproduced independently. SPEC's second exception stays shut and T-ROT is not run. The headline sentence, with the reading above.

**WHAT IT MAY NOT CLAIM:**
- that a class of laws, SSG, LRR or SSG/LRR-omega is refuted;
- that shear number is the cause;
- that any constant is open or fixed, or that the slow-run set is a usable fit;
- that the misfit exceeds measured uncertainty;
- that it is independent of HOM25 or of the first shear times.

The leave-out and window numbers here are diagnosis. They may not be used to choose data for a new fit.

**NOT CHECKED**
- The papers themselves (Lee 1990, Brethouwer 2005, Sarkar 1995, both Tavoularis papers): files, headers and READMEs only. Brethouwer's start value of 18 is taken from the README.
- The true Re_λ of the Tavoularis papers (200 assumed) and ν for HOM20; the effect of HOM20's start error.
- HOM27's mapping: stage one does not use it; the gate checked it by hand.
- False-alarm rate with a realistic ε/k error.
- The remaining steps of the d1032a5b branch.

No closed data were opened and nothing was committed. My worktree is removed. Diagnostic scripts and outputs are in /tmp/claude-0/s/755704392552/scratchpad/tmp.MThYphoTzk/s (they need a worktree of 6feecad8 beside them as `wt`).
