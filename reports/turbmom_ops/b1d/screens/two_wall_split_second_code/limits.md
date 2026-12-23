Limits, written before any solve (Lena).
L1 code A (exact-split Gauss quadrature) vs code B (finite-volume field solver, pointwise ownership): |diff| <= 1e-3 relative (0.1%) on Delta U / U_b at the finest grid.
L2 "unchanged" from version 1 / tie limit: relative change <= 1e-3.
L3 continuity at tau2=0: |DU(+d)-DU(-d)| -> 0 as d->0, and < 1e-3 relative at d=1e-6.
L4 monotonic: no step in DU(tau2) opposite to the trend larger than 1e-10 relative (quadrature noise).
L5 grid sensitivity: doubling the grid, or shifting the split by one node, changes the answer by <= 1e-3 relative.
L6 split position in Couette flow: mid-gap within one cell.
