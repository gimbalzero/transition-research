JUDGE REPORT  mode=DERIVATION  item=v2_rapid_law.md sections 1-4 (form 1)  commit=b6967a18

**VERDICT: SOUND WITH LIMITS.**
The algebra holds and the pass is real. But "no constant" hides a choice that can turn the pass into a fail. Nothing here is ready to freeze as a prediction.

## 1. ALGEBRA: right, one wording misleads
- **Count confirmed** by my own rank calculation. Free numbers after continuity, +R, +D, +Q\*: 15, 11, 8, **5** in plane flow; 27, 21, 16, **9** in general.
- **`limits`: only three of the five reach the rapid part** in a given plane shear or plane strain, and none reaches it through rotation. The other two matter only for carrying D and Q\* forward. "Those five are the closure" overstates what the pressure term needs.
- **Ranges confirmed at R = 0** with my own directions at two resolutions: 12 part -0.14 to 0.58 (page: 0.62). `minor`: these are inner estimates, as the log says; the page calls them a "bound".

## 2. CLOSURE: well defined and unique, but a choice is hidden
- **Defined:** energy-weighted wave direction and real velocity direction, uniform measure, averages R, D, Q\*. The dual problem is convex, so there is one answer for any state inside the possible set. At the edge (one- or two-component states) it exists only as a limit.
- **Frame:** the measure has no preferred direction. Rotation enters only through the exact gradient term and the state.
- **`limits`, the main finding: other equally constant-free entropies give other laws.** States below half of "five = 0"; none is worse than SSG:

| Entropy | Shear (needs 9 of 12) | Strain (needs 5 of 6) | |
|---|---|---|---|
| Form 1, real velocity direction | 10 | 6 | pass |
| Complex amplitude (elliptic polarisation allowed) | 8 | 6 | **fail** |
| Gaussian field, log determinant | 5 to 6 | 4 | **fail** |
| Matrix (von Neumann) entropy | 10 | 6 | pass |

- The page declares the Gaussian fork, not the polarisation or matrix ones. Physics doesn't pick among them. It is a discrete assumption, not a fitted number, and must be listed. Switching now would be another form, chosen after seeing the result.
- **Added fact 2, confirmed:** unweighted wave directions from isotropy are exactly angular central Gaussian (checked at S t 2; Bingham misses fourth moments by up to about 2%). Form 1 weights by energy, so this doesn't refute it. It does show that linear theory doesn't produce the entropy form. The choice is an assumption, not a consequence.

## 3. TEST
- **Order is right.** Criterion in 6a563a7a (13:38:32), form and extra strain states in 0fd41089 (13:40:56), result in 8be6bb97 (13:42:28). Criterion unchanged. The script takes 23 s, so the times are possible. Git can't exclude an unrecorded earlier run.
- **Reproduces:** both logs came back identical. `minor`: `verify_logs.py` accepts differences up to 0.1, larger than every form 1 error, so it can't guard these numbers.
- **"Passes" is right.** My own code gives 10 of 12 and 6 of 6.
- **`limits`: late states aren't converged.** The page varied only the eddy grid of the closure, not that of linear theory. At R = 0, S t 8, I get form 1 error 0.024 to 0.026, not 0.010; plane strain at time 4 gives 0.005, not 0.028. The verdict survives; those entries don't meet the 2% rule.
- **Moderately hard only.** Twelve states are four points on three paths, all from isotropy. It misses at R = 0, S t 1 and 2.
- **`limits`: from another start it can lose its advantage.** After an axisymmetric expansion, then shear at S t 1, 2, 4, the error is 0.10, 0.12, 0.12 (SSG 0.15, 0.14, 0.18). Two other pre-strained starts did well.
- **`limits`: the comparison with LRR and SSG isn't fair as scored.** With the same inputs, "five = 0" is the fair rival. Otherwise every model must carry its own state from isotropy. I ran that (one resolution):
  - Rapid-part error of form 1 with Q\* is below SSG's in 12 of 12 states (R = 0: 0.011, 0.050, 0.045, 0.031 against 0.091, 0.137, 0.201, 0.239).
  - Energy is still wrong late: 11.7 against 6.7 exact at R = 0, S t 8; 131 against 74 at R = -0.5.
  - **Without Q\*** it fails at R = -0.5, S t 8: 0.286, SSG 0.201. "Q\* could be left out" isn't supported once the law carries itself.
- Linear theory is a fair judge of this closure step, not of slow turbulence. **Added fact 3** strengthens that: the prior-art report says D and R separate in slow strain far from linear theory.

## 4. WORDING, WORD FOR WORD
> "Given the exact R, D and Q\*, one declared maximum-entropy choice, without a fitted number, reproduces the rapid pressure term of linear theory from isotropy better than setting the open numbers to zero, and passed a criterion written beforehand. Other constant-free entropy choices fail that criterion, and nothing is shown for slow or steady turbulence, for other starting states, or for any benchmark row."

**Not allowed:** "derived", "fixed by theory", "a new principle", "beats LRR and SSG" without the unequal inputs, "Q\* is unnecessary".

## 5. BEFORE ANY PREDICTION AT R = 0 IS FROZEN
I solved the page's steady balance (R, D only, one rate c_D, isotropic dissipation) at round illustrative stresses, not repository data:

| c_D | Rapid part, rms from SSG | Best g1 | Misfit left |
|---|---|---|---|
| 8 | 0.04 | 3.1 | 0.042 |
| 2.5 | 0.10 | 4.4 | 0.037 |
| 0.5 | 0.19 | 6.0 | 0.027 |

**`decides` for the next step: the whole pressure term hardly separates c_D from g1.** The misfit is nearly flat and no larger than form 1's own error, so the "one check left" may check nothing.

The next step must show:
1. The full D equation, with every assumption listed: equal rate in all directions, no transport, isotropic dissipation, linear slow part, Q\* kept or dropped with a reason that survives point 3.
2. A solution that exists, is unique and is a possible state.
3. c_D fixed by the calibration list with a stated interval, and that interval carried into the three numbers. If c_D and g1 don't separate, no freeze.
4. A gap to LRR, SSG and the best constant set larger than closure error (at least 0.05), c_D interval, measurement and box errors, each listed apart. LRR and SSG differ from each other by only about 0.05 to 0.06 there.
5. The spread between entropy choices, counted as closure uncertainty.
6. `limits`: the stationary-shear data are marked "unseen until a use is frozen". The page's "early check at the known R = 0 stresses" needs that use declared first.

**NOT CHECKED:** papers cited, including TF-61; the prior-art report's own claims; section 2; the wave-share numbers in section 3; ranges at R = -0.5 and -1; my steady balance at a second resolution or against data. No sealed, injection or split data opened; nothing committed. My scripts: /tmp/claude-0/s/755704392552/scratchpad/judgelic0
