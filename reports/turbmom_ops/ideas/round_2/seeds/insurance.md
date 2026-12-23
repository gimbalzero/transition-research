SEEDER REPORT  source=insurance and actuarial science  by Hugo

Second pass done: each seed rests on at least two open texts of the field that I opened and read in the relevant parts (not cover to cover). Statements about fluids that go beyond the brief are from memory and marked [mem]. No formula was evaluated on the numbers; they are only read for direction and order.

The four differ in kind: 1 = a stock in transit (delay). 2 = a common fund (action at a distance). 3 = a population that can go bankrupt (survival). 4 = lot size against a fixed threshold (granularity).

---

**SEED 1. THE OUTSTANDING CLAIMS RESERVE (shear as vorticity still waiting to be settled)**

*Core.* A pressure gradient makes the wall issue spanwise vorticity without pause, and in steady flow the same net amount must pass outward through every height. Eddies settle this traffic only after a delay, so an extra stock of vorticity stands in the layer, and mean shear IS that stock. Where the stress falls away from the wall there is a net traffic and hence a reserve; where the stress is constant, what goes out comes back and no extra reserve is needed.

*Everyday picture.* An insurer whose claims take three years to close holds three years of claims on its books, even if every claim is honest and every clerk works well. Nobody ordered that pile; it is inflow times waiting time. Double the inflow at the same waiting time and the pile doubles.

*Carried along, uncounted.* The one-way passage of vorticity. The usual ledger books momentum, where the falling stress looks like "less". In the vorticity ledger the same fall is "more": a through-traffic that constant stress lacks. Given up: that shear is only the price of the stress at that point.

*The facts.*
- B: less stress, yet more shear, because the slope of the stress is itself the traffic. The traffic is the same at every height, which suits a rise that is not tied to the local stress.
- Statement 5 is respected: the traffic enters through the mean shear at the wall, not through a force on the eddies.
- Channel against pipe: at equal Re_tau the pipe issues twice the vorticity per unit wall area, so it holds more. At equal pressure gradient the issue is equal, but in the pipe the vortex lines are closed rings that shorten on their way in; a shortened vortex tube thickens and its vorticity thins [mem], so the pipe holds less.
- Flat plate: no pressure gradient, so the wall issues no net vorticity. The traffic is zero at the wall and grows only slowly above it. No reserve, no rise.
- Sliding plates: zero net traffic everywhere.
- vv+ falling: through-traffic means fewer return trips, so less wall-normal motion serves the exchange. A: the seed speaks to B, not to the maximum near y+ 80.
- Zero wall stress: the wall still issues vorticity if there is a pressure gradient. Far from walls: traffic of vorticity across the mean flow is still defined. Turning observer: a uniform background vorticity is added, but it brings no net traffic, since the mean velocity across the layer is zero.

*What would have to hold in the fluid.* Near the wall the gross traffic is large both ways: viscosity carries vorticity out, eddies pump it back in. The net is the small difference. The extra stock therefore appears as eddies pumping inward a little less. For an equal share at every height, vorticity must wait longest where the shear is already strongest.

*What one would see.* Tagged spanwise vorticity leaving the wall with a long waiting time in y+ 10 to 40; lifted vortex arches that leave for good in the channel, but mostly return between sliding plates; extra shear sitting in the material that is "issued but not yet gone".

*Where the analogy breaks.* A claim keeps its amount while it waits. Vorticity is stretched, tilted and cancelled while it waits, and it moves the very fluid that carries it. In the queue model the claims do not interact; vortices do.

