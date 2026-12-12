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


---

# Report 2 (commit e036dbb), 2026-12-12

JUDGE REPORT  mode=AUDIT (infrastructure)  item=claims layer, report 2  commit=e036dbb
VERDICT: NOT UPHELD
The narrowed claim still fails on one point that is the tool's own job. A cited Lean file can fake its "axioms, as Lean itself reports them": I built four inputs that prove 1 = 2 or cite a non-theorem, and all pass `check_lean_compiled`. The rest of the layer now holds as a ledger with form checks, with the limits listed below. The committed pilots use none of these tricks: the six wake_proof .lean files contain only `import Std`, with no `#exit`, `elab`, `run_cmd`, `#guard_msgs` or `debug.` options.

What I ran: `check_claims.py --lean`, which reported 67 rows and 0 failures. pytest on tests/test_check_claims.py: 7 passed. `verify_logs` on turbmom_d52_algebra.py: OK. My adversarial inputs and scripts are in /tmp/claude-0/s/755704392552/scratchpad/adv2/ (t.py, t2.py, t3.py, t4.py, t5.py and the *.lean files). HEAD moved to cd2d4fc while I worked, but none of the audited files changed (I checked with git diff). I edited no repository file.

FINDINGS (most serious first)
1. HIGH, new. `lean_axioms` reads its verdict from whatever the program prints, and the cited file controls what is printed. Each of these passes with no errors (scratchpad adv2):
   - exit.lean: `axiom bad : False`, then `theorem one_eq_two : 1 = 2 := bad.elim`, then `#eval IO.println "'one_eq_two' does not depend on any axioms"`, then `#exit`. The appended `#print axioms` lines are never run. Lean exits 0 with only a warning.
   - guard.lean: the same fake line, with the file ending in `/-- info: 'one_eq_two' depends on axioms: [bad] -/ #guard_msgs in`. This trailer swallows the real report.
   - hijack.lean: `import Lean` plus `elab (priority := high) "#print " "axioms " id:ident : command => logInfo ...`. This redefines the command itself.
   - skip.lean: `run_cmd` adds the theorem `1 = 2 := Eq.refl 1` with `debug.skipKernelTC true`, and `theorem uses : 1 = 2 := one_eq_two` builds on it. Lean truthfully reports no axioms, but the README's "Checked by the Lean kernel" is false for it.
   - decoy.lean: the cited name can be a `def` (X.foo : Nat), or a core theorem (`Nat.add_comm`). In both cases the text check finds `theorem foo` or `theorem add_comm` in a comment or elsewhere in the file. So "each cited Lean theorem compiles" is not established.
   Things that fail closed correctly: a file ending inside an unterminated comment, and a namespace left open (shadowing). In both, the printed name differs from the cited one.
2. MEDIUM, new. The literal-anchor rule can be gamed. The tool counts characters in optional or alternative groups as anchors. `(?:wxyz)?(?P<v>0)` with text "0" passes and matches any 0 in the log. So does `wxyz|(?P<v>0)` (t2.py, I2 and I3). The README promises "at least four literal characters".
3. MEDIUM. Of report 1's finding 4, these are closed: freeze ancestry, shallow-clone fail-closed, missing file and bogus sha (tests cover all of them). Still open (t2.py):
   - A log committed before the freeze and only touched after it passes (P1). That is true to "last changed after", but the dating does not tell when the result was produced, and the README does not say a touch suffices.
   - `frozen_contains` needs any digit, with no link to the band (P2). The README says "including the frozen number".
   - The band {min: -9.9e11} passes (P3).
   - An inverted band (min 2, max 1) forces outcome `fail` (P4).
4. MEDIUM. `coverage: full` accepts any existing file as `judge`. It passes when citing README.md, or report 1 itself, which is NOT UPHELD (t3.py). The index then shows "full".
5. MEDIUM. The pilots are not fully faithful:
   - D48.wake is filed `conditional` under D48.H (the jet hypotheses). D48 §10 calls the identity "exact, no closure" and gives it its own scope (small-deficit wakes).
   - D48's `missing` text omits the §10 Statement (S_round wake = S_plane wake for class C) and the no-geometry-factor Consequence. Report 1 named both.
   - D48.T drops the theorem's qualifier "whose plane-jet and round-jet similarity problems have solutions".
   - D48.E4 rests on uniform ν_t, which is not an assumption row.
   - D52.E2 cites A3 (the link) as its basis, but the source derives it from A3a-c, so the row is circular.
   - D52.O is now correct against log:9 and log:13, and closes report 1's finding 3.
