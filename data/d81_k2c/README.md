# D81 K2c job results (generated)

Output of `tools/d81_k2c_run.py` for the frozen K2c test of derivation D81 (`reports/turbmom_derivations.md`,
§10 to §10.4; judged SOUND WITH LIMITS, `reports/turbmom_ops/judge/D81_derivation_rev11.md`). One `.npz` per job
(12 jobs: Couette and channel; D81 at R2 seeds a and b, R2 at half time step, R1; controls C1 and C0). Each holds
block sums over the window W = [100, 300] (or [100, 500] after an extension) of the walls'-frame and raw mean
profiles, wall stress and v rms, the block counts, the time series at whole time units, the z-spectrum of v, the
final and base profiles, the grid `y`, and the job's result as JSON (`result`). A job that fails a bad-job test (§10.3)
records the reason in `result.bad`.

Source: computed by this repository's solver `src/turbmom/flow3d_rans.py` (no external data; nothing converted).
The decision is made only by `validation/turbmom_d81_k2c.py` once all 12 files are present. All numbers are
screen-grade (the π-only host's constants are chosen, fact 64).
