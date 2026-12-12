JUDGE REPORT  mode=AUDIT (infrastructure)  item=claims layer  commit=ea50d45
VERDICT: NOT UPHELD
The claim says a claims file "cannot present an assumption or an unproved statement as machine-checked". That is false. I built 15 inputs that should fail and all of them pass, including Lean "proofs" of 1 = 2. Two of the three pilot files already contain rows marked "machine: yes" whose statements rest on a paper proof. As a bookkeeping tool with a correct CI wire, the layer works. The guarantee as worded does not hold.

What I ran: `check_claims.py`, which reports 65 claims, 51 machine-checked and exit 0. `check_claims.py --lean`, which compiled all 6 files with Lean 4.19.0. pytest, 5 passed. The scratch inputs are in /tmp/claude-0/s/755704392552/scratchpad/adv/ (run.py, pred.py, p.lean, q.lean). I changed no repository file.

FINDINGS (most serious first)

1. HIGH. Lean claims fail open. Each of these passes `check_lean` with machine=True, and `lean` compiles each one with exit 0 and no "sorry":
   - (a) An axiom hidden from the comment stripper. The file has `def s := "/-"`, then `axiom bad : False`, then `-- -/`. The regex at check_claims.py:103 deletes the axiom line, and a theorem `one_eq_two : 1 = 2 := bad.elim` passes.
   - (b) An axiom added by the elaborator: `run_cmd ... addDecl (.axiomDecl ...)`. The text "axiomDecl" does not match `\baxiom\b`. `#print axioms` shows the dependency, but nothing in the tool or in CI runs it.
   - (c) `include h` with `h : False`, which proves `1 = 2`.
   - (d) A trivial statement such as `theorem navier_stokes_smooth : True`.
   - (e) Compiler trust that goes undeclared. `decide +native`, a macro that expands to native_decide, and a helper lemma proved by native_decide each pass without `"trust": "compiler"`. The body scan at :111-116 looks only for the literal word native_decide inside the cited theorem's own body.
   The tool could catch (a), (b) and (e) by checking `#print axioms` output for anything beyond propext, Classical.choice and Quot.sound, and for Lean.ofReduceBool. Catching (c) and (d) needs the judge.

2. HIGH. The proof kind is self-declared, so a model output can be passed off as machine-checked:
   - A model log line such as `model U+ 23.4` labelled `proof: symbolic` passes as machine-checked. The repo's own test asserts this case is accepted: tests/test_check_claims.py:42.
   - The same model log line labelled `kind: observation` also passes. Nothing checks that an observation comes from data.
   - Vacuous evidence passes: regex `(?P<v>\d)` with `min: -1e308`, or regex `(?P<v>0)` with `text: "0"`.
   - The "script beside the log" check (:56) accepts an empty .py file.
   Only the judge can catch these. The tool could at least refuse a symbolic proof unless the text is an exact residual.

3. HIGH. This already happens in the pilots:
   - D48.row is an observation with machine=yes. Its evidence is a string literal printed by the derivation's own script (validation/turbmom_d48_round_plane.py:111), not a value read from data or from the scorecard. Its statement adds "so every member of C_f fails it", which is a consequence of the paper-only theorem D48.T.
   - D52.O (machine=yes) ends "the opposite of the lemma", and that lemma (D52.L) is paper-only.
   - D52.O says "0.85-1.13 at y/h 0.2-0.5" for four readings, but its evidence checks one value (LM 100PI at y/h 0.5). The logged HO budget-P value at y/h 0.5 is 0.845 (turbmom_d52_algebra.log:17), below the stated lower edge.

4. HIGH. Predictions fail open (pred.py):
   - The tool never checks that the freeze commit predates the result log. A log committed before the freeze passes.
   - `frozen_contains` can be any substring (I used "a"), with no link to the band.
   - `pass: {min: -1e300}` is accepted as a band.
   - In a shallow clone, check_freeze (:127-128) returns no error and only a note. A bogus all-zero sha and a missing frozen file both pass with exit 0. None of the 5 tests cover this path.

5. MEDIUM. Some kinds are wrong against the sources:
   - D48.T.w3 is filed as "exact, numeric", but it witnesses something D48 §5 calls a "Conjecture (not proved)" (that the infimum over C_f is 1). The D48 judge report forbids claiming that the infimum is 1.
   - D52.E7 and D52.L are filed as `exact`, but D52 §3 says "Only E1 is exact; everything else holds inside the closure". The README defines `exact` as "no modelling". The format has no conditional kind and no link from a statement to the assumptions it depends on.

6. MEDIUM. Load-bearing statements are missing from the files:
   - D48: E4 (the closed form checked with sympy), E5 (the definitions match the scored row), the §10 wake statement and its no-geometry-factor consequence, the d2 comparison, and "thin layer, high Re" in D48.H.
   - D52: E2-E6, the corrected E5 (ν_t diverges at the centre), and §5.4 (A3 is off by about 50%). §5.4 is the entry's headline finding about which assumption broke. The constants a, κ, σ_k, C1 and C2 are not listed as assumed or calibrated.
   - wake_proof: every analytic step of six notes is folded into one paper row (WP.main). The Python checks the notes rely on (validation/turbmom_wake_memory.log and wake_proof/*.log) are absent.

7. MEDIUM. The tally misleads. In "51 of 65 machine-checked", 46 rows are Lean lemmas whose statement reads only "an arithmetic lemma as stated in the file". Against them stand a single paper row for all the analytic content, so the wake_proof row of the index reads 46 Lean to 1 paper. The theorem the notes exist for is not machine-checked; the README itself says "full formal verification of the analytic chain remains open". The plain run also prints "machine-checked" without compiling any Lean.

8. LOW. Smaller tool issues:
   - The `\b` after the theorem name lets the cited name `foo` match `theorem foo'` or `foo.bar`.
   - The body scan ends only at certain keywords, so a following `private theorem` is folded into the cited theorem's body.
   - `inf` is accepted as a value.
   - The CI installs Lean with elan-init.sh fetched from elan's master branch, so the installer itself is not pinned (the toolchain version is).

9. OK: CI wiring. `check_claims.py` runs in `integrity`, which always runs and uses fetch-depth 0. The `lean` job runs `--lean`. The gate needs both and fails on 'failure' or 'cancelled'. A missing `lean`, a compile error or a sorry gives exit 1. The lean job's shallow checkout skips the freeze check there, but integrity covers it.

WHAT IT MAY CLAIM: the tool sorts claims into the kinds their authors declare. It confirms that cited logs, regex matches, bounds and Lean theorem names exist. It compiles the cited Lean files (no sorry). The CI gate fails when the tool or the Lean job fails.

WHAT IT MAY NOT CLAIM:
- that it "mechanically separates" exact from assumed;
- that an assumption or an unproved statement cannot appear as machine-checked;
- that a prediction was blind;
- that "51/65 machine-checked" measures how much of a derivation is proved.

NOT CHECKED: I did not run verify_logs on the D48, D52 or wake scripts. I did not read the wake_proof notes beyond README §1-5. I did not check the Lean statements against the notes.
