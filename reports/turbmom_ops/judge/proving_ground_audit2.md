> Second and last round. Stored verbatim. The judge is Thora in the roster; the brief used the name "Ruth", a name already taken. The brief: changes since feaa0c3 only,
> two choices of the author named for a ruling, no view of ours stated.

JUDGE REPORT  mode=AUDIT (second round)  item=proving ground  commit=40cffaa3
VERDICT: UPHELD WITH LIMITS, as a screen that warns. It is not upheld as an automatic rejector.
The first audit's test laws now get the right verdicts and everything reproduces. But EXACT still marks some sound laws MISSED, one of them through the new dG argument, and some friction lines are too narrow.

Replay: all 43 control tests pass (run in two overlapping parts). The eight controls' output is byte-identical to the committed log.

QUESTION 1: THE FIRST AUDIT'S FINDINGS
1 Frame check: closed for the law named (now MISSED, "rate of eps"). Sampling limit remains (F5).
2 Sound laws MISSED: partly closed. Finite nu_t, vanishing viscosity and rotation without shear are now expectations. New or remaining cases: F1 to F3.
3 Lines: partly closed (F4, F6). Superpipe and boundary layer 4061 are repaired.
4 Hint: closed as a killer; it prints words only. See F9.
5 Row declaration: closed for channel, open-channel and pipe rows.
6 NaN: closed. NaN in rates, stresses and wall values is caught at sampled points. It now over-reaches (F3).
7 Symmetry: closed. An SSG variant with a small antisymmetric part is MISSED on two checks.
8 Per-flow switch: open by nature, and stated correctly.
9 Count: partly closed (F7, F8).
10 Minor: wall Omega still has only the units and reversal checks (stated). Grid tolerance is now a quarter of the line, at most 0.2%.

FINDINGS
F1. **decides (against automatic rejection): the dG argument makes an objective law MISSED.**
   - My law: k-epsilon plus a stress term linear in the objective rate of strain, dS + Om S - S Om. This is a standard second-order form.
   - My own check, two observers at finite times with the true G(t) and dG(t): stresses and rates agree to 2e-16.
   - The tool: "change of rotating frame MISSED, 3.1e-01 (rate of the stresses)".
   - Cause: `rotating_frame` in `pg_shear.py` holds dG fixed in its time difference, but for the rotating observer dG turns too.
   - The committed control uses the square of the turning, whose derivative vanishes there, so it cannot see this.

F2. **limits: the quarter-step rule does not catch very stiff laws.**
   - My law: SSG plus a harmless scalar relaxing to 1 at rate N eps/k. N=100 and 300 meet everything; N=1000 reads "cannot tell".
   - N=3000: isotropic decay MISSED, "k goes 1 -> 16.3". At a sixteenth of the step, k falls to 0.17, as it should.
   - N=10000 and 100000: decay and realisability both MISSED.
   - Both step sizes are unstable, so the failure "repeats". The committed control uses rate 300 and leaves realisability out of its assertion.

F3. **limits: other sound laws that read MISSED.**
   - A bounded non-local length using S and dS/dy gives 0/0 on the profile with dUdy = 0 everywhere. It reads MISSED on "zero mean shear", which the same line calls "an expectation, not a theorem". This contradicts the guide.
   - A homogeneous law with a low-Reynolds-number factor has no viscosity input. With nu among its constants it is MISSED on dimensions, not "not testable here".

F4. **limits: friction lines are narrower than SPEC section 5 gives.**
   - Boundary layer 6500 (line 1.21%): `data/bl_zpg_oilfilm_nagib2007/osterlund_cases.csv` has a KTH oil-film fit value at Re_theta 6511, 2.3% above Sillero. That is another group and facility, within 2%. The Nagib fit gives 1.5%.
   - Pipes: SPEC's second edition also carries independent sources by interpolation. Pirozzoli et al. 2021, which the tool uses at 5300, spans the other three.
   - My log-log interpolation gives 1.7% at 11700, 1.5% at 19000 and 1.2% at 37700. The tool has 1.0, 0.37 and 0.14%. The same interpolation on El Khoury's own values errs by 0.2 to 0.3%.
   - SPEC's list of sources for interpolation does not name this paper, but `bands.md` uses El Khoury interpolated against pipe rows (0.74% on U_b at Re_tau 496).
   - Effect: version 1 at 19000 (-1.52%) is MISSED now and would be about on the line.
   - The bench's own noise: feeding it the data's own eddy viscosity gives C_f -0.18 to -0.21% at the three lower pipes, -0.36% at the channel, -0.73% at pipe 37700 and +0.10% at the boundary layers. That is half the 0.37% line.

