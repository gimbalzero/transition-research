# Plane channel at Re_tau 179: pressure-strain split into rapid, slow and wall-echo parts (digitised)

**Use: diagnosis only.** No model is fitted to it or scored on it.

Source: Gerolymos, G. A., Senechal, D. & Vallet, I. (2013). *Wall effects on pressure fluctuations in turbulent channel flow.* J. Fluid Mech. 720. Free copy: arXiv 1101.1876, figure 12 (page 24), read 2026-12-22.
The PDF is copyrighted and not committed.

Simulation: compressible code at centre-line Mach number 0.34, 193 x 129 x 169 points, Re_tau 179. **No uncertainty is stated for these curves.**

`pressure_strain.csv`: y+ and, for components 11 (stream), 12, 22 (wall-normal), 33 (span), in wall units: `total`, `rapid`, `rapid_wall`, `slow`, `slow_wall`, `stokes`. "Wall" is the wall-echo part. A positive 12 value opposes the (negative) uv.

Read once, from the vector curves (`digitize.py`), which pass through the simulation's own grid points; so in place of a second reading there are three checks (`digitize.log`), at y+ 30 to 125:
- each of the six terms sums to zero over 11, 22, 33 within 0.00005;
- the five parts sum to the total within 0.0011 (11, 22, 33) and 0.0025 (12, about 5% of it, at the inner end; near zero by y+ 50). The cause of the 12 gap is not known;
- the total is 6 to 9% below the Re_tau 186 simulation in `data/channel_dns` (median).
