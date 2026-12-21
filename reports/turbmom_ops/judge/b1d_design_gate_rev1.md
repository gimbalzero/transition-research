# Judge GATE: B1D 1-D benchmark design, rev1

JUDGE REPORT  mode=GATE  item=B1D rev1 (reports/turbmom_ops/benchmark_1d_design.md)  commit=b83e48b (read from the copy /tmp/claude-0/s/755704392552/scratchpad/b1d1)
VERDICT: NOT FROZEN

**Reason:** rev1 fixes the sealed-draw problem, the SST option and the undeclared order of knowledge. But the rules still leave the stage-two row list and the band widths open to choices by whoever writes `b1d_rows.py`, and one of the scored columns (the mixing-length baseline) is not defined.

## (1) Earlier findings

- **F1, bands: PARTLY resolved. BLOCKING.** The remaining forks:
  - w_i (design:101) covers a stated σ and a stated 95% interval. It does not cover an uncertainty stated with no level ("±x%"). Reading A treats it as σ (×2); reading B uses it as is.
  - w_ii: "independent references" is undefined. Examples: Hoyas-Jiménez against Lozano-Jiménez (same group); Pirozzoli 2021 against the current pipe release ("different runs"); Coleman 2017 codes A/B/C at the same Re.
  - Nothing says whether the "2%" match uses nominal or actual Re_τ.
  - Nothing says whether data sets that match within 2% merge into one row or stay as separate rows.
  - Free-shear floor (design:116): "the cited references for that flow" is undefined. The round-wake 0.27-0.68 range is README prose, not a data file. Nothing says whether the range is per flow or per row: the mixing layer is scored at r = 0, 0.6 and 0.9, and the co-flow growth rate depends on the velocity ratio.
- **F2, rows: PARTLY resolved. BLOCKING.**
  - The thinning rule (design:56-57), "evenly spaced in log(parameter)", is undefined for flows with two parameters:
    - rotating channel: Re_b × Ro, and Ro includes 0, so log(0) appears (`brethouwer2017_table1.dat`);
    - curved channel: 5 R × 5 Re (`curved_channel_dns/`);
    - compressible: M × Re;
    - Couette-Poiseuille: Re × P;
    - Nikuradse: k_s/R × Re;
    - transitional roughness: surface × k_s⁺.
  - No algorithm is given for picking from discrete points: nearest point to each target, tie-break, duplicates.
  - Nothing says whether the two walls count as one quantity (6 rows in total) or two (6 each).
  - Cheng "Re ≤ 6000" takes in the laminar Re 100 and 300 cases and the "incipient" Re 1000 case (cheng2023 README:3).
  - These are neither included nor excluded: `couette_poiseuille` (Coleman 2017; its APG wall has stress ≈ 0, so a fractional band is undefined there), `wall_budget_dns/pipe_pirozzoli2021` and `plane_jet_temporal*`.
  - The Yang G24 points at k_s⁺ 78.75 and 105 sit in both F5 flows, and nothing says which flow gets them.
- **F3, sealed draw: RESOLVED** (5.3).
- **F4, seen marking: RESOLVED as a rule.** See new finding N3.
- **F5, R11: PARTLY resolved. BLOCKING.**
  - The mixing-length column is "in-house only" (design:185) and no R11 exception is recorded for it, unlike the k-ω roughness rows (design:194-195).
  - F7 is scored "in-house, SU2 pending" (design:226), and nothing says whether it enters the headline.
- **F6, SST: RESOLVED.** `V1994m, VORTICITY` matches `tools/su2_tmr_run.py:75`.
- **F7, T2: PARTLY resolved. NON-BLOCKING** (T2 is outside the headline), but it must be fixed before the stage-two gate.
  - The free-shear metric divides by U_ref, and U_ref goes to 0 near η/η_1/2 = 2 for jets.
  - For wakes, nothing says whether U is the defect or the total velocity.
- **F8: RESOLVED** (declared, design:123-125). I could not check git history: the copy has no .git.
- **F9: PARTLY resolved. NON-BLOCKING.** The ω value on transpiration markers is "the model's wall condition". Nothing says whether that is the smooth-wall form or Wilcox's mass-transfer condition.
- **F10: RESOLVED.**
- **F11: RESOLVED** (the 25% flag, declared).
- **F12: PARTLY resolved.** The baseline was added but is not defined (see N1).

## (2) Two-stage freeze

It is acceptable in principle, with a separate GATE on `rows.json`. It does not yet leave the list deterministic: the open choices are the F1 and F2 forks above. The "cal" marking (5.1) is also a judgement made at stage two. That is acceptable only because the stage-two gate reviews it.

## (3) New problems

- **N1. BLOCKING. The mixing-length column is undefined outside smooth wall flows and simple free shear.**
  - No rule is given for rotation or curvature (F3), transpiration (F4), roughness (F5), compressibility (F6), the sink flow (F8) or the wall jet.
  - In l = 0.09δ, δ is undefined.
  - Nothing says whether one constant serves jets, wakes and mixing layers.
- **N2. BLOCKING. Free-stream and inflow turbulence values are not frozen.**
  - The verified TMR setup uses `FREESTREAM_NU_FACTOR= 3.0` (su2_tmr_run.py:73-75), but the design gives no free-stream ν̃, k or ω for any column, in SU2 or in the in-house similarity solvers.
  - The k-ω and SST spreading rates depend on these values, and F7 is scored now.
- **N3. NON-BLOCKING, declare it.** `b1d_seen.py` searches `reports/` (design:163). This design, the inventory and the rubric name every data directory, so every flow is "seen" by construction and the seen/unseen split is empty.
- **N4. NON-BLOCKING.** The bootstrap (design:147) names neither the RNG nor the resampling unit (flows pooled, or nested within families).
- **N5. NON-BLOCKING.** The ΔU⁺ floor is absolute while w_i and w_ii are fractions. The conversion is not stated.

## (4) Verdict

NOT FROZEN. To freeze it, the file must fix F1, F2, F5, N1 and N2.

WHAT IT MAY CLAIM: a band rule, a family weighting, a solver plan and a declared order of knowledge that are close to computable.
WHAT IT MAY NOT CLAIM: that `rows.json` follows from it without choices, or that the mixing-length column is defined.

## Not checked

- `git log` of the design and data: the copy has no .git; `GITLOG_data.txt` has 3 lines.
- The vault contents, including whether the vault's sink-flow K values overlap the public sink-flow K values: the vault is sealed.
- The SU2 source for ROTATION and WALL_ROUGHNESS: I only grepped patch 0002.
- Most data READMEs. I read the ones for the channel, pipe, sink flow, rotating channel, transitional roughness, KKH, Coleman 2017, Cheng and the round wake.
- I ran no scripts.

Files: /tmp/claude-0/s/755704392552/scratchpad/b1d1/reports/turbmom_ops/benchmark_1d_design.md, /tmp/claude-0/s/755704392552/scratchpad/b1d1/reports/turbmom_ops/judge/b1d_design_gate.md