*Texts read.*
- Friedland, Estimating Unpaid Claims Using Basic Techniques (CAS): https://www.casact.org/library/studynotes/Friedland_estimating.pdf. Unpaid = ultimate minus paid; long-tail and short-tail lines; a changed settlement rate falsifies methods that assume it fixed.
- Cheung, Rabehasaina, Woo, Xu: https://arxiv.org/pdf/1801.04691. Unreported claims are the same object as the customers in an infinite-server queue; with heavy-tailed delays the stock has a long memory.
- Loss Data Analytics, ch. 11 (opening sections): https://openacttexts.github.io/Loss-Data-Analytics/ChapLossReserves.html. Reporting delay and settlement delay kept apart.
- From memory: mean stock = rate times mean delay.

---

**SEED 2. THE REINSURANCE POOL (pressure as the clerk of a common fund)**

*Core.* No height owns its wall-normal motion. Pressure gathers what the shear produces over the whole reachable depth into one fund and pays each height a fixed share, set by its position and by the wall's blocking. When the stress falls outward, the outer members pay in less, the fund shrinks, and every height receives less by the same share, including those near the wall whose own stress has hardly changed; there the shear must rise to carry the load with weaker carriers.

*Everyday picture.* Farmers hand their harvests to a pool and a clerk pays each a fixed quota. Hail strikes only the far fields. The farmer by the river, whose field is untouched, gets the same percentage less as everyone else.

*Carried along, uncounted.* Membership. The usual assumption given up is that a height lives from its own stress and shear. In Borch's result, as Aase sets it out, each member's final position depends only on the total of the pool, not on what that member brought.

*The facts.*
- B: nearly the same shortening of l+ from y+ 5 to 40 is the signature of a pool: one number, the size of the fund, moves all members together. No power of the local stress can do that, because the local stress is not what is paid out.
- vv+ falls by about twice as much as -uv+ (0.42 against 0.19; 0.45 against 0.21): vv is paid from the fund directly and is a square; the stress needs only one factor of v.
- Channel against pipe: equal stress at equal height, but in the pipe the outer members sit on a shrinking circle. Fewer contributors, smaller fund, more rise at equal Re_tau. At equal pressure gradient the pipe's stress falls only half as fast with y+, so its fund is richer and the rise smaller.
- Flat plate: the stress stays near its wall value through the nearby depth, so the members who matter pay in full. No rise.
- A: the richest contributor is the zone where S+ = 1/2. Going outward, the wall's blocking relaxes and shares improve; beyond some height the pool a member can reach no longer contains that rich zone, and l+/y+ sinks again after a maximum.
- Zero wall stress, curved wall, far from walls: the fund is still there, only the quotas change. Pressure depends on velocity differences, so a moving observer sees the same fund; for a turning observer the Coriolis part must be booked with the shear, as absolute rotation [mem].

*What would have to hold in the fluid.* At constant density, pressure exchange between the velocity components creates no energy in total [mem], just as side payments in a syndicate sum to zero. It acts at once and over distances comparable to the eddy. The paying-in must reach down from well above y+ 40.

*What one would see.* v at y+ 15 following shear production at y+ 50 to 100, through pressure, in the same instant; v profiles from different flows collapsing on one shape times one number; v smoother and broader than the events that feed it, as members of a pool pay smaller but more frequent amounts.

*Where the analogy breaks.* Insurers join by consent, and quotas follow from their tolerance for risk. In the fluid nobody consents: quotas follow from distance and from the wall. A syndicate shares losses; this pool shares income.

*Texts read.*
- Aase, Equilibrium in a Reinsurance Syndicate, ASTIN Bulletin 23(2), 1993: https://www.casact.org/library/astin/vol23no2/185.pdf. Members hand their portfolios to a pool and a clerk distributes them by rules that depend only on the aggregate; linear quotas with zero-sum side payments in the exponential case.
- Denuit, Flores-Contró, Robert, Linear Risk Sharing in Community-Based Insurance: https://arxiv.org/pdf/2603.29530. A fixed allocation matrix with full allocation; payments become more frequent and smaller; the mean burden stays and the dispersion falls.
- Borch's original papers: known only through Aase.

---

**SEED 3. RUIN (rollers as small insurers with a reserve, a premium income and claims in lumps)**

