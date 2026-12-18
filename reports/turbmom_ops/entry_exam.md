# Standing entry exam: measured targets for a new foundation

Script and log: `validation/turbmom_entry_exam_targets.py`, `.log`, `.json`. They read committed DNS data only and
replay with `tools/verify_logs.py`. Every number here is a **reading of DNS data**. None is a model result. The targets
screen ideas only. A foundation that meets them has passed a screen, and that **never counts as evidence for a law**.
The tolerances are **proposals for the coordinator**, taken from the spread across cases. They are not adopted rules.

## What a new foundation must return before it gets a session

Since 2026-12-16 this applies to foundations that claim to predict the stresses. A foundation that predicts only the
mean flow and the shear stress enters through the test ladder ([lines.md](lines.md)) and may claim nothing about the
normal stresses.

On paper or from a cheap script, with no held-out data: its prediction for each row below, and the assumptions it used
to get it. This sits beside the entry exam in `lines.md` (channel and pipe mean profile and friction), which is unchanged.

The screen and the entry exam may be answered with the in-house solvers or on paper. From the claim lane on, a
foundation is written as one tensor closure and run in SU2 in 1-D, 2-D and 3-D, with a multi-D run of a flow that is
1-D on average reproducing the 1-D answer (owner decisions 2026-12-18; requirement R11).

Notation: u is streamwise, v is the direction of the mean gradient, k = (uu + vv + ww)/2, N = uu - vv, S = dU/dy,
P = -uv S. delta is the channel half-height, the Couette half-gap, the pipe radius or the boundary-layer delta99.

### E1: Couette over channel at the same local state

The test uses pairs of points (one in the channel, one in Couette flow) where Sk/eps agrees within 5% and P/eps within
0.05. Both points lie in y+ >= 30 and 0.1 <= y/delta <= 0.95. The channel cases are Lee-Moser 1000 and 5200. The
Couette cases are Lee-Moser 500 (both boxes) and Hoyas-Oberlack 2000. That gives six combinations. Each combination
gives a median over its pairs. The target is the median of the six, with their range.

| Ratio Couette/channel | Target | Range of the 6 combinations | Proposed tolerance |
|---|---|---|---|
| N/k | **1.84** | 1.52 to 1.92 | 1.45 to 2.02 (range widened by 5%) |
| vv/k | **0.62** | 0.59 to 0.74 | 0.56 to 0.77 |
| -uv/k (identity, see caution) | 0.96 | 0.91 to 0.99 | not a test |

Most of the spread comes from the Couette case. Hoyas-Oberlack 2000 gives 1.52 and 0.73. Lee-Moser 500 gives 1.84 to
1.92 and 0.59 to 0.62. The matched pairs sit at different heights: channel y/delta 0.1 to 0.75, Couette 0.52 to 0.95,
which is the Couette core. Thinning to every second point changes no median by more than 0.2%.

**Caution.** Matching on both Sk/eps and P/eps fixes -uv/k, because -uv/k = (P/eps)/(Sk/eps). Agreement in -uv/k at
matched pairs is therefore an identity, not a prediction. The content of E1 is in N/k and vv/k. A local closure that
maps (Sk/eps, P/eps) to the stress anisotropy predicts a ratio of 1 for both, which the data contradict.

### E2 and E3: four ratios per flow

E2 uses band L: y+ >= 30 and 0.1 <= y/delta <= 0.3. Each case gives the median over the band, and each flow the median
over its cases, with the range across cases. The values below are for Re_tau >= 900 (all-case values are in the log).
The stress ratios use every committed DNS stress profile. P/eps uses only cases that have a published DNS dissipation.
E3 uses the homogeneous shear flow of Rogers and Moin 1987 (AGARD HOM23, runs C128U/W/X, St >= 8) and the Rogers and
Moser 1994 mixing layer at |xi| <= 1.

| Flow (cases) | -uv/k | vv/(-uv) | N/(-uv) | P/eps |
|---|---|---|---|---|
| Channel (5; P/eps 4) | 0.249 [0.235, 0.271] | 1.38 [1.36, 1.42] | 3.29 [2.72, 3.81] | 1.02 [1.02, 1.04] |
| Couette (3; P/eps 1) | 0.181 [0.181, 0.183] | 1.29 [1.29, 1.33] | 5.92 [5.89, 5.99] | 1.12 (Hoyas-Oberlack 2000 only) |
| Pipe (5; P/eps 1) | 0.244 [0.230, 0.267] | 1.44 [1.41, 1.50] | 3.39 [2.69, 3.64] | 0.98 (El Khoury 1000 only) |
| ZPG boundary layer (7) | 0.269 [0.259, 0.275] | 1.45 [1.44, 1.47] | 2.44 [2.33, 2.72] | 1.01 [0.98, 1.02] |
| Homogeneous shear (3 runs) | 0.321 [0.302, 0.323] | 1.01 [0.84, 1.08] | 2.30 [2.23, 3.21] | 1.80 [1.78, 1.86] |
| Mixing layer, centre | unavailable | unavailable | unavailable | unavailable |

For the mixing layer, the committed data hold only the normal stresses of fig. 14, digitised to about +-0.0007. They
contain no uv and no dissipation, so none of the four ratios can be formed. The available readings are N/k 0.19 to
0.24 and vv/k 0.56 to 0.60 (TBL and FTBL). The GTBL case is not self-similar and is flagged, and Bell and Mehta is an
experiment. Homogeneous shear also gives Sk/eps 5.6 [5.5, 6.1].

**Proposed tolerance (E2, E3).** A predicted value passes if it lies within the range across cases, widened by 5% of
the flow median. Where a flow has one case, use +-5% of that case, or +-10% for Hoyas-Oberlack 2000, whose eps is good
to about +-5%. For the mixing layer, N/k and vv/k must each be within +-0.05. Getting each row inside its band matters
less than getting the differences between flows right. Couette has -uv/k about 27% below channel and N/(-uv) about 1.8
times channel. Homogeneous shear has P/eps about 1.8 where the wall flows have about 1. A foundation that gets the flow
ordering wrong fails, even if each value falls inside a generous band.

## Data caveats

- Pirozzoli Couette (2014) and Pirozzoli pipe (2021) have dissipation only as a digitised reconstruction. They enter
  the stress ratios only and are kept out of P/eps and E1. Lozano-Jimenez channel 4200 and Hoyas-Oberlack Couette 1000
  have no committed dissipation.
- For Hoyas-Oberlack 2000, eps is minus half the sum of the 2024 component dissipations. It is placed by y/h, because
  the uu file's y+ column is wrong (`hoyas2000_budget_audit.md`), and is good to about +-5%.
- For Sillero, the mean and budget files use slightly different averaging windows, and eps is interpolated in y/delta99.
- The Xiao periodic-hill "dissipation" column is never used.
- Low-Re cases (Re_tau below about 400) move N/(-uv) and vv/(-uv) a lot (El Khoury pipe 180 gives N/(-uv) 4.57). Use
  the Re_tau >= 900 rows as targets.
- The resolution check thins the source points to every second one. That changes all E1 and E2 medians by at most 2.5%,
  with 2.5% only for the lowest-Re case. Homogeneous shear has only 4 to 11 saved times and changes by up to 6%. The
  check tests sampling and interpolation, not DNS convergence.

Sources (register keys in `papers.md`): Lee2015, LeeMoser2018Couette, Hoyas2006, Hoyas2008, Lozano-Duran2014, Hoyas2024, Pirozzoli2014,
Pirozzoli2021, ElKhoury2013, Sillero2013, Schlatter2010, RogersMoin1987, Rogers1994.
