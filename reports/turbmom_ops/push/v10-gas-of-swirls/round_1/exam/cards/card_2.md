# Card 2: Each parcel turns itself

Screen-grade. Marks: [D] derived by hand, [P] checked by program, [G] guessed or claimed, [M] from memory.

## Core, everyday picture, what is carried
A swirl is how the velocity differs across a small parcel: the nine numbers A_ij = du_i/dx_j. Follow the parcel and they change for two reasons the parcel holds itself (it carries its own differences along, and it must keep its volume) and for one reason that comes from everywhere else (the far part of the pressure). The claim: the far part comes from very many swirls pulling every way, so it has no preferred direction of its own and does not steer the parcel. Picture: a skater in a crowd jostled equally from all sides, whose spin is changed only by what she does with her own arms. Carried: A for every parcel, from its whole history.

## Exact facts and first question
The first question is what can be said about a swirl without knowing its neighbours.
1. [D] Exactly: dA/dt = -A^2 - H + nu lap A, where H_ij = d^2 p/dx_i dx_j and tr H = -tr(A^2) because the fluid keeps its volume. So the trace of H is local; only its direction-dependent part needs the rest of the flow.
2. [D,P] With H replaced by its trace part, the antisymmetric part of the law is dw/dt = S w, the exact stretching of vorticity (S the stretching part of A). Nothing is lost there.
3. [D,P] tr A stays zero; the law keeps its form when the axes are turned; a uniform ride does not touch A.
4. [D,P] A plain shear, A_12 = const, has A^2 = 0: it stands unchanged.
5. [D] The stretching part obeys dS/dt = -S^2 - (w w^T - |w|^2 I)/4 + (tr S^2 - |w|^2/2) I/3 under the claim: swirl and stretch act on each other with fixed weights, none of them chosen.
6. [D] d(|w|^2/2)/dt = w.S w: a swirl is strengthened exactly when it is stretched along its axis, and by no other route.
7. [D] With the far pressure kept, the law is exact and merely unclosed. So the whole of the claim sits in one term, and a computed flow can test it directly, parcel by parcel.

## Forms
**Form 1, local law per parcel.** dA/dt = -A^2 + (tr(A^2)/3) I, along the parcel's path. Inputs: the starting A. Constants: none. No calibration. Claim (could be wrong): the direction-dependent part of the far pressure does no systematic steering. Viscosity acts through neighbouring parcels and is left out in the high Reynolds number limit; where the field of A is known its term is added exactly.
[P] Four random starts: the vorticity comes to lie exactly along the middle stretching axis (cosine 1.000000), with two directions stretching and one squeezing, whatever the start.
Kill: measured swirls whose vorticity prefers another axis.

**Form 2, carried momentum of a ball of parcels.** Across a ball of radius r the velocity differences are A x, so their average product is <u_i u_j> = (r^2/5) <A_ik A_jk> [D,P]. The momentum current is the 12 component, averaged over parcels. Choices not forced: the ball and its radius r (distance to the wall is the natural guess [G]; open, not chosen).
Kill: the current built this way having the wrong sign in plain shear with swirls added.

**Form 3, the crowd of parcels.** The chance P(A, x, t) of finding swirl A at a place: dP/dt + U.grad P + d/dA_ij ( P [ -A^2 + (tr(A^2)/3) I ]_ij ) = 0. It follows from Form 1 with no further claim; P stays positive by construction [D]. The mean flow obeys its own averaged equation with the current of Form 2.
Kill: a measured P(A) in turbulence that no start carried by this law resembles.
What Form 2 gives at once: each normal stress is a sum of squares and so never negative, and <uv>^2 <= <uu><vv> at every place [D]. A plain shear with no swirls added gives u along one line only and so no current [D]; the current is carried wholly by what the swirls add to the shear. The mean flow then follows
dU/dt = drive - d<uv>/dy + nu U''.
The parcel energy for the same ball is (r^2/10) <A_ik A_ik>.
Frame: the statements above are written for the gradient seen from a non-turning frame, so a mean rotation enters through the start value of A and through the path, with no added term or coefficient.

## Limits
Wall: a parcel touching the wall has only shear, which stands unchanged [D]; uv ~ y^3 is not derived. Zero stress: parcels still swirl, so mixing does not vanish [G]. No shear and no swirls: nothing happens, rest stays rest [D]. Laminar parallel flow: unchanged, exactly [D]. No viscosity: the law is at home there. Ride: unseen [D].

## One prediction that would surprise
In any turbulent flow, however different its walls and drive, vorticity prefers the middle stretching axis, not the axis of strongest stretching. A picture of swirls as threads pulled out by the strongest stretching expects the opposite. This needs no eddy to meet another [G].

## Reach, 2-D and 3-D
Any flow, since no geometry enters Form 1: wall layers, jets, wakes and mixing layers differ only in where parcels start. Already a full tensor law in 3-D. In 2-D, A^2 is a multiple of the unit matrix, so the law gives dA/dt = 0: vorticity is carried unchanged, as it should be [D]. No mean profile is computed for any family.
The same parcel law serves all of them, so no constant can be moved between a jet and a wall layer. What differs is the supply of starting values, which the geometry and the drive have to give; that supply is not yet derived.

## What would kill the core
The direction-dependent part of the far pressure turning out, in computed turbulence, to steer A as strongly as the parcel's own terms and always in the same sense. Then the neighbours cannot be left out.

## Missing
A radius r for Form 2; the way fresh parcels are supplied near walls, which sets the start in Form 3; a treatment of viscosity that needs no neighbour; a wall flow solved.
Also missing: a statement of how the parcel's size is kept comparable with r while it is stretched and thinned, and what hands a parcel's differences to smaller parcels.

## Routes set aside
- Damping A at a fixed rate to stand for viscosity: a time put in by hand.
- Replacing the whole of H by zero: the volume is then not kept.
- Carrying vorticity alone: its stretching needs S, which is then not known.

## Not checked
No wall flow solved and no data compared; the program checks the identities and the alignment only. The literature was not searched.
