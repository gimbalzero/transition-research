# S-A-RC on the spanwise-rotating channel, published curves (screen-grade, not a benchmark target)

Source: Figure 3 of M. Alletto's technical note on the Spalart-Allmaras model with rotation and curvature correction,
OpenFOAM Journal, https://journal.openfoam.com/index.php/ofj/article/download/97/96/1719 (PDF page 9). It shows
`U/Um` and `nu_t/nu` for Re = Um H / nu = 5800, Ro = Om H / Um = 0.5 (H the full channel height), from the note's
OpenFOAM implementation (`alletto`; that S-A has no `ft2`) and, reprinted, from Shur, Strelets, Travin & Spalart,
AIAA J. 38(5), 2000 (`shur2000`; primary not read).

Digitised from the raster figure by `digitise.py` (colour trace, linear axes). Reading error about one pixel:
0.005 in `U/Um`, 0.08 in `nu_t/nu`, plus 1 pixel in `y/H`, which matters near the walls. `nan`: curve not separable
there. `y/H = 0` is the unstable wall. Used only by `validation/turbmom_b1d_rc_published.py`; no row uses it.
