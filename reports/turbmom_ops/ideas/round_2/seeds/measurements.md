SEEDER REPORT  source=measurements only  by Dario

Wall units. "Rise" = mean ln(S/S_5186), y+ 10-40. tau = 1-y/Re. No formula of a law was fitted. Arithmetic recomputed a second way (hand interpolation, identities).

=== SEED 1. THE SHALLOW RESERVOIR (geometry, non-local) ===
CORE. The stirring at a given height is supplied partly by the whole body of fluid above it, and what counts is how far from any wall that body typically is, not where the far wall or centreline is. A shallower body supplies less wall-normal stirring at every height near the wall, so the shear must be steeper there.
EVERYDAY PICTURE. A shoreline is stirred by the swell that the sea behind it can build. A shallow or narrow basin builds less swell, and the beach feels it all the way up.
REGULARITY. Typical wall distance of the fluid (rms over the cross-section): channel h/sqrt3 = 0.577h; pipe R/sqrt6 = 0.408R. They are equal when R = 1.414h. (Plain mean distance: h/2 and R/3, equal when R = 1.5h.) Read pipe values off the CHANNEL numbers at Re/1.414, interpolating in ln Re between neighbouring channel points:
 pipe 181 -> channel 128: 0.106 (pipe measured 0.110)
 pipe 361 -> channel 255: 0.040 (0.034)
 pipe 522 -> channel 369: 0.021 (0.016-0.021)
All within 0.006 (scatter 0.017). With 1.5: 0.119, 0.043, 0.024, within 0.009.
Where other matchings fail: equal R=h: pipe 181 vs channel ~182: 0.057 against 0.110. Equal area/perimeter (equal pressure gradient, R=2h): pipe 361 vs channel 181: 0.057 against 0.034.
A second face of it: fraction of fluid above height y is exactly tau in a channel and tau^2 in a pipe. At equal Re, -ln of that fraction is twice as large in the pipe; the rise is 0.110/0.057 = 1.93 times as large at Re 181-184 (not checked elsewhere: no channel point to match).
Holds loosely: the factor is read from three points, two of them small numbers; anything from 1.4 to 1.5 serves.
CARRIED ALONG / GIVEN UP. Given up: that a height near the wall knows only its own stress, shear and distance. Carried: a census of the fluid farther out.
B, A, PIPE/CHANNEL, PLATE. B: small Re = shallow reservoir = shorter l by the same share at y 5-40 (0.34, 0.20, 0.24). Pipe l 4-8% shorter than channel at equal stress: its typical depth at R=181 is 74, the channel's at h=181 is 105. Plate: unbounded fluid above, so no shortage: rise -0.004 (252) fits, -0.018 (359) is just past the scatter and of the other sign. A: l+/y+ passes 0.422 at y 80 and returns to 0.385 at 200: stirring borrowed from farther out, then the height itself becomes part of "farther out".
TO SEE IT. Wall-normal motions at y+ 20 whose strength follows a volume-weighted depth of the fluid above, traceable to it (same vv-carrying events extending or arriving from far out), weaker when the depth is less at unchanged local conditions.
WHERE IT BREAKS. Depth is a property of the container, so two points with identical neighbourhoods differ by something far away. For an unbounded body the number is infinite and says nothing about differences between unbounded flows. The wall stress does not enter it at all.

=== SEED 2. SAME CARGO, FEWER CROSSINGS (the wall-normal carriers) ===
CORE. What changes at low Re is how briskly fluid moves toward and away from the wall; what each such motion delivers per unit of its own speed does not change. -uv falls because the up-down speed falls, and the shear steepens to make up the traffic.
EVERYDAY PICTURE. Ferries across a strait sail with the same load per knot but slower: less arrives, and goods pile up into a steeper contrast between the two shores.
REGULARITY. -ln changes, y+ 10-40:
 channel 186 vs 2004: vv 0.42, half of it 0.21; -uv 0.19
 pipe 181 vs 1000:    vv 0.45, half of it 0.225; -uv 0.21
