# Is the "shortfall" in shear stress a Reynolds-number effect of the target? Frozen before reading the data rows (owner sandbox, 2026-12-13)

Screen-grade. Not a law, not a result, not scoreboard evidence.

## Why

Four inviscid forms give `-uv/q2` between 0.114 and 0.127 against 0.156 in the Rogers & Moin DNS, which is at low
Reynolds number. Adding viscosity (LOOP5) moved the model towards the DNS. The curved-flow files (already seen)
start from straight shear in a wind tunnel at higher Reynolds number and show `-uv/q2` of 0.135 and 0.143 there.
So the inviscid model may be closer to high-Reynolds-number shear flow than to the DNS. That reading was made
after seeing those two rows, so it needs a test on rows not yet seen.

## Test

Target: Tavoularis & Corrsin (1981), J. Fluid Mech. 104, 311, uniformly sheared turbulence in a wind tunnel,
AGARD AR-345 case HOM21, file `HOM21A.DAT` (their figure 5). Seen so far: the label and column names only
(`x1/h, u1^2/Uc^2, u2^2/Uc^2, u3^2/Uc^2, -u1u2/(u1' u2')`). No row has been read. From memory of textbooks the
asymptotic state is roughly `uu : vv : ww = 0.53 : 0.19 : 0.28` with a correlation coefficient near 0.45; that
memory is not a measurement and is declared here.

Prediction: the LOOP4 state as already committed (no rerun): `uu/q2 = 0.511`, `vv/q2 = 0.182`, `ww/q2 = 0.306`,
`-uv/q2 = 0.127`, hence correlation coefficient `-uv/(u' v') = 0.127/sqrt(0.511 x 0.182) = 0.416`.
Also reported, not scored: LOOP2 (0.520, 0.156, 0.324, 0.114; coefficient 0.400).

Measured values: mean of the last three stations of the file.
PASS only if all three normal-stress fractions and the correlation coefficient are within 15% of the measurement
(tighter than the 25% used on the DNS). A pass supports the reading above; it does not make the model right.
