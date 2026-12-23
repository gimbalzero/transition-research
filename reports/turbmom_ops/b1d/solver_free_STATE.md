# B1D free-shear solver verification: state (branch claude/b1d-solver-free)

`b1d_free.py` is final (sha256 `f6d1676b...`); every log names it in line 1. Do not edit it.

Verification page: `solver_verification_free.md`. Full replays done 2026-12-23 (section 12): all identical except the
round-wake sweep, whose log was remade (statuses unchanged).

Not done: the remade sweep log has not been replayed by one plain command (hours); no replay of the final logs on the
other processor type; `tools/b1d_free_signs.py` has not been run on a row.