So -uv/sqrt(vv) changes by +0.02 and +0.015 in ln: unchanged within about the scatter, in two flows, while vv itself drops by a third. vv/uv changes: 2.2 and 2.14 to one.
Cross-check: from shear rise and tau alone I get Delta ln(-uv) = -0.20 (channel 184) and -0.24 (pipe 181, against 5186 not 1000), near the brief's 0.19 and 0.21.
Holds in two flows, one Re each. The rise is not a fixed share of the uv fall: 0.057/0.19 = 0.30 channel, 0.110/0.21 = 0.52 pipe.
CARRIED ALONG / GIVEN UP. Carried: a speed, -uv/sqrt(vv), the streamwise momentum aboard each crossing; it is rarely quoted. Given up: that a lower stress means weaker velocity differences being carried.
B, A, PIPE/CHANNEL, PLATE. B: vv down, cargo same, l shorter, S up. Pipe loses more vv than channel (0.45 vs 0.42) and has the shorter l. Plate: predicts vv at y+ 10-40 at Re 252-359 essentially as at high Re, since its shear does not rise. A: the eddy diffusivity -uv/S (0.79, 3.72, 14.0, 33, 40, 73 at y 10, 20, 40, 80, 100, 200) is the crossing speed times a distance; between y 15 and 30 it goes nearly as y^2 (-uv/S/y^2 = 0.0088, 0.0093, 0.0094), and at 40 has dropped to 0.0088: crossings quicken and lengthen together there, only one of them later.
TO SEE IT. Conditional samples of up- and down-going lumps at y+ 20: at low Re fewer or slower ones, each with the same streamwise excess per unit of wall-normal speed, and the same angle of the (u,v) cloud.
WHERE IT BREAKS. It says which thing falls, not what takes the up-down motion away. Below y+ 10 the brief gives no vv. Far from any wall with no shear the cargo is nil and vv says nothing about transport.

=== SEED 3. THE SPIN CONVEYOR (a through-flux of vorticity) ===
CORE. When the total stress changes with height, mean vorticity is being passed through every layer, from where it is put in (the wall) to where it is cancelled. The motions that carry momentum also have to carry this one-way spin traffic, which uses up part of their mixing reach.
EVERYDAY PICTURE. A crowded corridor in which everyone is also passing buckets from one end to the other: with hands busy, each person stirs the crowd less widely.
REGULARITY. Exact statements. d tau/dy = dS/dy + d(-uv)/dy, viscous plus turbulent flux of mean vorticity. In a channel its size is 1/Re at EVERY height; the wall puts in vorticity at exactly that rate (= pressure gradient). Pipe: put in at the wall at 2/R, of which 1/R is d tau/dr and 1/R is the converging area. Plate without pressure gradient: nothing put in at the wall. Couette: nothing anywhere. A quantity that is the same at y 5 and y 40 matches a shortening that is the same at y 5 and y 40; the local stress deficit y/Re grows 8-fold over that range and does not.
Order of rise at equal Re: pipe > channel > plate ~ 0, as the wall supply 2/Re > 1/Re > 0.
Does not hold as a proportion: shortening x Re = 37 (ch 109), 30 (ch 150), 43 (pipe 181); rise x Re = 15.3, 11.0, 10.5 (ch 109, 150, 184), 19.9, 12.3, 9.4 (pipe 181, 361, 522). At equal wall supply, pipe 361 rises 0.034 against channel 181's 0.057 (ratio 0.60).
CARRIED ALONG / GIVEN UP. Carried: vorticity, seldom counted as a load. Given up: that the pressure gradient's only trace is the stress value at the height. It stays out of the fluctuation equations; it acts through the curvature of the mean velocity, i.e. through the gradient of mean vorticity the eddies sit in.
B, A, PIPE/CHANNEL, PLATE. B as above. A: at tau' = 0 the turbulent and viscous fluxes of vorticity cancel exactly at each height; nothing passes through and the layer shows its free shape. The plate has no supply at the wall and no rise.
TO SEE IT. Wall-normal transport of spanwise vorticity (v w_z minus w w_y) with a steady net part; vortices migrating outward, and momentum-carrying lumps that are shorter in wall-normal reach where that net part is larger.
WHERE IT BREAKS. In Couette flow there is no through-flux at any Re, so it assigns Couette no rise from this cause. Where the stress is zero at the wall the supply may still be nonzero (separation), so the conveyor runs with no wall units to measure it in.

