JUDGE REPORT  mode=AUDIT  item=V2 pipe operator  commit=d25ef3a
VERDICT: UPHELD WITH LIMITS. The operator is correct; its resolution rule is too loose.

**1. The author's account is right, and I made an error**
- *My error:* in the S-V2-3 report I swapped two columns. 0.095 against 0.107, and the wrong sign, belong to **u_theta u_z**. For u_r u_theta, which G2 uses, it was 0.055 against 0.062. The S-V2-3 page repeats my wrong numbers.
- *Two causes, confirmed.* With the old test's forcing (K_e R = 16) the spectral operator gives u_r u_theta 0.0603. So about 0.005 (4% of u_r u_z) was grid error and 0.001 (1%) is real.
- Refining the finite-volume grid moves it toward the spectral values: -0.0036, -0.0024 against -0.0018 at K R = 16.
- *"As the square"* is approximate for u_r u_theta: it falls about threefold per halving of eddy size, not fourfold.
- *G2:* my finding stands for the old solver (4% is above the N = 0.25 shift, near the N = 0.5 one). It does **not** carry over to this operator when resolved. A new G2 still needs a stated margin.

**2. My own checks** (separately written operator, different functions)

| Check | Result |
|---|---|
| Eigenvalues, both shears + rotation, nu 0.3 | agree to 2e-13 |
| Six stresses of single forced modes, both shears | within 1e-7 |
| The same with T(r) and g(r) varying | within 1e-5 |
| Critical Re, fast rotation | 82.92 (theirs 82.93; published 82.9, which I know from memory only) |

- *The 1% claim* holds when resolved. At K R = 32, 120 functions give u_theta u_z -0.0014, near the predicted -0.0011; the page's 90 gave -0.0001.
- **limits.** "About 40 functions for wavenumbers to 32/R" is too few: the page's own K R = 16 rows change by 0.0023 from 40 to 60.
- **minor.** The finite-volume rows are not in a committed output.

**3. Use**
- *May be used* for linear, forced pipe calculations at moderate wavenumber, including T(r) and g(r), with resolution doubled each time.
- *Second code:* my check covers single modes, but it is not committed. A committed one is still owed before any result rests on this tool.
- *Also owed:* near-wall, high-Reynolds-number resolution with real profiles. T(r) is no longer an open algebra question.
- It does not reopen S-V2-3.

**NOT CHECKED:** the wave check (not replayed), Pedley and Mackrodt, any pipe data. Worktree removed.
