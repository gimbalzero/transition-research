# Sealed output of the two stationary-shear pilots

**Sealed: not to be opened before a judged plan allows it; pushed only so the record isn't lost.**
This branch isn't to be merged. The files give the mean stresses and the pressure split. As far as I know nobody has opened them; I have not.

Plan: `reports/turbmom_ops/b1d/v2_hst_plan.md`; outcome: `v2_hst_pilots.md` (R = -1 not stationary; R = 0 misses two lines of the plan).
Code: commit d02bb8d0, `tools/hst_dns_run.py`, run 2026-12-23. Committed hashes: `reports/turbmom_ops/b1d/screens/hst_pilot_r0.txt` and `hst_pilot_rm1.txt`, last lines.

| File | What it is | sha256 |
|---|---|---|
| r0.ckpt.npz.sealed.csv | R = 0: every sample, raw terms, S t 0 to 400 | 52e641ea8a50e430c7ba852231ae5fb025903b6a0dea807986267a446c47bcca |
| r0.ckpt.npz.means.sealed.json | R = 0: means from S t 100 | 12567e39eda269666bd344b5cd3fffd14bbe1e64c2866cabdbd5099d232ddd2b |
| rm1.ckpt.npz.sealed.csv | R = -1: every sample | 2eceaf8be681c3b6f06e150d3043c8d38b52f74b3695d444b0a239109f8d6a32 |
| rm1.ckpt.npz.means.sealed.json | R = -1: means from S t 100 | f3837d5d936bfc7cdd5b15278f2e42f71196083ccab43565f80357ff60f32c92 |
| *r0.ckpt.npz, not kept* | R = 0: final field and series, 8 MB | 5c184029b7f1a679814bd83a22ace6ed180fd48da944076ff10f3bcf4abf3fb6 |
| *rm1.ckpt.npz, not kept* | R = -1: the same | 7472ac06ed1b21b0e3fa6757d0c8642908bce811f7d790f5a8d0048f1f0522e2 |

## Making them again
At commit d02bb8d0, packages of `requirements-turbmom.txt` (run here with Python 3.13.18, numpy 2.5.5, scipy 1.18.1):

    python tools/hst_dns_run.py --ckpt r0.ckpt.npz  --grid 160 112 56 --box 3 2 1 --re-z 1000 --R 0  --seed 1 --k-peak 12 --energy 0.05 --discard 100 --t-end 400 --save-minutes 10 --workers 4
    python tools/hst_dns_run.py --ckpt rm1.ckpt.npz --grid 160 112 56 --box 3 2 1 --re-z 1000 --R -1 --seed 2 --k-peak 12 --energy 0.05 --discard 100 --t-end 400 --save-minutes 10 --workers 2

About 3 hours for R = 0 and 1 for R = -1. The runs were made in segments with `--wall-minutes` (pauses at S t 66.6, 122.1, 177.7, 270.9, 399.6 and at 102.8, 339.5) and R = 0 on 2, 3 and then 4 workers.
A pause was checked to be bit-identical on short runs, at R = 0 by the judge's reading. That the number of workers changes nothing was not tested. On another processor or library version the last digits, and later the whole record, will differ: then only the statistics can be compared, not the hashes.