*Core.* Each streamwise roller near the wall is a small company. It starts with a little capital, earns a steady premium from the mean shear along its whole body, and pays claims in sudden lumps. The turbulent stress is carried only by companies still solvent; when the stress falls outward, the upper part of the body earns less, more rollers go bankrupt early, and the mean shear, which is the premium rate, climbs until enough of them survive.

*Everyday picture.* A town of small mutual insurers. Business in the upper streets weakens. Not every firm gets a little poorer: most look the same, but more of them close after a bad week. The survivors can serve the town only at a higher premium.

*Carried along, uncounted.* The reserve, an eddy's stored strength, and its age. Given up: that turbulence at a point is an average state set by average income and average cost. Two rollers with equal average books can have quite different chances of survival.

*The facts.*
- B: the stress is prescribed, the number of carriers is not. Fewer carriers means shorter l+ and higher shear.
- Equal share from y+ 5 to 40: a roller spans about these heights [mem] and dies as a whole, so its stress is missing at every height it served.
- Steepness: the chance of ruin responds roughly exponentially to the safety margin. The rise is about nil at Re_tau 550, small near 180 and large at 109, as when the margin runs out. Below some margin ruin is certain: turbulence dies out.
- vv+ falls more than -uv+: there are fewer rollers and those left are poorer in strength, while the higher shear gives each unit of v more u to carry.
- Channel against pipe: the stress and so the premium at each height are equal at equal Re_tau, but around a pipe the rollers lean towards one another at their inner ends. They collide more often and in clusters, and clustered claims ruin firms whose average books are unchanged. Hence more rise in the pipe. At equal pressure gradient the pipe's stress falls half as fast and premiums are better, so less rise.
- Flat plate: full premium over the whole body. No extra ruin.
- A: a larger roller earns over more depth, so solvency and l+/y+ improve outward; further out the income per unit depth falls with the shear, and l+/y+ sags after a maximum.
- Zero wall stress, curved wall, far from walls: the books are kept with local shear and local stress, so a roller in free shear has the same accounts. They must be kept relative to the local mean flow, with rotation booked as part of the shear.

*What would have to hold in the fluid.* Income must be gradual and losses lumpy: collisions, splitting, tearing by opposite-signed vorticity lifted from the wall. In steady flow, births (new rollers from streaks) must balance deaths.

*What one would see.* Life tables of rollers: many early deaths, few old ones, and a thinner old-age class when the stress falls; strength at birth deciding survival; deaths after clusters of hits rather than after slow decline; surviving rollers that look alike in all the flows, with only their number differing.

*Where the analogy breaks.* An insurer's claims come from outside and its premium does not depend on the other firms. Rollers are each other's claims, and all together they set the shear that pays them. A ruined firm vanishes from the books; a dead roller leaves streaks from which new ones are born.

*Texts read.*
- University of Tartu, Non-Life Insurance Mathematics, ch. 9 (sections 9.1 to 9.4): https://courses.ms.ut.ee/2019/nli/fall/uploads/Main/nli_lecture_notes.pdf. Surplus = capital + premium - claims; without net profit ruin is certain; Lundberg's exponential bound; the premium calculated backwards from the tolerated chance of ruin.
- Albrecher, Dependent Risks and Ruin Probabilities in Insurance (IIASA): https://pure.iiasa.ac.at/id/document/73766. With the same first moments, dependent claims can raise the ruin probability by orders of magnitude.

---

**SEED 4. THE DEDUCTIBLE (viscosity keeps the first slice of every lot)**

*Core.* Momentum crosses a height in separate lots, and viscosity keeps a fixed first slice of each; only the excess is passed on by turbulence. What counts is therefore not only how much momentum must cross but in how large lots it comes. When the stress falls outward, the large lots, which gathered their momentum over a long way, shrink first; nearly the same total arrives in smaller lots, viscosity retains more of it, and what viscosity retains is the mean shear.

