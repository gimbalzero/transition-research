# Line D (theory) hand-over, 2026-12-13 10:52 UTC

Branch `claude/fp-d-theory`. Everything here is screen-grade. Read the task in the launch prompt (three questions:
Q1 where the replacement rate comes from, Q2 the factor of two, Q3 prior art in full), then this file.

## Done and committed
- **Q2: finished.** `Q2_factor_of_two.md`. LOOPD1 (`LOOPD1_FREEZE.md`, `fpD1_lra_factor.py/.log`): **PASS as frozen**.
  The LRA response equation has a factor 2 not printed in eqs. (21), (23) of Yoshida et al. (2003): with it
  `K_o = 1.722` (published 1.72), without it 1.367. `I = 1.187`. Confirmed by the kernel of Gotoh & Kaneda (2023)
  (`fpD1b_kernel_check.py/.log`, `agent_report_lra_factor_sources.md`). Kaneda 1981/1986 not obtained.
- **Q3: finished** except what cannot be read. `Q3_prior_art_in_full.md` plus two verbatim reading reports
  (`agent_report_prior_art_*.md`). Weinstock (2013) has no lawful open copy and is not in the owner's Drive.
  Ratings are proposals only (the prior-art agent assigns ratings). Rows added to `reports/turbmom_ops/papers.md`.
- Freezes for Q1: `LOOPD2_FREEZE.md` (invasion test of maximum growth), `LOOPD3_FREEZE.md` (LRA-derived direction
  factor on straight shear and the S-bend). Both pushed (c764efd) before their scripts ran.

## Running when this was written (logs in the directory are PARTIAL until they end with a verdict line)
- `fpD2_invasion.py` -> `fpD2_invasion.log` (empty so far; prints only at the end; about 1.5 to 2 hours on 2 cores;
  the invader grid of 396 values per resident is the cost). Rerun: `OMP_NUM_THREADS=1 ../../../../.venv/bin/python
  fpD2_invasion.py > fpD2_invasion.log 2>&1`. Ends with `STATEMENT T: PASS/FAIL`.
- `fpD3_factor.py` -> `fpD3_factor.log` and `fpD3_table.json` (about 30 minutes on 4 cores). Partial log so far:
  maximum-growth rate with the LRA weight `s_D = 0.45` (0.46 with the `1 - mu^2` weight), straight-shear state
  nearly the same as LOOP4's; **self-check K3 FAILED (2.3% against the frozen 2%)**, so the frozen verdict of LOOPD3
  will be FAIL whatever the S-bend numbers are. Cause to confirm: K3 was run at 12 x 24 directions, which LOOP11's
  convergence note already put at about 2%. Report the S-bend errors as numbers, not as a pass.
- If the container was replaced, both runs are lost: rerun them as above, do not edit the freezes.

## Left to do
1. `Q1_replacement_rate.md` and `REPORT.md` exist as INTERIM versions; update both with the LOOPD2 and LOOPD3 outcomes. Material:
   - (a) fixed hazard -> rank-one renewal, Malthusian root dominates (LOOPD2 step 1). In the inviscid lumped model
     `lambda = 2(-uv/q^2)` exactly, so maximum growth = maximum shear-stress fraction, and the 0.114 / 0.127 "ceiling"
     noted in NOTES is this maximum: no rule for `s` can exceed it. Interior maximum exists when the linear flow has
     no exponential growth (`lambda -> 0` at both ends of `s`); with destabilising curvature the maximum is at
     `s -> 0` (LOOP6). Selection by competition needs conserved classes and time `100/|lambda''|` (of order 150/S from
     the LOOP2 table: lambda 0.2277, 0.2279, 0.2263 at s 0.30, 0.32, 0.40); the data have total shear 10 to 30. So
     maximum growth is not reached by competition in any data set. For the coupling form the long-time state is the
     uninvadable rate, not the diagonal maximum (LOOPD2 tests whether they coincide).
   - LOOP13's "sigma/S = 0.45 emerged": sigma/S at the peak scales as 1/I, and the 0.32 that matched LOOP2 used the
     wrong `I`; the scored model is the uniform form, whose maximum-growth value is 0.32, not 0.45. Treat as coincidence.
   - (b) `3 n.R.n/q^2`: the contraction `k.Q(q).k` is in the LRA and in the exact Gaussian short-time curvature, but
     with weight `|P(k)p|^2/p^2` (no sweeping) and as a tensor on polarisation; DIA gives sweeping `k (n.R.n)^(1/2)`;
     EDQNM is isotropic. So the factor is the LRA factor with the geometric weight dropped: partly supported, not derived.
2. `NOTES_D.md`: one entry per LOOPD test with verdict, numbers and the assumption that broke.
3. `REPORT.md` (at most 80 lines), then commit and push.

## Pitfalls
- `fp7`, `fp13`, `fp17` run and exit at import; `fpD2` loads fp7's functions by executing its source up to `ok = True`.
- The quotation "too small by a factor of 2" in Gotoh & Kaneda (2023) is about Kaneda's 1987 2-D paper, not the 2003 one.
- Do not edit NOTES.md, the fp scripts or other lines' files. Uniform replacement is moment-equivalent to a
  per-direction Rotta relaxation: do not call replacement a new mechanism (Q3 section 2).
