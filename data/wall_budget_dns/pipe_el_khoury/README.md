# El Khoury et al. pipe DNS dissipation

G. K. El Khoury, P. Schlatter, A. Noorani, P. F. Fischer,
G. Brethouwer and A. V. Johansson (2013), *Direct numerical simulation
of turbulent pipe flow at moderately high Reynolds numbers*, Flow,
Turbulence and Combustion 91, 475–495. [DOI](https://doi.org/10.1007/s10494-013-9482-8).

Source tables are the published KTH pipe profiles preserved in the
[BYUignite ODT mirror](https://github.com/BYUignite/ODT/tree/d29083a974db146e434c0b667b7e6d66c917a8b1/post/pipeFlow/DNS_raw).
Its README identifies `ftp://ftp.mech.kth.se/pub/pschlatt/DATA/PIPE/` as
the origin. Each `Re_1.dat` and diagonal `RR`, `TT`, `ZZ` budget table
identifies the paper, case bulk Reynolds number and wall scaling in
its original header. The mean and budget grids match exactly in
both y/R and y⁺ at each of the four Reynolds numbers.

The committed tables retain the source RMS components, Reynolds
shear, radial mean derivative and three signed dissipations. Reverse
the file ordering so y is increasing from the wall. Since r points
outward from the axis, positive `uzur+` is the wall-coordinate
momentum flux −uv⁺, and dU⁺/dy⁺ is minus `dUzdr+`. The positive k
dissipation is −(D_RR⁺ + D_TT⁺ + D_ZZ⁺)/2. The mean stress and shear
sum follows the linear pipe total-stress profile.

Download `{180,360,550,1000}_Re_1.dat` and each matching diagonal
`{180,360,550,1000}_{RR,TT,ZZ}_Budget.dat` into
`data/sources/el_khoury2013/`. Run
`python -I data/wall_budget_dns/pipe_el_khoury/make_profiles.py data/sources/el_khoury2013`.