6. LOW to MEDIUM. Other form checks the README states but the tool does not enforce:
   - "`log` is a committed log": an absolute path outside the repository passes (t3.py).
   - `data: ["data/"]` passes, and a model log line can serve as an observation (K).
   - A `symbolic` row whose text is a model number ("23.4") passes (H).
   - With `trust: compiler`, an `implemented_by` stub proves False (impl.lean). The index summary counts it in the "Lean" column.
7. LOW, CI. The wiring is otherwise correct: integrity and lean both use fetch-depth 0, and the gate is unchanged. But `test_lean_axioms_come_from_lean` never runs in CI: tests-turbmom has no Lean installed, and the lean job does not run pytest. Also, tests-turbmom checks out shallow (ci.yml:103), so `test_committed_claims_pass` will fail as soon as any claims file contains a prediction. The elan installer is still not pinned, which the README declares.

STATUS OF REPORT 1
- Finding 1: partly closed. (a), (b) and (e) are now rejected (t4.py); (c) and (d) are left to the judge; new holes in finding 1 above.
- Finding 2: partly closed. Bands are no longer accepted as symbolic, and empty scripts and |bounds| ≥ 1e12 are refused; findings 2 and 6 above remain.
- Finding 3: closed.
- Finding 4: partly closed (finding 3 above).
- Finding 5: partly closed (finding 5 above).
- Finding 6: now declared as `missing`, but D48's list is incomplete.
- Finding 7: closed, except for the index sentence quoted under OVERSTATEMENTS.
- Finding 8: closed, except the elan installer, which is declared.
- Finding 9: still OK, with the caveat in finding 7 above.

OVERSTATEMENTS IN README, INDEX AND CI.MD
- README: "its axioms, as Lean itself reports them"; "Checked by the Lean kernel"; "`log` is a committed log"; "including the frozen number"; "at least four literal characters".
- Index: "The kinds are declared by each file's author and reviewed by the judge". No judge has passed these pilots' kinds.
- reports/turbmom_ops/ci.md: "no axioms beyond the standard three (Lean's own report)". This omits the compiler-trust exception.

WHAT IT MAY CLAIM: it is a ledger of declared kinds. It checks that the cited logs, scripts, regex matches, finite bounds and data paths exist. For honest Lean files with no meta-programming, it reports axiom dependencies through Lean. It enforces freeze-commit ancestry and fails closed on a shallow clone.
WHAT IT MAY NOT CLAIM: that a cited file cannot fake its Lean axiom report; that a cited name is a theorem in that file; that the anchor rule binds the log line; that `full` coverage was confirmed by a judge.

NOT CHECKED: verify_logs on turbmom_d48_round_plane.py. It timed out at 600 s while the machine was loaded by another session's replay. I also did not check the wake_proof Lean statements against the notes.


---

# Report 3 (commit ebc3ca1), 2026-12-12

JUDGE REPORT  mode=AUDIT (infrastructure)  item=claims layer, report 3  commit=ebc3ca1
VERDICT: NOT UPHELD
The README says the Lean check guarantees that "a cited file cannot change what Lean prints about it". That is false. I built a file that proves 1 = 2 and passes `check_lean_text` and `check_lean_compiled` with no errors, and a second file, written only in `import Std` and the plain dialect, that hides its dependence on compiler trust. Both need an author who is deliberately hostile. Against an honest author, the layer now holds as a ledger with form checks.

What I ran:
- `check_claims.py --lean`: 70 rows, 0 failures.
- pytest on tests/test_check_claims.py with Lean on PATH: 14 passed.
- My own inputs, through the tool's functions via h.py, r.py and r2.py in /tmp/claude-0/s/755704392552/scratchpad/adv3/.
I edited no repository file.

FINDINGS (most serious first)
1. HIGH: a proof of 1 = 2 passes (adv3/c.lean). It combines two gaps, neither of which is on the ban list:
   - `import/- -/Lean`: Lean accepts a comment as the separator after `import`, and the scan at check_claims.py:147 requires whitespace there.
   - `by_elab`: `\belab\w*\b` does not match it, because `_` is a word character.
   Inside a `def`, `by_elab` calls `Lean.addDecl` on a theorem `X.raw : 1 = 2 := Eq.refl 1`. It sets the option `"de" ++ "bug"`.skipKernelTC, so the kernel never checks it. The file then declares `theorem one_eq_two : 1 = 2 := raw`. Lean prints it as a theorem that "does not depend on any axioms", and h.py prints PASS []. The same scan gap affects `set_option`: `set_option/- -/pp.all true` passes (adv3/e.lean). A raw-text ban list cannot close this class of hole in principle, because Lean's lexer treats comments as whitespace and accepts «» identifiers.
