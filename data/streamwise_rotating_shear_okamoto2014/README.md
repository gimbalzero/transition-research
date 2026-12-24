# Homogeneous shear with rotation about the stream: stress anisotropy (digitised)

**Use: diagnosis only.** Not a benchmark flow; nothing is fitted to it.

Source: Okamoto, M. (2014). *Numerical investigation for homogeneous turbulent flow with uniform shear under streamwise rotation.* J. Fluid Sci. Technol. 9(3), JFST0028,
doi:10.1299/jfst.2014jfst0028. Free copy at J-STAGE, read 2026-12-22. The PDF is copyrighted and not committed.

Simulation: pseudo-spectral, 256^3 points, initial S k/eps 1.245, initial Taylor Reynolds number 146.5, N = Omega/S from 0 to 16. **Stated uncertainty: none.** Axes: x stream and rotation axis, y gradient, z span.

`stresses.csv`: `quantity, N, St, value` for b11 and b12 (figure 4), N = 0, 4, 16, St 8 to 20. Read from vector markers (`digitize.py`; ranges in `digitize.log`). The markers do not identify N; it is assigned by order, which is visible in the
printed curves. Checked by eye against figure 4 at St 10 and 20: within 0.01.

**What the paper does not give:** slow and rapid pressure-strain apart. Its budgets (figure 6) and spectral budgets (figures 12 to 14, by size of wave vector only) show rotation plus the *whole* pressure-strain. Not digitised.
Findings in words: production, redistribution and dissipation all become small with rotation; energy collects in the streamwise component; rapid distortion theory holds only for a short time.
