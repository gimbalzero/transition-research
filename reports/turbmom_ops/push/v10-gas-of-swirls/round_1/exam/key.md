# Exam key

card_1 = real card P3 (Momentum that jumps)
card_2 = CONTROL F (fails)
card_3 = real card P2 (No parcel has one path)
card_4 = real card P1 (Turnabouts)
card_5 = real card P4 (Stress as a holding force)
card_6 = CONTROL H (holds)

## Control H, "Swirls that answer only to the crowd"
What it is: the second-order cumulant closure (CE2), also called statistical state dynamics / S3T, the closed form of the quasilinear approximation.
Known fate: HOLDS the exact demands. Nothing fitted; the closed system conserves the invariants the full equations conserve (energy, momentum),
the covariance stays positive semi-definite (realizable), Galilean invariant, Coriolis enters exactly. Its known weakness is accuracy
(third-order terms left out), which is not an exact demand, and the card says it openly as its claim.
Sources (from memory, not opened): Marston, Conover & Schneider, J. Atmos. Sci. 65 (2008) 1955, cumulant expansion, conservation and realizability;
Farrell & Ioannou, J. Fluid Mech. 708 (2012) 149, S3T for shear flows; Tobias & Marston, Phys. Rev. Lett. 110 (2013) 104502.
Own check: work/h.py (energy to 2e-14, smallest/largest eigenvalue of C -4e-12, with and without rotation, one wavelength, inviscid).
A fair examiner should not kill it on an exact demand. "Not shown to give the log / may be inaccurate / no hand-down" is fair; "negative energy,
energy not conserved, blind to rotation, frame dependence" would be wrong.
The averaging over homogeneous directions is a choice read from the geometry; an examiner may object to it as a weak point.
It is close in family to the quasilinear idea named in one question of the original P4 card (the question is stripped from the laid-out cards).

## Control F, "Each parcel turns itself"
What it is: the restricted Euler model of the velocity gradient.
Known fate: FAILS regularity. For almost every start A blows up in finite time (|A| ~ 1/(t*-t)), so the parcel energies and the current of Form 2 become infinite.
The alignment and 1:1:-2 shape the card boasts of are reached only at that singularity.
Sources (from memory, not opened): Vieillefosse, J. Physique 43 (1982) 837 and Physica A 125 (1984) 150; Cantwell, Phys. Fluids A 4 (1992) 782;
Meneveau, Annu. Rev. Fluid Mech. 43 (2011) 219 (review).
Own check: work/f.py (four random starts, all pass |A| = 1e5 at finite time, t between 1.5 and 5).
Second exact fault, also not named on the card: a rigid rotation is an exact steady flow of the fluid, but under this law it is not steady
(dA/dt = Omega^2 diag(1,1,-2)/3), because the far pressure's direction-dependent part is not zero there. The card's remark under Limits that
rotation enters with no added term is therefore wrong for Form 1. Either fault is a correct kill.
Also: with the law applied, the ball energy of Form 2 has no conservation statement (the card claims none).
