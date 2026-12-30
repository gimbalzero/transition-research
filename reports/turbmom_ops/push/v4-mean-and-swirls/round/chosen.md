# Chooser's page (Alfdis), revised with set5_addendum.md

**What the addendum changes:** the three choices, the families and the count stand. I added its points under F10, F1 (5.4), F5 and F9. This page replaces my first one.

Seeds are named set.number (set4's A to D are 4.A to 4.D). I read only the five files and the addendum. Nothing here judges whether an idea is right.

## 1. Families

| Seed | Family | What the family claims |
|---|---|---|
| 1.1 breaking-even cycles, 2.1 free sliding, 3.1 breathing mean, 4.B edge, 5.4 just-tame catchment | **F1 Edge** | Swirls are as strong as leaves the flow they act on just unable to feed more. |
| 1.2 wall stamps, 3.3 stairs, 4.A wall's ledger | **F2 Carried stamp** | Mean and swirls are the average and the scatter of one carried, mostly wall-made quantity (vorticity or circulation). |
| 3.2 stacked cat's eyes, 4.D touching eyes | **F3 Cat's eyes** | Swirl strength is what makes trapped eyes fill the room or just touch. |
| 1.4 function of invariants, 2.2 drift speed, 3.4 pseudomomentum ledger | **F4 Wave traffic** | Swirls are a wave quantity with its own speed or path, and it hands momentum to the mean. |
| 4.C balls that fit, 5.1 span tension | **F5 Shapes that fit** | Stress at a point is a sum over all shapes (balls, segments) through it that lie wholly in the fluid. |
| 2.4 saturated vapour | **F6 Full capacity** | Each size at each place holds as much swirl as it can before folding over. |
| 1.3 kicks and wake drag | **F7 Dressed swirls** | Swirls, dressed by the mean flow's response, must regenerate themselves. |
| 2.3 one correlation matrix | **F8 Matrix edge** | The state lies on the edge of what a velocity correlation matrix is allowed to be. |
| 5.2 doubling journeys | **F9 Journeys** | Swirls are thrown parcels, as boldly as possible while their journeys still end suitably. |
| 5.3 census | **F10 Census** | The mean is the plain average of every state that could stand still. |

**15 of the 20 seeds share their core with a seed of another set** (F1 to F5). On a strict reading it is 12, leaving out 5.4, 2.2 and 4.A, whose merges are looser. F1 has a seed from all five sets.

## 2. Chosen: F10, F2, F1

They fix the state by three different kinds of thing: a list of whole solutions, a quantity carried from the walls, and a condition on growth. F10 is the set5 seed and takes the strangest place. None was passed over for breaking a demand, and I saw no seed that could not be tried as an equation. F5 was the closest alternative. It is the most free of dynamics, but 4.C's mixing inside a ball overlaps F2.

## 3. What each grower gets

### A. Census (5.3), strangest
**Core.** "A turbulent flow has no single state, but it has a complete list of states that could stand still. The mean flow is the plain average of that whole list, so the mean and the swirls are one object." The addendum adds the strength: k = half the list average of |u_k − U|², with no other relation.

**Settle first**
- Whether the average has a limit as the number of modes N grows.
- What the list is when roots come in continuous families or are not simple.
- How it could be computed for the three flows. The pressure gradient is imposed for channel and pipe, the wall speed for the moving wall.

**Choices nothing in the seed forces**
- Equal weight per root, the laminar one included at 1/K. The seed says weights 1/|det| or signs give other flows.
- Only states steady in a moving or turning frame. Time-periodic and other states are left out.
- A translated family counted once, then averaged over the shift.
- The truncation: which modes, and in what order they grow.
- The length of the periodic box along the walls, which a finite set of modes seems to need. The seed does not mention it (my reading).
- Fixed pressure gradient rather than fixed flow rate, which give different lists. The seeder gives a reason: every root then obeys the same mean momentum equation.
- A plain average of velocity, not of some other quantity.

### B. Carried stamp (1.2, 3.3, 4.A)
**Core.** 1.2: "At each point there is not a mean value plus noise but a histogram of stamps carried there from elsewhere... the steady state is the most mixed histogram the wall supply allows." 3.3: "The swirls are the mean, rearranged."

**Settle first**
- What the stamp is in three dimensions, where vorticity is stretched and tilted.
- How stress follows. A histogram's width gives strength, but momentum flux also needs the cross-stream motion of the stamps (my reading).
- How a moving wall works when, in 1.2's words, it "issues no net new ones".

**Choices nothing in the seeds forces**
- The stamp: loop circulation, absolute vorticity, angular momentum, or one that changes along the path.
- How many stamp values there are, and which.
- The measure of "most mixed".
- Where stamps are removed, so that a steady supply has a steady state.
- 3.3's claim that each tread is as wide as the distance to the nearest barrier or wall, and what places barriers.
- 4.A's different closure: growth of "one typical pair" of routes equals the viscous merging rate. The grower must say whether this is used in place of most-mixed. They are not the same claim.

### C. Edge (1.1, 2.1, 3.1, 4.B, 5.4)
**Core.** 3.1: "The swirls grow until the mean flow they reshape can no longer feed them on average." 4.B: "at every height, the smaller of (1 − return ratio) and (swirl flux) is zero."

**Settle first**
- Whether the conditions are enough to fix a whole profile. One zero-growth number fixes one amplitude. 1.1 (one condition per swirl present), 4.B (one per height) and 5.4 (one eigenvalue per point) claim more.
- Which "cannot feed" is meant, since the five are different equations.

**Choices nothing in the seeds forces**
- The test: life-cycle break-even (1.1), a neutral mode of the swirl-dressed operator (2.1), zero long-time growth (3.1), return ratio 1 through streaks (4.B), or an energy bound over each point's region (5.4).
- The mean tested: smooth, or breathing with rolls and streaks. 3.1 calls "which part is mean" a choice.
- "Best" disturbance, "once" round the loop and the two-step loop (4.B names these).
- The measure of growth, and which disturbance shapes and wavenumbers are allowed.
- What counts when several mean profiles meet the edge.
- 5.4's own choices: the catchment (nearer than the wall), a constant matrix M, stress along the mean strain, and, from the addendum, strength set by the energy the mean loses averaged over the catchment. A tie between disturbances needs a further rule.

## 4. The bank
- **F3 Cat's eyes** (3.2, 4.D): eyes sized by room or by touching; the eye shapes, wavenumbers and packing are open.
- **F4 Wave traffic** (1.4, 2.2, 3.4): population on paths, its drift speed, or packets born, carried and broken.
- **F5 Shapes that fit** (4.C, 5.1): nonlocal sums over balls or segments. 4.C's overall constant is not fixed; 5.1 now gives strength from the same sum, and says it has no onset.
- **F6 Full capacity** (2.4): every fed size is full, and the mean takes the rest.
- **F7 Dressed swirls** (1.3): random kicks plus own-wake drag, solved as a fixed point.
- **F8 Matrix edge** (2.3): no mean/swirl split; positivity plus stationarity sets the state.
- **F9 Journeys** (5.2): thrown parcels, "twice the energy" and "twice the distance" as stated claims; the addendum adds strength from the journeys and reports a jump in the throw size at mid-half-height.
