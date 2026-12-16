# R114 job A2 notes (step kw L2 run helper)

## Dependency: step sa L2, recomputed here
Same command and commit as job A. The `.log` equals job A's line for line: x_r/H 6.1099, 4000 iterations (cap),
final dvel 1.6e-04, dturb 1.5e-03, stop test met: no. The printed iteration history equals job A's at every
printed iteration (0-4000). This run was resumed twice (iterations 1090 and 2767, after container restarts); job A's
ran in a single launch with no resume.

## Why the final-state sha256 differs (1d72ae31... here, a6a32d15... job A)
Short answer: the difference is in the pickle bytes, not in the numbers. The evidence is indirect, because job A's
`step_sa_l2.final.pkl` stays in job A's container (it is gitignored), so the two real files cannot be compared key by
key here.

Probe (`sha_probe.py`, run with `python -I`, output in `sha_probe.out`): the resume-check case A (step level 4, S-A,
Anderson 8, cap 60). The final solver is dumped with `rans2d_ckpt._dump_solver` (the same call that writes
`<cell>.final.pkl`) from three runs: uninterrupted, killed once and resumed, and killed twice and resumed. Every
solver attribute (80 keys; arrays by `np.array_equal`, sparse by indptr/indices/data, others by pickle bytes) is
then compared:
- uninterrupted vs resumed: sha256 differs (59e2dddf / d5055f4e, 1778926 / 1779156 bytes); 0 of 80 keys differ;
- resumed once vs resumed twice: same sha256;
- uninterrupted file, loaded and dumped again: sha256 changes (163b55e0); 0 keys differ.
So `_dump_solver` bytes depend on whether the object has been through one pickle round trip; the reason is the
pickle layout (about 230 bytes), not any numeric array. This matches the pattern seen on the real files: job A never
resumed, this run did.

Consequence: a final-state sha256 identifies a file, not a state. That is enough for its only use, checking that
a local file is the one this container's own run record names; it cannot be used to compare runs across containers.
Comparing states across runs needs arrays (as the resume check does), not file hashes.
