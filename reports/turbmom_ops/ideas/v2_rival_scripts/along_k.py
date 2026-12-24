"""Plane shear without rotation (calibration flow) with lives ended by the velocity along the eddy's own wavevector
(../v2_rival.md, section 1). No flow data are read."""
import sys
from renewal import grid, life_along, mean_flow

for res, dt, span in (((24, 32), 0.05, 40), ((40, 48), 0.04, 40), ((24, 32), 0.05, 80)):
    print(f"grid {res}, span {span}:  S T   S k/eps (P = eps)   -rz/k   rr/k   zz/k   tt/k")
    for T in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
        R = life_along(T, *mean_flow(1.0, 0.0, 0.0), *grid([0, 0, 1], *res), span=span, dt=dt)
        print(f"   {T:5.2f} {-1/R[0,2]:8.3f} {-R[0,2]:8.4f} {R[0,0]:.4f} {R[2,2]:.4f} {R[1,1]:.4f}", flush=True)