=== SEED 4. THE POWER RATION (energy budget) ===
CORE. Each height near the wall turns mean-flow energy into turbulence in proportion to the total stress passing through it, at a rate per unit stress that does not depend on Re or on channel versus pipe. With less stress, the turbulent stress must give up more than its share, and the shear must climb so the ration is met.
EVERYDAY PICTURE. A water wheel paid by the push on it: its output per unit push is set by the wheel's own build at that depth.
REGULARITY. P = (-uv) S. Take the measured rise as uniform over y 10-40, get -uv = tau - S, compare the mean Delta ln P with mean Delta ln tau (reference 5186):
 flow       ln P     ln tau
 ch 109   -0.267   -0.241
 ch 150   -0.183   -0.166
 ch 184   -0.143   -0.131
 pipe 181 -0.126   -0.134
 pipe 361 -0.062   -0.062
 pipe 522 -0.043   -0.041
Six cases, two flows, deficits from 4% to 24%, largest mismatch 0.027. So S(-uv)/tau at fixed y+ is the same: mean shear times the turbulent share of the stress.
Hand check, ch 184, y 20: S = 0.2234, -uv = 0.668, ln(P/P_ref) = -0.105, ln(tau/tau_ref) = -0.111.
Does not hold, or not known: point by point under the uniform-rise reading, ch 109 has ln P - ln tau = -0.27 at y 10 and +0.08 at y 40; only the mean over 10-40 closes. The brief's rise is a mean, so the profile of this is not measured here. Plate: no stress profile given.
CARRIED ALONG / GIVEN UP. Carried: energy income per unit stress, g(y) = S(-uv)/tau. Given up: that the turbulent stress and the shear are tied by a length set at the height; here their product is tied to the total stress.
B, A, PIPE/CHANNEL, PLATE. B follows directly: tau down, P down equally, -uv down more (0.20 at ch 184), S up (0.057). l = sqrt(-uv)/S then shortens. Pipe and channel share g; at equal Re their tau is equal, so their remaining difference (0.110 vs 0.057) is NOT given by this ration: pipe 181 meets it with a larger rise and a lower -uv, and closure to 0.008 there uses the measured pipe rise. Plate: whatever its stress at 10-40, its production follows it. A: at tau near 1, g = P. y*P = 0.54, 2.46, 3.32, 3.31, 2.80, 2.45, 2.22, 2.22, 2.30, 2.29, 2.47 (y 5...200): the production per octave of height overshoots to 3.3 at y 15-20 and dips to 2.22 at y 60-80, exactly where l+/y+ peaks (l/y is (-uv)^1.5/(yP), and -uv is flat there). The bump in l+/y+ is a lean patch in the ration after a rich one.
TO SEE IT. Production and dissipation events at y+ 20 whose rate, divided by the local total stress, is unchanged while their Reynolds stress and shear separately are not.
WHERE IT BREAKS. g is stated in wall units, which vanish where the wall stress is zero; far from walls a rate per unit stress needs some other clock. P at constant tau is largest at S = tau/2, where small changes of S leave P unchanged, so there the ration does not fix S.

Note on the shared arithmetic (not a seed): with l shortened uniformly by the brief's 0.34, 0.20, 0.24, the identity S + (lS)^2 = tau returns rises 0.139, 0.072, 0.121 (measured 0.140, 0.073, 0.110). Stress loss alone would give -0.133, -0.092, -0.074; the shortening supplies +0.27, +0.16, +0.20.
