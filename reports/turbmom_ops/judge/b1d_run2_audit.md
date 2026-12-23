JUDGE REPORT  mode=AUDIT  item=B1D scored run 2 (SST)  commit=0c739f3

**VERDICT: UPHELD WITH LIMITS.** The number is right and the solver does what it says. The rough-wall misses belong to our choice of rough-wall SST, and the published page prints outdated text.

**1. Score: reproduced with my own script.** 18 of 112, headline 11.3%, and 8, 18, 30 rows at w/2, w, 2w. Every row is turbulent, unique and converged. Answers equal records, and the scorer reproduces the tables.

**2. Procedure: as frozen.**
- One SST publish call; 88 parts started and written once; no repeats, failed checks or finer-grid labels. Record hashes, tools and row files match.
- `SHA256SUMS` lists files under `m1/`, so it fails as committed. With paths adjusted, the records, run list, answers and logs match. `start.txt`, lock and pid files are not committed.

**3. SST itself, or ours?** I wrote a separate plane-channel SST solver.

| Flow | Ruling | Evidence |
|---|---|---|
| Smooth channel | SST itself | Mine agrees within 0.03%. The committed SU2 values approach ours: +2.4, +1.3, +0.65% on three grids at Re_τ 2004. Without the limiter U_b⁺ falls 0.3 to 1.0%, so the limiter is not the cause. |
| Supersonic | SST as specified | Mine agrees within 0.06%. Pr_t 0.85 to 1.0 moves C_f by about 1%, against misses of 9 to 41%. |
| Rough walls | **Not SST alone** | See finding 1. |

I did not compare with published SST channel results.

## Findings
1. **[limits] Rough walls.** SST's limiter switches on wrongly near rough walls. From memory, Hellsten's F3 term is the published remedy; our form omits it. Off-row at k_s⁺ 214, U_b⁺ is 15.57 without F3, 13.04 with it, and 12.67 by the fully rough law. At 1705 most of the excess also goes. A few verdicts, probably the two rough-channel rows, could change. The score stands for the frozen form.
2. **[limits] `scores.md` is outdated.** It prints 69 of 108 floor limits and 25 unchecked centres; edition 2 says 67 of 106 and 20. That correction had to stand directly above the tables, and `run2/README.md` lacks it too.
3. **[limits] `scores.md` says S-A and k-omega are "not finished".** They are published.
4. **[minor]** Eight of the 18 passes are Couette-Poiseuille, three of them at 0.85 w or more.

**4. Beside the score:** complete except findings 1 to 3. State them in the README, without republishing.
- **Allowed:** "SST (1994, vorticity production, Wilcox's roughness condition without F3) passes 18 of 112 wall-bounded 1-D rows, not blind; 67 of the 106 non-transitional limits are chosen floors."
- **Not allowed:** "SST fails on rough walls" without naming the form; "SST is right 16% of the time"; any final headline.

**5. Three yardsticks**

| | S-A | k-omega | SST |
|---|---|---|---|
| Passed | 26 | 25 | 18 |
| Median error | 5.8% | 9.0% | 8.3% |
| Without rotation and curvature | 2.4% | 6.4% | 5.5% |

- **May be said:** none passes a rotation or curvature row, 65 rows are passed by none, and 6 by all three. On smooth and open channels k-omega passes 9 of 11, S-A 3, SST 0.
- **May not be said:** an overall ranking. SST passes fewest but has a lower median error than k-omega.

**NOT CHECKED:** source papers, F3's wording included; F3 on scored rows; sink, curved and annulus misses beyond the committed second code.

No scored row was solved, and my worktree is removed.
