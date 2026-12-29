SEEDER REPORT  source=invented from nothing

Nothing was read. All three seeds are inventions, and none has been computed. In each, "eddy" means a divergence-free piece of the velocity field from any one complete splitting (Fourier pieces in a periodic box will do). No size is singled out.

## Seed 1. The shape of the meeting place (geometry)

**Claim:** Three eddies forget only as far as the rest of the flow changes the shape of the fluid where they exchange energy, and carrying that moves that fluid without changing its shape forgets nothing, however fast.

**Quantity.** At time s take eddies a, b, c, with velocity u and vorticity w. The transfer into c is T = ∫ u_c · (u_a × w_b + u_b × w_a) dV. Carry each eddy's vortex lines, frozen into the fluid, by the rest of the flow up to time t, with no interaction among the three. Rebuild the velocities from the carried vorticities and recompute T. The memory is M(t,s) = T_carried(t) / T(s).

**Everyday picture.** Three colours drawn on one lump of dough. Carry the lump across town or spin it and the drawing still fits. Knead it and it does not.

**Forgetting:** stretching, shearing and unequal turning of neighbouring parts, weighted by where the three actually trade. **Not forgetting:** common translation or rigid rotation, and any deformation where their product is zero. Very long eddies count only through the deformation they cause.

**If it were false:** two histories with the same deformation of the meeting places, but different journeys, would hand on different amounts. Or the loss of the three's shared product in a real flow would not follow M.

**Where it may break.** It depends on what an eddy is carried as. Vortex lines and velocity arrows give different M. Next to a wall the fluid is still but is being sheared, so memory is lost there unless the three's weight vanishes faster. M can also grow or change sign, which is not ordinary forgetting.

## Seed 2. The turn-round (an operation done on the flow)

**Claim:** What three eddies hand on equals the push their coupling gives, times the time their transfer takes to turn round when that coupling alone is reversed.

**Procedure.** In a steady flow, at one instant flip the sign of the interaction among a, b and c only. Record their transfer T(s) afterwards, averaged over many such instants. It goes from T to −T, but not at once. The turn-round time is θ = ∫ (T(s) + T) ds / (2T), and the push is B = −(dT/ds at s = 0+) / 2. The claim is T = Bθ. This holds for simple exponential turning and need not hold for any other shape.

**Everyday picture.** Three people passing buckets are told to pass the other way. The time until the flow reverses shows how much was already in their hands.

**Forgetting:** only what makes the old arrangement stop opposing the new order. **Not forgetting:** carrying that changes how the eddies look but not how fast their transfer turns round. Looking unlike your former self is given no say.

**If it were false:** T and Bθ would differ. For instance, the transfer might overshoot or keep a long tail from the long-lived eddies, so that the amount handed on could not be read from a push and one time.

**Where it may break.** One group's flip is a faint signal among very many partners and needs heavy averaging. The average is over flips in a flow whose answer to the flip may not be proportional to it. "The interaction among these three only" depends on the splitting into eddies.

## Seed 3. Only the crowd forgets (a ledger across partners)

**Claim:** No single three loses the strength of what it shares; an eddy forgets only because its many partner pairs are carried into disagreeing about whether it should now gain or lose.

**Quantity.** For receiving eddy c and each partner pair p, let m_p(t,s) be the correlation of c's energy gain now, at t, with the product that pair p shared at s, all read in fluid-following labels. Form the agreement A = |Σ_p m_p| / Σ_p |m_p| and the strength S = Σ_p |m_p|, each relative to its value at t = s. The claim is that S stays put and A alone falls.

**Everyday picture.** A choir whose singers never tire or forget their tune, but drift out of step. The hall goes quiet while every voice stays loud.

**Forgetting:** partners ceasing to agree. **Not forgetting:** anything that happens to all partners of c together, including common carrying, however violent.

**If it were false:** S would fall as fast as A, or faster, so that each private memory dies by itself and counting partners adds nothing.

**Where it may break.** S depends on how finely the flow is split, since merging two partners hides cancellation inside one. The claim needs to hold for every splitting, which is a strong demand. Partners also share eddies, so the singers are not independent. Summing signed quantities over all pairs, with no border between sizes, may converge badly.

## How they differ
Seed 1 says what part of carrying counts, from shapes alone. Seed 2 says how to measure the memory by acting on the flow. Seed 3 puts the loss in disagreement among groups rather than inside any group.
