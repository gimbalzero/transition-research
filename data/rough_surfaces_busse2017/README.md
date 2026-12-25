# Height maps of the graphite and grit-blasted surfaces

Busse, A., Thakkar, M. & Sandham, N. D. (2016), dataset, University of Glasgow, doi:10.5525/gla.researchdata.356, licence CC BY 4.0. Goes with Busse, Thakkar & Sandham (2017), J. Fluid Mech. 810, 196-224.
**Changed by us:** the two csv files (x, y, z) are stored as `x`, `y`, `z[x, y]` in compressed numpy files, z in single precision (change below 1e-8). Nothing else.

- 1000 x 500 points, spacing 0.00525 (graphite) and 0.00563 (grit-blasted), lengths in units of the mean half height. x is along the flow, y across it, z the height; periodic both ways.
- Our mean, S_a, S_q and skewness: graphite 0, 0.0294, 0.0373, 0.280; grit-blasted 0, 0.0275, 0.0358, -0.519. The paper's table 1: 0.029, 0.037, 0.28; 0.027, 0.036, -0.52.
- sha256 of the original csv: graphite 2c1a8b6a38f10ed4dc800bf0394b6b4303ad223402582ef73abff421ffacd856, grit-blasted 0bd5c6f9f0f1c786e36fa26e67da5a3f8c9b76775d3cdbd2d9ef6b13cfe656e4.
- **The deposit also holds velocity profiles of these flows. They were not opened. Whoever works on shapes doesn't open the deposit; use the files here.**
