JUDGE REPORT  mode=AUDIT  item=proving ground  commit=feaa0c3

VERDICT: NOT UPHELD as a screen. The arithmetic reproduces, but a law that is not objective passes every EXACT check, legitimate laws are marked MISSED, and several calibration lines are not what the guide says.

Replay: 20/20 control tests pass, and the validation output is byte-identical to the committed log.

FINDINGS

1. **decides: the frame check misses non-objective laws** (`pg_shear.py`, `rotating_frame`).
   - It compares only the stress and its first derivative. Rates of carried scalars and of other carried tensors are never compared.
   - My law: SSG plus `-eps*|Om|` in the eps rate, with Om the observer's own rotation. It meets all six exact checks.
   - For one flow, d ln eps/dt is +0.126 for a fixed observer and −0.581 for one rotating at R=−1.
   - The transformation itself is correct. SSG and an absolute-vorticity law pass, and missing Coriolis terms are caught.

2. **decides: legitimate laws get MISSED under "limits every law must meet".**
   - *Zero mean shear must give finite nu_t.* The test state has tau=0.3 and dUdy=0, where an eddy viscosity must diverge. A stress-share law (−uv = tau·f(y+)) is MISSED, then "cannot tell" on every solve.
   - *Vanishing viscosity.* A law with a finite limit approached as 1/ln Re is MISSED. The text itself says "an expectation, not a theorem".
   - *Zero shear in a rotating frame.* This is exact only for linear terms, as its text admits. An objective law with weak nonlinear rotation anisotropy is MISSED.
   - *Turning of the strain axes (Spalart-Shur type).* The interface never passes dG/dt, so such a law can't be written correctly. It gets MISSED, not "not testable here".
   - Non-local and wall-distance laws run properly.

3. **decides: reference lines (question 2).**
   - *Superpipe.* The line is 2.2% "as SPEC section 5". SPEC takes the largest part, including independent sources. The tool's own Furuichi comparison gives 2.5 to 6.5% where the fit applies, and SPEC's bands on rows 11 to 16 are 2.9 to 5.5%. So "12 of 12 beyond" for version 1 is not a valid miss count.
   - *Boundary layer Re_θ 4061: "no second source" is false.* `profile_ReTheta_4000.csv`, in the directory the tool already reads, gives C_f 1.9% higher, about 1.5% after a Re^(−1/4) correction. The line is 1%.
   - *1% floor.* It is applied to three pipes that have a second source. SPEC uses a floor only without one.
   - *Plain shear.* The "seven sources" come from about four groups. Only 4 of the 7 meet all three stress lines themselves. A St 8 to 16 average is compared with the law at St 100.
   - "READMEs state no other uncertainty" is wrong: Furuichi states 0.86 to 0.90%.

4. **decides: the hint may not kill.**
   - `judge/v2_ten_ideas.md` finding 2 already ruled this kind of rotating-shear filter "a warning, not a killer". The guide says "may kill a form".
   - At R=−1/2 all four published models are outside, SSG included, so it does not discriminate.
   - The band is the min-max of two runs at Taylor Reynolds number 32, pooled over time, with no uncertainty.
   - "Kill" would be wrong for transient or low-Re effects, start-state mismatch, wall-only laws, or a miss by a constant rather than the form.
   - It prints numeric targets, beta and R-ranges on every run. Nothing stops tuning to them. SPEC section 9 permits this flow only for stress-carrying versions, after a judged test.

5. **limits: rows and proxies (question 3).**
   - No default solve is on a row or a declared twin. I compared equations and Reynolds numbers.
   - The guide says channel rows are spent only by `--row-profiles`. But the default channel 5186 lies on the same friction curve as row 4 (Re_τ 4179) and open-channel row 22. That is the argument already accepted for Superpipe.
   - Channel, open-channel and pipe rows should all count as calibration rows of any law developed here.

6. **limits: NaN is reported as "met".** A law returning NaN whenever Om≠0 gets "met, mismatch 0.0e+00" on both the turned-axes and frame checks, because `max()` and `>` drop NaN. `_compare` has the same flaw by reading.

7. **limits: stress symmetry is never checked.** `eigvalsh` reads one triangle. My asymmetric law showed a smallest eigenvalue of 0.667 where the symmetric part has 0.166. My two asymmetric laws were flagged only through other parts of the realisability row.

8. **limits: per-flow switches pass.** `geometry` is handed to the law. Version 1 with length factors chosen by flow (0.998, 1.012, 0.985) meets all wall exact checks. Its met C_f lines go from 2 of 8 to 6 of 8 in one try.

9. **limits: the count (question 5).**
   - It works in normal use and survives `| head`.
   - Accidental bypasses:
     - `--no-count` on a never-counted formula gives no warning.
     - Calling `run()` directly does not count.
     - The file is gitignored and lost with the container.
     - The digest ignores imported modules (version 1 imports its law).
   - Three Rogers & Moin runs count as one flow; three boundary layers count as three.

10. **minor:** wall Omega has no objectivity check. Grid error is small (up to 0.07% on version 1), but the 0.5% tolerance is half the 1% line.

WHAT A CLEAN SHEET MAY CLAIM: the law ran, passed the sampled symmetries, and lies near the listed calibration data.

WHAT IT MAY NOT CLAIM: objectivity, realisability in general, universality, any row, or evidence for a law. A MISSED is not yet grounds for rejection.

MUST CHANGE FIRST: findings 1 to 4 and 6; symmetry; the channel-row declaration.

HEAVY USE AS FITTING (question 7): hundreds of tries against about 25 printed signed errors is a fit, whatever each file declares. Two safeguards:
- Development runs show exact checks only. Calibration errors are shown once per form, with constants committed beforehand.
- The tool writes a committed register itself, refuses uncounted new digests, and quotes M with every result.

NOT CHECKED
- `tools/verify_logs.py` (it needs a worktree; I diffed directly).
- Primary papers, and digitised values against figures.
- Closed directories.
- Rough, compressible and Couette rows as proxies, beyond the guard's twin table.
- My scratch directory is removed; no repository file was changed.
