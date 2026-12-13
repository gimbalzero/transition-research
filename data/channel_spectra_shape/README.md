# Wall-parallel eddy-shape measures from channel DNS spectra (derived table)

Derived from the two-dimensional (streamwise, spanwise) spectra of the plane-channel simulations of Hoyas, S. &
Jiménez, J. (2006), Scaling of the velocity fluctuations in turbulent channels up to Re_τ = 2003, Phys. Fluids 18,
011702 (register key `Hoyas2006`), and del Álamo, J. C., Jiménez, J., Zandonade, P. & Moser, R. D. (2004), Scaling of
the energy spectra of turbulent channels, J. Fluid Mech. 500, 135–144 (Re_τ 547 and 934; register key
`DelAlamo2004`; details from memory, unverified).

Source files: `https://torroja.dmt.upm.es/channels/data/spectra/re{550,950,2000}/2D/Re*.spe.jNN`, downloaded
2026-12-13. The raw binary files (about 0.7 GB) are not committed. Planes used: Re 550 planes 8, 9; Re 950 planes
8, 9, 10; Re 2000 planes 8 to 13.

- `shape_measures.csv`: per plane and per quantity (`uu`, `vv`, `ww`, `uv` cospectrum):
  `a` = spectrum-weighted mean of `kx^2/(kx^2+kz^2)`; `m` = `y` times the median wall-parallel wavenumber;
  the same two with the highest quarter of wavenumbers dropped; the spectrum sum in wall units and the committed
  profile value at that height (`data/channel_dns/*.prof`, interpolated); fractions of the sum on the `kx = 0` and
  `kz = 0` lines; the header count `nacum` (1 for Re 950: the count was lost, values are stored already averaged).
- `shape_distributions.npz`: each quantity's distribution over `ln(kx y)`, `ln(kz y)` on a fixed 48 x 48 grid
  from 1e-3 to 1e3 (modes with `kx = 0` or `kz = 0` excluded), normalised by the full sum.

Conventions: `kx = alp*ix`, `kz = bet*iz` per half-height; each stored mode has weight one (the stored one-quadrant
spectrum sums directly to the profile value: checked within 2% on every window plane); the mean mode is excluded.
Generator: `reports/turbmom_ops/first_principles/fp24_shape_extract.py` (needs the raw files); scoring:
`fp25_shape_score.py` (reads only this directory). Owner sandbox: not benchmark data.
