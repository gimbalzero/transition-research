# Judge GATE: B1D row list and amendment 1

JUDGE REPORT  mode=GATE  item=B1D rows.json + design §17 (amendment 1)  commit=0d26c77 (branch claude/b1d-rows)
VERDICT: NOT FROZEN

**Reason.** The row values, bands and thinning are correct and reproduce. Four things stop the freeze:
- rows.json breaks a frozen rule (§4.1 flag).
- The calibration marking claims "no" where the papers were never read.
- A1.1 does not define the grids it scores on.
- A1.3's headline label contradicts §4.3 once the smokes' results are taken into account.

**What I ran.**
- I copied the read-only tree into my scratchpad. It is byte-identical to `git show 0d26c77` for the design, rows.json, seen.json, the tools, STATE, smokes.md and the log.
- `python -I tools/b1d_rows.py --check`: reproduced.
- `verify_logs.py --jobs 2 validation/turbmom_b1d_rows.py`: OK.
- `b1d_seen.py`, using a temporary index read from 0d26c77: seen.json reproduced byte for byte.
- `git diff ec59270 0d26c77 -- design`: empty. Amendment 1 (ec59270) comes before the rows (56d0a18) and the smokes (0d26c77). No model run on a B1D row came before it.

**FINDINGS** (most serious first)

1. **The non-discriminating flag is wrong** (`tools/b1d_rows.py:962`). The code tests `w > 0.25*centre`, but w is a fraction. As a result, 53 rows are flagged: all the C_f and λ rows, both injection rows and all compressible rows. No row actually has w > 25% (I recomputed this). The log repeats the error (`turbmom_b1d_rows.log:285`). rows.json therefore does not follow §4.1.

2. **The calibration marking is not honest** (`b1d_rows.py:930-934`).
   - S-A is marked "not read", which is correct.
   - For k-ω, the wall flows behind β*, β0, κ and α are marked "no" with the comment "earlier papers not read". That makes "not read" a negative claim.
   - SST: Menter 1994 was not obtained, yet every row is marked "no", based on the 1992 TM.
     - The SST roughness option is `WILCOX1998` (design:249), the same kind of S_R condition that the helper's own Wilcox reading says was "chosen to match Nikuradse".
     - The Nikuradse rows are nevertheless "no" for SST, and for S-A's Boeing extension they are "not read".
   - These labels should read "not read" or "not named in the source read". As they stand, the §4.3 calibration/unseen split would overstate how many rows are unseen.

3. **A1.1 does not discharge referee R1** (design:452-460). G1, G2 and "the same factor" are never defined (cell counts, wall spacing, refinement ratio). Further gaps:
   - "min(2%, w/2) in the row's own units" is ambiguous for the absolute ΔU⁺ bands.
   - No extraction rule is given for F8 (which station of the converging channel) or for F6's mass-flow loop tolerance.
   - The in-house k-ω roughness rows (design:250, 300) have no rule for which value is scored.

4. **A1.3's label conflicts with §4.3** (design:193-194, 468). `smokes.md` blocks F3 (rotating channel) and F4. Under §4.3 both families then leave the headline, so the fixed label "(F1-F4, F6, F8)" would be false. The smokes cover neither F3's rotating pipe and curved channel nor F8.

5. **Reading 1 (Couette Re509).** Taking LM2018 as primary is the literal reading of §4.1, but it opens a fork the rules do not close:
   - LM2018 has two runs within 2%. The helper uses the nearest, 020PI (C_f 0.0050528).
   - The 100π box run (Re_τ 501.37, the paper's main case) gives 0.0050274.
   - The difference is 0.56% of the centre, more than half the 1% band.

6. **Readings that are choices the rules do not make.**
   - **Reading 2.** The Corenflos pure-Poiseuille case (Uw = 0) makes two identical rows (160.38) of a symmetric plain channel; the analogy with step 1 points the other way.
   - **Reading 3.** Keeping typcou5 contradicts step 2's "first in file order", which would keep typcou4. This affects T2 only.
   - **Reading 9.** Our own digitisation error is not "the primary reference's stated uncertainty". It changes w on 4 rows: H goes from 1% to 1.29-1.39%, and Re_θ at K = 2.75e-6 from 3% to 4%.
   - **Reading 8, generalised.** w_i = 0 on 106 of 110 rows means the primary papers were not checked (§8 requires every band source to be read). This is "not looked up", not "none stated". It matters most for the Corenflos experiment, where 1% on u_τ is a very tight band for hot-wire data. I have not verified any paper's stated uncertainty.
   - Readings 4, 6, 7, 10 and 12 follow the rules. Reading 11 makes no difference: no b1d judge file names `channel_injection_suction`.

7. **Reading 5 (annulus) is a limit.** Two independent DNS agree to only 2.4% at a parameter 2.2% apart, against a 1% floor. The R_b/2 conversion used for matching is the helper's own.

8. **Smokes.**
   - (b) and (c) follow from their logs.
   - (a)'s verdict is physically supported (U_b 6.626 against the exact 3.333; wall u = ±1). But the criterion written beforehand, "drag independent of x0", is passed (6.62625 against 6.62671). The verdict therefore rests on a check added after the fact, which is not declared.
   - The smokes ran before the row-list gate, against §9's order. Smoke (c) ran S-A and SST on a transpiration slab; the numbers are unused, but this deviation is not recorded either.

9. **Minor.** rows.json carries no per-row "seen" field, which §8 requires.

**Spot-checks** (centre and band against the data files; all match):
- rotating channel (Brethouwer Table I)
- KKH headers
- compressible CH15A, CH3, P15A
- rotating pipe, column 12
- annulus (Orlandi)
- injection C_f (recomputed: 0.006292 and 0.012693)
- CPQS C3000a (Re_τ 281.38)
- sink flow targets

All the §16 hand lists are reproduced.

**Amendment 1 itself.**
- A1.2 is sound: Re_τ ∝ C_f^½ at fixed input Re for every Re_τ row, and it was set before any model run. Choosing to tighten Re_τ rather than loosen U_b⁺ was made knowing the v7 outcomes; that is a declared limit.
- A1.1 and A1.3 are not sound as written (findings 3 and 4).

**WHAT THE RESULT MAY CLAIM.** 110 deterministic, reproducible rows whose centres and floors follow §3-4, with the exceptions above.

**WHAT IT MAY NOT CLAIM.**
- Blindness.
- Bands from measured spread: 106 of 110 are chosen floors.
- Any calibration/unseen split for k-ω or SST.
- A headline family set.
- A scored-run definition.

**Must fix before launch:**
1. The flag.
2. The calibration labels.
3. The G1, G2 and G3 definitions and the extraction rules.
4. The headline label, tied to §4.3.
5. A decision on forks 5, 2, 3 and 9.
6. Recording the order deviation and smoke (a)'s change of criterion.

**NOT CHECKED**
- The defining papers (Wilcox 2008, McKeon 2004, Corenflos 1993) for calibration and stated uncertainties: not in the repository.
- The T2 window points, row by row.
- The vault overlap, beyond the referee's check.
- `su2_smokes.py` was not re-run: it needs SU2.

**Files**
- /tmp/claude-0/s/755704392552/scratchpad/b1drows/tools/b1d_rows.py
- /tmp/claude-0/s/755704392552/scratchpad/b1drows/reports/turbmom_ops/benchmark_1d_design.md
- /tmp/claude-0/s/755704392552/scratchpad/b1drows/reports/turbmom_ops/b1d/rows.json
- /tmp/claude-0/s/755704392552/scratchpad/b1drows/reports/turbmom_ops/b1d/smokes/smoke_a.log
