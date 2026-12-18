# D81 K2d results (Couette time-step refinement)

Produced by `tools/d81_k2d_run.py` (frozen in reports/turbmom_derivations.md D81 §10.6-§10.6.1, judged
`reports/turbmom_ops/judge/D81_derivation_rev13.md`). Each npz holds one job's result: time-averaged x over the
window, its batch SE, a_v, the z-spectrum, the bad flag and the backend of the process that finished it. Read by
`validation/turbmom_d81_k2d.py`. Own computation with the repository's solver (flow3d_rans); no external data,
no citation needed. Screen-grade (host k-ω constants are chosen; fact 64).
