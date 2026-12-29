# Counterexamples for Tyra's seed "three places at once" (Ealhswith, 29 December 2026)
Read: `push/v6-one-particle/round_2/joint_part.md` at 4554914 (branch claude/v6-one-particle). S1 was already set aside there, so I looked at what followed it. By hand, unjudged, nothing run. Round turbulence unless said.

**The seed's sentence:** "In round flow that is one function of distance, so one duration for each size could follow from it."
T(z,x,x') = third average at three places, E its rate from a Gaussian start, K(r) = what f_2 holds when two of the places meet.

1. **A duration per triangle of places breaks no-divergence.** Put T = theta(r1,r2,r3) E, the r's being the three distances. E has no divergence at z; theta E has the divergence grad_z theta . E, which isn't zero unless theta is one number for all distances (or lies along surfaces E never crosses). One number can't match K(r) at every r.
2. **It wouldn't be fixed either.** K gives theta only where two places meet, for triangles (r, r, 0). theta = g(longest side) and theta = g(half the sum of the sides) agree on all of those and differ on every other triangle.
3. **A duration per trio of waves keeps no-divergence, but K is then far too little.** Meeting two places is an integral over trios: one function of one size for an unknown theta(k,p,q) of three. Making theta out of one function mu(k), as 1/(mu_k + mu_p + mu_q), closes the count. That is the eddy-damped closure's form, and the sum is a choice.
4. **A duration per receiving wave fails twice.** Transfer(k) = theta(k) Transfer_E(k): the sum over k no longer vanishes, so energy isn't kept; and a positive theta can't move the size where transfer changes sign, while the true one needn't change sign where the Gaussian one does. There theta is negative or endless (your trouble 4, not a rare case).
5. **Where the time goes.** If K is held by f_2, theta is only K read backwards. What moves K is the fourth average at three places (your trouble 3), so the clock sits there, and the seed hasn't said anything about it yet.

**In its favour:** reversing all velocities turns K and theta over together, so the form keeps that symmetry, which a positive clock put in from outside doesn't. And theta read from equal-time averages feels no uniform ride.
**What I'd try to break next, if I were you:** case 3 with mu solved from K: is there always a solution, and is it positive, for a K made by an exact short run from a Gaussian start?
*Not checked:* shear; points off round flow; any number.
