SEEDER REPORT  source=packet networks

**What makes an eddy forget or remember?** In networks, state ends in different ways: the thing is delivered, the store runs empty, or a timer lapses unrefreshed. It lasts while it is still in flight, still standing, or still being confirmed.

## 1. Nothing leaves, nothing forgets

**Source mechanism.** Jacobson's "conservation of packets": in equilibrium a connection puts a new packet in only after an old one has left, so acknowledgements set its clock ([Jacobson 1988](https://people.eecs.berkeley.edu/~sylvia/cs268/papers/congavoid.pdf)). Little's law (from memory) says mean time in a system = amount inside / throughput.

**Core.** An eddy has no clock of its own. The memory time of the momentum-carrying motion is how much of it is aloft divided by the rate it is handed over to whatever takes it (smaller motions, a wall). New carrying motion is admitted only as fast as old motion is delivered.

**Everyday picture.** A café with all seats taken: how long you stay sets when the next guest sits.

**Carried.** Stock in flight and its delivery rate, kept separately.

**Sets the time; why nothing is fitted.** Stock over delivery flux. Little's law is bookkeeping with no coefficient, so both parts must come from the momentum and energy budgets.

**Surprise.** A region whose exit is choked keeps its motion indefinitely, however violent it is. A change in the sink is felt at the source one loop-time later.

## 2. Only the floor remembers

**Source mechanism.** The CoDel queue manager separates a "good" queue (a burst that drains within a round trip) from a "bad" standing one by the *minimum* waiting time over an interval, not the average. If it restarts control soon after stopping, it resumes near its old setting ([RFC 8289](https://www.rfc-editor.org/rfc/rfc8289.html)).

**Core.** Agitation that drops to nothing at least once within a round trip is passing traffic and leaves no memory. Only the part that never drains is persistent turbulence. It is the running minimum, not the mean energy, that says whether a region is turbulent.

**Everyday picture.** A supermarket queue that empties now and then is fine at any peak length. One that never drops below five is a different thing.

**Carried.** The floor of the fluctuation over a window, and a latent trace of the last active state.

**Sets the time; why nothing is fitted.** The window is a round trip: the time for a disturbance to cross the eddy's room to its boundary and return, by advection, or by inertial waves when there is rotation. It is a propagation time, so it follows from geometry and forces.

**Surprise.** Two places with equal mean turbulent energy can have wholly different memories. A calm side goes laminar when its floor touches zero, and recently quieted fluid re-ignites far faster than fresh fluid.

## 3. Overwritten, not decayed

**Source mechanism.** The BBR congestion controller does not average. It holds the largest delivery rate and the smallest round-trip time seen within windows counted largely in its own round trips. It must deliberately probe, because an unrefreshed estimate expires. It also ignores low samples taken while the sender had little to send, since these say nothing about the path ([IETF BBR draft](https://www.ietf.org/archive/id/draft-ietf-ccwg-bbr-05.txt)). It cannot measure both quantities at once, since one needs a full pipe and the other a drained one.

**Core.** An eddy keeps the strongest push it has had until a stronger one replaces it, or until it has gone once round without being pushed again. Quiet spells when nothing drives it do not count against the memory. Forgetting is replacement, not exponential fading.

**Everyday picture.** A high-water mark on a wall, repainted by each bigger flood and washed off after a season without one.

**Carried.** A held peak, its direction and its age, with age counted in the eddy's own turns.

**Sets the time; why nothing is fitted.** One complete turn of the eddy relative to the local principal strain directions. "One turn" is a count, not a chosen constant, and a relative angle reads the same in a moving or rotating frame.

**Surprise.** The response is lopsided: a step up in shear is taken at once, a step down is felt late and then abruptly. Under very fast shear no turn completes, so the eddy cannot renew itself and only stretches what it holds.

## 4. Momentum with an address

**Source mechanism.** Backpressure routing keeps a separate queue per destination at each node and forwards along the largest queue difference, with no planned path. With light load the differences are weak, and packets loop or take very long to arrive ([Alresaini et al.](https://arxiv.org/html/1108.4063)).

**Core.** Turbulent momentum remembers where it is bound or where it came from, for instance which wall last gripped it. Each such stream moves down its own difference, so two streams can cross where their net push cancels. An eddy forgets only on delivery, when a boundary takes the label off.

**Everyday picture.** A corridor with people heading to both exits: net flow zero, constant jostling.

**Carried.** Two or more labelled populations (by boundary of origin) instead of one stress. A curved boundary gives them unequal room.

**Sets the time; why nothing is fitted.** The travel time to the addressed boundary, set by distance and by the difference driving that stream. Labels and exits are fixed by the geometry, and the labelled parts must add up to the true momentum.

**Surprise.** Mixing is strong where shear stress is zero, because it is the sum of two opposed traffics. A thin inner cylinder is a narrow exit: its stream backs up and behaves unlike a flat wall's. Where differences are weakest, motion lingers longest and wanders.

## Papers read
- [RFC 8289](https://www.rfc-editor.org/rfc/rfc8289.html) (read through a page summariser)
- [BBR draft-05](https://www.ietf.org/archive/id/draft-ietf-ccwg-bbr-05.txt) (two passes, summarised)
- [Backpressure with Adaptive Redundancy](https://arxiv.org/html/1108.4063) (summarised)
- [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html), TCP retransmission timer, and the [Age of Information survey](https://ar5iv.arxiv.org/html/2007.08564), first part only (background)
- Jacobson 1988: search extracts only, as the PDF would not parse. Little's law: from memory.

## Where the analogies break (facts)
Packets are discrete, labelled and never merge; fluid momentum mixes continuously, can cancel, and pressure moves it instantly and nonlocally. Network controllers are designed, with chosen constants (CoDel's interval and target, BBR's windows and gains). The seeds borrow the bookkeeping, not those numbers.
