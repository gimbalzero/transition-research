# Marks, written before any run (Noemi)
Test system: Sabra shell model, k_n=2^n, couplings (1, -1/2, -1/2). Full run: 22 shells, nu=1e-7, steady force on shell 0.
Group: n adjacent shells, exact equations, two ghost shells each side. Widths n = 3,4,6,8,10. Imposed: flux = 1 only.
Forms tested:
 A  both sides: ghosts are the group's own middle shell, rescaled (size, time) by 2^(1/3), 2^(2/3) per shell, independent draws. Iterate.
 B  above as A; below: ghost = (ratio, triad phase) traces of the group's own middle triad times the instantaneous neighbour. Iterate.
 A0 control: A with the full run's traces as ghosts, one pass (no self-consistency): isolates the independence error.
Observables (full: mean over shells 7-9; group: middle shell): C = <|u|^2> k^(2/3) / Pi^(2/3); F4 = <|u|^4>/<|u|^2>^2;
r = <|u_{m+1}|/|u_m|> (median); S = <sin triad phase>-like sign measure of the flux.
Marks:
 M1 settles: |C(n)-C_full|/C_full < 10% for n >= 6 and no larger at n=10 than at n=4.
 M2 width is a resolution: successive change |C(n+2)-C(n)| shrinks from (4,6) to (8,10) and is < 5% at (8,10). Otherwise the width is a hidden constant for that form.
 M3 intermittency: F4 within 15% of full at n >= 6.
 M4 energy: mean flux at the top and bottom bond of the group agree within 5%.
 M5 numerics: C changes < 3% on halving dt / doubling time (checked at one n).

## Added 2026-12-25, later (Ada relaying Astrid, reasoning only); marks above unchanged; no group run yet
(6) Surroundings must be returned as histories: A, B, A0 feed recorded time traces whose rate is the group's own, rescaled; no chosen lifetime. M2 is Astrid's widening check.
(7) Surroundings drawn beforehand lack the correlation with the group. This hits A and A0 fully and B on the upper side. Added form B2: as B, and the upper ghost j=-1 keeps its drawn size history but takes its phase from the group through a drawn triad-phase history. Same marks.

## Added later still, 2026-12-25, after seeing: A does not drain (C = 144 to 296), B and B2 blow up at all widths, both yardsticks
F  as B, ghost ratios read in the neighbour's own clock tau = int k A dt (A = two-shell yardstick). G as B2 with the same.
L  smaller side = drain + noise on the two lowest shells: split the interior shell's own "force from smaller" into -gamma u + rest, rescale both; larger side as A.
Same marks M1-M5, unchanged.

## Added, 2026-12-25, after seeing: F, G, L blow up or run away on iteration
H  smaller side = the group's own middle ratios, live, times the neighbour's yardstick (correlated by construction); larger side drawn and iterated as before. J  H with larger-side phase locked. Same marks M1-M5.
