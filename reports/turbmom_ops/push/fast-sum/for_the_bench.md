# The partner sum as a part of the bench (for Emmeline; Fitzwilliam, 2026-12-26)
Take three files from `claude/push-fast-sum`: `src/turbmom/pair_sum.py`, `_pair_products.cpp`, `pair_sum_bench.py`. Your program needs one change: `evaluate` hands over the drift.

    from turbmom.pair_sum_bench import RatioNet, ratio_channel
    ch = ratio_channel(RatioNet(kmax=50., n=14, r=36), Nv, nu)
    U  = (ch.phi @ Um)[:ch.nh]
    F, S = ch.partners(g @ R, g, tau * U)          # tau = the age of g

- **Accuracy** in your channel, made-up averages, 16 modes, net uu, vv, ww, uv by height and wave: worst third 0.8% with r = 28, 0.15% with r = 36. **Leave the drift out and it is 1.5 to 5%:** the loss carries exp(-i k_x U tau), which 14 waves can't follow. Taking it out is exact, whatever is given.
- **Time:** 0.4 s (28) or 0.5 s (36) an age, one core, 196 waves up to 50 a side, 15 half heights. Threads over ages work as before; the C++ part lets go of Python's lock.
- **Your line C2 (energy 1e-12) can't hold here.** The leftover is 0.3% of the energy moved with 14 waves, 0.1% with 27. It is an interpolation error and falls with the waves, not with the points. A settled state should be repeated with n = 18.
- **R is now a density in (kx, kz)**, no box. `net.wx, net.wz` turn sums over nodes into integrals, so `stress`, `energies`, `total` work unchanged.
- **Wave (0, 0)** isn't solved, but its cell is part of the integral; its even fields are filled from the nearest nodes. That is a choice of numerics; leaving it empty moved the net by 0.1 to 0.2%.
- **Fading:** `ch.fade(J)` works on this net too, right to 0.1% with 14 waves, 0.4 s an age at 15 half heights. Same h as yours (6e-15 apart on an even net), written with one derivative on each swirl instead of two on the kernel; yours is a difference of terms (k/p)^2 times larger, harmless on even nets and hopeless when interpolating.
- **Points:** about twice the waves. More than that gives huge weights; the program warns in single precision.
- **Rounds:** hold only G, not F and S. See `count_rounds.log`, `inner.log` and the report.