*Everyday picture.* A policy with an excess of 100 per claim. One storm costing 10,000 is paid almost whole by the insurer. A hundred scratches costing 100 each are paid entirely by the driver. Same total damage, opposite bearer of the loss.

*Carried along, uncounted.* The lot size, or severity, as distinct from the total. Given up: that equal stress at a height means equal division between viscosity and turbulence. Actuaries never treat frequency and severity as one number, because a deductible sees only severity.

*The facts.*
- Statement 1 has the actuary's own form: every loss = retained part + excess part, and the averages add up to the total. Retained is S+, excess is -uv+, total is tau+.
- B: the total falls slightly, the retained fraction rises more, so the shear rises in absolute terms. The leverage is known in the field: with a fixed deductible, shrinking all losses acts like raising the deductible.
- Equal share: one lot crosses the whole region y+ 5 to 40, so its shrinkage is felt at all these heights.
- vv+ falls by about twice as much as -uv+: in a sum of random lots the total goes with lot size and the variance with lot size squared. Losing the large lots strikes vv harder.
- Channel against pipe: a sweep coming down onto a pipe wall spreads over a widening circumference, so each patch of wall receives smaller lots at the same stress. More is retained, more rise at equal Re_tau. At equal pressure gradient the pipe has twice the wall distance to gather over and a stress that falls half as fast: larger lots, less rise.
- Flat plate: full stress behind each lot over the near depth, and at the edge outer fluid enters in very large lots. Retention does not rise; the slight fall of the shear (-0.004, -0.018) points the same way.
- A: next to the wall all lots are below the deductible and viscosity keeps everything. Outward the lots outgrow it and l+/y+ climbs. Once lots are far above it nothing more is gained, while the very largest slide along the wall and carry little stress for their size [mem]; l+/y+ comes down from its maximum.
- Zero wall stress, curved wall, far from walls: the deductible belongs to the fluid (a lot's size times its velocity difference, against viscosity), not to the wall. Only velocity differences enter, so a moving observer agrees; for a turning one, a lot's excess must be reckoned against the absolute rotation of the mean.

*What would have to hold in the fluid.* A lot whose size times velocity difference is near the viscosity must dissolve before it delivers; a large one must lose only its skin. Lot size must depend on the stress along the lot's path, not only at its end.

*What one would see.* The stress at y+ 10 to 40 sorted by event size: in low-Re_tau channels and pipes the upper tail is missing while small events are as numerous as before or more so; small events surrendering their momentum to steep shear on the way; flows with the same distribution of lot sizes having the same shear, whatever their geometry.

*Where the analogy breaks.* A deductible is a sharp contractual line, and the loss exists before it is divided. Viscosity takes its slice gradually along the way, and the shear it leaves behind helps to make the next lots. Claim sizes in the textbook do not depend on the deductible; here they do.

*Texts read.*
- Loss Data Analytics, ch. 3 (3.4, deductibles, limits, loss elimination ratio): https://openacttexts.github.io/Loss-Data-Analytics/ChapSeverity.html. Loss = limited part + excess part; in the exponential example the eliminated share depends only on the ratio of deductible to mean loss.
- Same book, ch. 5 (collective risk model; effect of deductibles on frequency): https://openacttexts.github.io/Loss-Data-Analytics/ChapAggLossModels.html. For Poisson counts the mean goes with the mean lot size, the variance with its mean square.
- General Insurance Deductible Ratemaking (Society of Actuaries, 2016), introduction and deductible-pricing section: https://www.soa.org/globalassets/assets/files/research/projects/research-2016-gi-deductible-ratemaking.pdf. Deductibles change both the number and the observed size of claims; the same principle serves excess-of-loss reinsurance.

---

Who carries the loss, in one line each: 1 the queue; 2 everyone, by quota; 3 the survivors; 4 viscosity, whenever the loss comes in small change.

END OF REPORT. Hugo