F5. **limits: a non-objective law still passes every exact check.**
   - SSG plus 0.5 eps (Om_vec . S . Om_vec) in the eps rate, with Om the observer's rotation, meets all of them.
   - The frame check turns only about the span of plain shear, where this term is zero. The guide's "exact checks are samples" covers this, but does not say that all three frame rates share one axis.

F6. **Rulings on the two declared choices.**
   - (a) Four plain-shear sources: **acceptable as a lenient line, not as SPEC independence.** Strictly there are three.
     - Three-source lines: 0.031, 0.026, 0.009, 0.145 (b11, b22, b12, P/eps). The tool has 0.037, 0.030, 0.014, 0.330.
     - It changes verdicts: P/eps of both LRR models (1.94) is met with four and missed with three.
     - One tunnel run (Tavoularis & Karnik A) is averaged to St 26, not 16 as the guide's table says.
   - (b) 0.14% at pipe 37700: **it follows SPEC's within-2% clause, and not counting it is safe against false misses.** But "not informative" is wrong.
     - The mixing length is 11.68% off there and reads only "reported".
     - With the interpolated source the line would be about 1.2%. Read the signed error by eye.

F7. **limits: "form" also removes the names of the inputs.** They are strings, so l = k y D and l = k delta D have the same form, and so do returning "l" and "nu_t". The second, different law is refused as "already shown". The guide's definition says every string goes, but not this consequence.

F8. **limits: a way round the register that the guide does not list.** A law reading its constant from a text file beside it keeps the same digests. I changed 0.41 to 0.38: evaluate ran again, "already counted", total unchanged. (I stood in for the commit check, which by reading covers only Python modules.) So "the same file may be repeated: it shows nothing new" is not always true. `--register` with another file also resets the once-per-form rule.

F9. **limits: spent rows are incomplete.** The rotation warning reads rotating homogeneous shear for every homogeneous law. SPEC section 9 allows that flow only for stress-carrying versions, after a judged test. "Right/wrong sense" can still steer a choice, yet neither the guide's "spent" section nor the output declares the flow as seen.

F10. **limits: an error hides violations already found.** k-epsilon fails realisability in 15 histories. If the law also raises an error in a later history, the row reads only "cannot tell".

F11. **minor.**
   - The wall-order check looks only near y+ 1e-4. A length whose damping vanishes above y+ 0.01 meets it.
   - NaN between sampled wall points is not seen.
   - Repeat runs are not appended to the register, though the guide says every run is.

QUESTION 4: Once per form, the commit requirement, M and the printed rows work in normal use. The per-flow switch, "accidents, not intent" and per-branch holes are stated correctly. The list is not full: F7, F8 and F9 are missing.

QUESTION 5: WORDING TO USE
WHAT THE RESULT MAY CLAIM (clean sheet): "The law ran, broke none of the sampled exact checks, and lies within the bench's lines on the calibration flows listed. This is no evidence for the law."
WHAT IT MAY NOT CLAIM: objectivity, realisability or universality in general; anything about a scored row; a prediction; a response to rotation, curvature or roughness.
MISSED UNDER EXACT: "A MISSED under EXACT rejects the equation as written, not the idea behind it, and only after someone has confirmed the violation by hand or by a separate calculation. It rejects nothing by itself if:
 - the law uses NEEDS_DG and the row names 'rate of the stresses';
 - the law has a rate much faster than the turbulence or the shear;
 - the row is marked an expectation;
 - the law needs viscosity in homogeneous flow."
MISSED UNDER CALIBRATION: a distance from data, never a rejection. Pipe misses below about 1.7% and boundary-layer 6500 misses below about 2.3% are not distinguishable from the spread between sources.

NOT CHECKED
- `tools/verify_logs.py` (I ran the controls and compared the output directly).
- Primary papers, and whether they state uncertainties the guide says are absent.
- The Superpipe comparison on real surveys (code read, controls run).
- The guide's figures for the per-flow switch (1 of 4 to 3 of 4), and the 115 tries entered as "before this register".
- A real evaluate of a new committed law, since I may not commit.
- Closed data, score and run pages. I did open `b1d/versions.md` and saw its register and screen lines; nothing here rests on them.
- No repository file changed (git status clean); my scratch directory is removed.
