SEEDER REPORT  source=invention (addendum: your sharper question; the first report stands)

Still nothing read or searched. None of the four follows how groups of swirls forget each other: none has a correlation time. These are hand derivations, not run numerically.

**Common to seeds 1, 2 and 4.** The mean momentum balance, with walls at y = 0 and 2H or at radius R:
- channel: σ_xy + νU′ = u*²(1−y/H)
- moving wall: σ_xy + νU′ = τ, constant, with U(0)=0 and U(2H)=U_w
- pipe: the magnitude of σ_rz + νdU/dr is u*² r/R

What each seed adds is the swirl strength k, built from the same object as σ.

## 1. Span tension
**What fixes both:** one sum over spans gives σ (as before) and **k(x) = ½ ∫dΩ/4π ∫∫ [da db/L²] Δ² h**. Momentum balance is then one integral equation for U, and k follows.
- *Channel and moving wall:* A·B = y(2H−y)/n_y².
- *Pipe:* A·B = (R²−r²)/n_⊥², where n_⊥ is the part of n across the axis (the power of a point). The same formula applies, with Δ = n_z[U(end) − U(start)].
- *Log region:* σ_xy/k = 32/(21π) exactly. The unevaluated integral I cancels.
- *Zero shear stress:* at a channel centre σ_xy = 0 but k > 0.

**Also where it may break:** there is no onset. The laminar profile is not an exact solution at any nonzero flow rate.

## 2. Doubling journeys
**What fixes both:** two relations for U and w: the doubling rule and momentum balance. Then k = ½ × the average of |m|² over journeys. In uniform shear, k = (11/18) w².

In all three flows the motion across the stream is a straight line at constant speed, and m_z = wn_z − [U(where it is) − U(start)], exactly. Striking a wall before ending counts as not ending, so clause (i) forbids it.
- *Channel and moving wall, y < H/2:* w = min[U(2y)−U(y), U(y)−U(0)] / (1+√2).
- *y > H/2:* twice the distance can no longer be exceeded, so only the walls limit w. For the channel, w = U(y)/(1+√2). For the moving wall, w = min[U(y), U_w−U(y)]/(1+√2). At mid-height that is U_w/(2+2√2), at any viscosity.
- *Pipe:* the same rule, with d = R−r, and journeys as straight lines across the circle.

**Also where it may break:** w jumps at y = H/2 (r = R/2), where the doubling clause stops acting. Without rotation, journeys end at any flow rate, so there is no onset.

## 3. Census flow
**What fixes both:** the list alone, with no other relation. U = average of the roots and k = (1/2K)Σ|u_k − U|².
- *Channel and pipe:* F_N holds the imposed pressure gradient.
- *Moving wall:* F_N holds the wall speed.
- *Contents:* the laminar state is one root in each, with weight 1/K. The others are steady rolls or travelling waves (that such solutions exist is from memory).

A choice to state: averaging at fixed pressure gradient and at fixed flow rate gives different lists. I take the pressure gradient, because every root then obeys the same mean momentum equation.

## 4. Just-tame flow
As first written it fixed the stress but not the swirl strength. This completes it.

**What fixes both:** the disturbance v* that attains ν* is the swirl that is just able to live. Its shape comes from the eigenproblem. Its size is set by energy: the swirl passes on what the mean loses in its catchment.

**k(x) = ⟨σ:S⟩_K · ½∫|v*|² / (−∫v*·S v*)**

⟨·⟩_K is the average over the catchment. The ratio of integrals is a time that comes from the eigenfunction. Where ν* ≤ ν, k = 0 and σ = 0. If several v* tie, this needs a further rule.

**The mean:** max(ν, ν*[U]) times dU/dy (or dU/dr) equals the momentum balance right-hand side above.
- *All three flows:* the catchments are bounded, shrink to nothing at the wall, and the laminar profile is exact below onset. The onset follows from geometry alone.
- *Channel centre and pipe axis:* the catchment reaches into sheared fluid on all sides, so k and ν* are nonzero where the local shear is zero.
- *Moving wall:* U′ = τ/max(ν, ν*(y)), with ν* largest where the catchment is largest.