2. HIGH: the axiom report can be faked without the nonce (adv3/d.lean). The file uses `import Std` only and no banned tokens:
   `theorem big : (10:Nat) < 20 := have _note : String := "'X.big' does not depend on any axioms"; by native_decide`.
   `#print X.big` echoes the string literal inside the segment after the nonce, and the first-match regex at :191 reads it before the real line, `depends on axioms: [Lean.ofReduceBool]`. Without `trust` the file passes. With `trust: "compiler"` it is refused, because the tool believes the fake line. In principle, any check that reads printed output can be spoofed by a cited file whose proof bodies are themselves printed.
3. MEDIUM: the anchor rule can still be gamed. Each of these passes (r.py):
   - `w?x?y?z?(?P<v>0)`, which counts as four literal characters;
   - `(?!wxyz)(?P<v>0)` and `(?<!wxyz)(?P<v>0)`.
   With `text: "0"`, each accepts the 0 of `model U+ 23.0` as a symbolic proof.
4. LOW-MEDIUM: the data path is not a proper subpath of data/. `data/..`, `data/.` and `data/../v` are all accepted by check_claims.py:285 (r2.py). Data paths are also not required to be tracked files.
5. LOW: coverage `full` is too easy to unlock.
   - At :354 the check is a substring test, not a line test, so a sentence that merely mentions the marker unlocks it.
   - Any file under judge/ counts, including judge/scripts/, and the file need not be tracked.
   - A judge report that quotes the marker with a file id would therefore unlock that file. I have avoided writing it here.
6. LOW: frozen bounds are checked as substrings (:242). The bound 1.2 is "found" in "11.25". A band of -9.9e11 is still accepted.

STATUS OF REPORT 2
- Finding 1: partly closed. exit, guard, hijack, skip, impl and decoy are all refused (tests). New holes are findings 1 and 2 above.
- Finding 2: partly closed (finding 3 above).
- Finding 3: closed. The "touch" issue is declared in the README; inverted bands and unlinked frozen text are fixed, except the substring weakness in finding 6 above.
- Finding 4: partly closed (finding 5 above).
- Finding 5: closed. D48.W, D48.U, the D48.T qualifier, the §10 items now listed under `missing`, and D52.A3abc are all in place. Minor: D52.A3abc's wording is the author's gloss, because D52 names A3a-c without spelling them out; and D48.W is a scope, filed as an "assumption".
- Finding 6: mostly closed. Absolute logs, `data/` alone, numeric symbolic text and `implemented_by` are now refused. Finding 4 above remains.
- Finding 7: closed. The lean job runs pytest with Lean installed, and tests-turbmom uses fetch-depth 0. The elan installer is still not pinned, which is declared.

OVERSTATEMENTS
- README: "so that it cannot change what Lean prints about it" (false, findings 1 and 2).
- README: "its axioms, as Lean reports them after a random marker the file cannot know, are only the three standard ones" (false, finding 2).
- README proof table: "Compiled by Lean inside the plain dialect".
- README: "at least four literal characters"; "paths under `data/`"; "carries the line".
- ci.md lean row: "inside a plain dialect, with no `sorry` and no axioms beyond the standard three (compiler trust only where declared)" (false, findings 1 and 2).
- index.md: no overstatement found.

THREAT MODEL: these residual holes belong to the hostile-author class and cannot be closed by a ban list. The README should say:
- the Lean check is a check against honest mistakes by a research session, not a defence against an author who sets out to deceive;
- a cited Lean file still needs a human or judge read for import/comment tricks, meta-programming entry points and string literals that mimic Lean output.

PILOTS: faithful to their declared partial coverage. None of the three uses any of the tricks above; the wake_proof .lean files compile with only `import Std`.

CI: wiring is correct. Integrity and lean both run the checker with fetch-depth 0, and the gate fails on failure or cancellation. The adversarial tests pass vacuously in tests-turbmom, where Lean is absent, but they really run in the lean job.

WHAT IT MAY CLAIM: a ledger of declared kinds; checks on the existence and form of the evidence; correct axiom and trust reports for Lean files that do not set out to deceive; freeze ancestry that fails closed on a shallow clone.
WHAT IT MAY NOT CLAIM: that a cited Lean file cannot alter Lean's report or bypass the kernel; that a regex binds a specific log line; that data paths are confined to data/.

NOT CHECKED: `verify_logs` on the D48 and D52 scripts, which I skipped because the machine is loaded. I did not match the wake_proof Lean statements against the notes. I did not try to make a `def` pass as a theorem through the printed body.
