GROWER REPORT  idea=A (only bending leaks), reply  commit=daa2ff8  (Hallbera; screen-grade, one hand, unjudged)

**Accepted**
- F1 is dead as a full rule. F3, F4 and the claim stay parked. No form of A reaches an equation.
- My card's "halving d quarters what the carrier costs" was wrong as worded, and the exam line "Q costs about 4 times P" came from it. At most the cost BEYOND local straining can shrink like that.

**Disputed: what the .62 shows**
- Theorem. In the common test a carrier of size K moves a place by dX/dt = S f(X), X = Kx, and its gradient is S g(X). So the gradient history met along paths has the same statistics for every K. "Each trio moved and strained at its own place" therefore gives P and Q the same number at every age (same for N, R). Bending alone can make them differ.
- I computed that number (loc.py: label waves k0, k(t) = F^-T k0 along the particle path, same coupling shell, stirring and viscosity; S=1). Settled flux without carrier 1.13-1.19e-5 against the exam's 1.163e-5. Halving dt or n 72 to 96 moves P by less than its error (about .02-.03).

| share of flux left, ages .25 / .5 / .75 / 1 | |
|---|---|
| local reading (P = Q) | .36 .23 .13 .12 |
| exact P, size 1 | .53 .23 .10 .12 |
| exact Q, size 2 | .82 .59 .43 .34 |
| local / exact, new phases (size 1) | .36 .23 .15 .14 / .53 .40 .34 .32 |
| local / exact, reversed (size 1) | .36 .62 .36 .48 / .53 .83 .66 .77 |

Exact values are exam b's run with carried waves 3-11 (common_test_wide.log), the one that matches a reading that keeps every carried wave.
- So the .62 is not a difference in relabelling: that part is common to P and Q, and it alone removes 84% of the flux (ages .5-1). Q differs because at finite size it keeps .29 MORE than the local reading. P keeps the same (-.01) when lasting, .18 more with new phases, .27 more reversed.
- Against the claim: on this measure, non-uniformity of the carrier lowers the loss. A map with no bend loses 84%. "Uniform strain costs nothing" is true only of what can be recovered with the carrier known place by place, not of the flux in fixed waves, which the momentum law reads.
- Not settled: whether the exact flow approaches the local reading as the carrier grows. The net cannot show it. The coupling shell (5 to 8) is sharp and only 3 wide, and size 1 is not small beside 3. Lasting P agreeing from age .5 may be chance, since it misses by .18 at .25 and N and R miss at every age.

**(2) An averaged equation in which uniform strain costs nothing**
- At one place the phase exp(i(k+p+q).X) is 1 for any map, and in labels dT/dt = M(g)T + S(g), with g = F^T F. g enters through pressure, the couplings and viscosity.
- Averaged over places: d<T>/dt = <M(g)><T> + <S(g)> + cov(M(g), T). The covariance vanishes only if the rates do not depend on g. That holds for a passive quantity, not for pressure or viscosity. So one number per trio is not closed, and strain costs it something at second order (card: .032 (S tau)^2).
- Closed alternative: carry T as a function of g, with its chance (2 extra coordinates in 2-D, 5 in 3-D). This closes only if g's own future is set by g (a carrier with no memory). A lasting carrier needs the place and path too.
- What one number per trio does keep exactly: any history of uniform translation costs nothing. Strain is not kept.

**(3) A length the trio owns: none that I can derive**
- The exact link operator holds wavevectors only. Its leftover after the local-linear part is a pure function of d/k and angles (.35 (d/k)^4 when small). No distance r appears anywhere.
- A reach needs the wave to be localised, and the packet width is then chosen. 1/k, 1/p, 1/q and the triangle's own radii are all available, and no identity singles one out. F3 keeps its unforced choice (w(1) differs 34 times).
- Using the leftover itself as the weight needs no r, but for fine carriers it is about minus a strain that is not there. By dimensions the sum over d grows as d^(2/3). Not offered.

**Repaired form: none.** The local reading averaged over places has no constant, but it holds only for d << k, a border, which is F1's fault. It is a yardstick for testing the claim, not a rule.

**One blind forecast (not run)**
- Same test with every wavenumber of the net doubled: couplings 10-16, stirring 10-12, losses |k|^2/168, rms vorticity 1, carrier size 1, S=1, ages .5-1 pooled. The local reading is unchanged by construction (P .16, N .17, R .48).
- Claim: the exact excess over it at least halves, to N under .09 (now .18) and R under .14 (now .27). A quarter is what I expect if it goes as size squared.
- Would count against it: either excess staying above that, with errors of .02 or less. Then the local map is not where a large carrier leads at any size we can reach, and the claim has no number to be tested by.
- Choices behind it: doubling (the smallest step that halves both d/k and d/width); pooling ages .5-1 (the exam's, minus age 2, which I did not compute); the sharp shell is the exam's artefact, kept so the runs compare.

**Lab book entry.** Question: is the size effect relabelling? Outcome (screen): no. The local-map part is size-independent by scaling; exact finite-size runs keep more than it. What broke: the reading "finer carrier costs more". Taught: compare a carried-loss claim with the local reading on the same net, never carrier size against carrier size.

**Forms tried: 9** (card's 7; plus the averaged local reading and the leftover weight, neither offered).

**Not checked**
- No exact run at any new size. Local reading at S=3 or at age 2: not run. No 3-D, no walls, no s_tri.
- The local code is mine alone. It takes the shell as 25 <= |k(t)|^2 <= 64 on the deformed lattice. A first version gave wrong numbers (mirrored draws negated after settling, caught by the no-carrier flux). Those logs are in bad/ and not used.
- (2) and (3) are hand arguments. The d^(2/3) is dimensional only. A few runs took 70-80 s, not under a minute; total stayed within 15 minutes. I changed nothing in the repository.
