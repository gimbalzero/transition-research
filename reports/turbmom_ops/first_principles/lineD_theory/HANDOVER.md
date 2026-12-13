# Line D (theory) hand-over, 2026-12-13 (final; supersedes the 10:52 UTC version)

Branch `claude/fp-d-theory`. Everything here is screen-grade. All three questions are closed; `REPORT.md` is the
summary. Nothing is running.

## State
- Q2 (factor of two): done. LOOPD1 PASS as frozen (`K_o = 1.722`, `I = 1.187`). Independently checked
  (`agent_report_check_Q2_factor_of_two.md`, AGREE). Corrections applied in `Q2_factor_of_two.md`.
- Q3 (prior art): done as far as lawful copies allow. Independently checked (`agent_report_check_Q3_prior_art.md`,
  PASS WITH CORRECTIONS). Corrections appended to `Q3_prior_art_in_full.md`.
- Q1 (replacement rate): final `Q1_replacement_rate.md`, with each statement labelled proved, argued, numbers or
  counter-example.
  - LOOPD2: FAIL as frozen on self-check C1 (21% at `s = 4`; under 0.25% for `s <= 1`). The uninvadable rate is
    `s_E = 0.499` against the diagonal 0.45, inside the frozen 0.05 by 0.001.
  - LOOPD3: FAIL as frozen on K3 and K4 (2.3-2.7% against 2%). The scored criteria all pass. It is not separated from
    LOOP12.
- `NOTES_D.md` has one entry per test with the assumption that broke.

## If continued
1. Check the time resolution of `fp7`'s renewal at large `s`. Do it under a new freeze; do not edit LOOPD2.
2. Before quoting any novelty: read Weinstock (2013), Kassinos (2026) and the extremum closures. Also check, by a
   second reviewer, the derivation in Q3 section 2 that replacement equals a per-direction Rotta relaxation.
3. Test a flow with strong curvature or rotation to separate direction weights.

## Pitfalls
- `fp7`, `fp13` and `fp17` run and exit at import. `fpD2` loads fp7's functions by executing its source up to
  `ok = True`.
- `fpD2` takes about 2 hours on 2 cores; the refined grid dominates. `fpD3` takes about 1.5 hours on 4 cores.
- Do not edit NOTES.md, the fp scripts, or other lines' files. Uniform replacement is moment-equivalent to a
  per-direction Rotta relaxation: do not call it a new mechanism.
