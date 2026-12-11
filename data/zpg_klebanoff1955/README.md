# Klebanoff zero-pressure-gradient intermittency

P. S. Klebanoff (1955), *Characteristics of Turbulence in a Boundary Layer
with Zero Pressure Gradient*, NACA Report 1247, printed pp. 12–13,
figure 18. [NASA Technical Reports Server](https://ntrs.nasa.gov/citations/19930092249).
The generator uses the published fit coefficient and midpoint directly.

`gamma` is the fraction of time the hot-wire measurement point is in
turbulent flow. `y_over_delta` uses the boundary-layer thickness δ
as plotted by Klebanoff. The report plots estimates from velocity and
vorticity traces and from velocity flatness. It reports that the flatness
method agrees with the film estimates up to about y/δ = 0.9.

`gamma.csv` samples the published curve γ = ½ erfc[5(y/δ − 0.78)]
from y/δ = 0 to 1.20 at intervals of 0.01. These are fit values. The
curve gives γ = 0.5 at y/δ = 0.78 and an interface-position standard
deviation δ/(5√2) ≈ 0.14δ, matching the report's rounded value.
The event is turbulent occupancy at a point in an already turbulent
boundary layer. Use the curve as a reference for the outer interface
of this ZPG experiment, with the source thickness convention retained.

Regenerate with `python -I data/zpg_klebanoff1955/make_profiles.py`.
