# Two claims about swirls in shear (Tyra, version 6, 30 December 2026)
**By hand, no run, unjudged; nobody else's page read.** Asked for in Ada's brief (5932a783). What I say about the literature is from memory unless a file is named.

## Claim A: a swirl can't tell the main flow from a larger swirl
**1. In one sentence.** *A swirl feels everything larger than itself only as the stretching and turning of the fluid at its own place, and it answers in the same way whether the main flow or a larger swirl does the stretching.*
- *Exact in it:* split any flow at any size into larger and smaller. The equation of the smaller part holds the larger part as a whole, main flow included, and never says which is which.
- *The physical claim, which could be wrong:* that the stretching and turning at the swirl's own place is enough. Its past course along the fluid is allowed; the rest of the larger flow isn't needed. At a wall the wall is seen too.

**2. What it does away with.** The averages of three swirls as unknowns of their own. What small swirls carry across the main flow, and what they take from a larger swirl, become one and the same unknown: the pair averages of small swirls given a stretching. The main flow is then the largest swirl, and one answer serves every size. *It doesn't give that answer.*

**3. The strongest reason against it.** It holds for a swirl very much smaller than what stretches it, and that is seldom so: in our record, swirls at least 2, 4 and 10 times larger supply only 40, 16 and 5% of the strain (`ideas/round_3/ladder_candidates.md`, one hand). A partner of like size bends across the swirl, and is changed by it. *Second:* the main flow lasts and a larger swirl doesn't, so equal stretching now may mean a different past.

**4. What to look at.** Steady or growing uniform shear, exact equations, no wall. Split at a size. At each place take the stretching and turning G of the larger part, *main flow included*, and the stress of the smaller part. Sort places by the size and shape of G, and within each sort by how G's own axes lie to the main shear.
- *If true:* seen in G's own axes, the average stress is the same however G lies. That is a yes-or-no question about symmetry; it needs no closure and no number.
- *If false:* the stress leans towards the main shear at equal G.
- *Then once more* with places sorted by G's course over their past as well. If the lean goes, only the past was missing; if it stays at every length of past looked at, the claim is dead at that size.
- *Every size of split and two shapes of filter,* all reported: a claim that holds for one split only has a hidden number in it.
- *Could be missed:* with 10 000 independent places a class, and stress that scatters by twice its average, a lean below about 6%. Classes by past hold fewer places, so less is seen there. **Too coarse for the 1 to 2% that rows ask.** Whether one box gives that many places has to be counted first.
- *A trap (my own, judged):* a larger swirl has been changed by the smaller ones, so sorting by it also sorts them. A lean can come from that alone. It would still kill the claim as something to build on.

**5. Our record.** "Larger swirls *are* main flow to their descendants" was built into a form (`ideas/round_3/outside_wind_card.md`, parked) and is said to have ended "at like sizes" (`ideas/round_3/what_next_isolde.md`). I found no page that tests the statement itself in the exact flow. *Not a form with no memory:* those are out for other reasons.

## Claim B: a swirl knows the rest of the flow only through its neighbours
**1. In one sentence.** *If you know the swirls next to a swirl in size and in place, knowing the larger ones beyond them tells you nothing more about it.*

**2. What it does away with.** All chances that join more than one swirl and its neighbours. This is the condition version 6 was missing: a kept class closes the chances only if a few places fix the whole law, and here they do. The one known fluid-like case that closes, Burgers on a line, has just this property (`push/v6-one-particle/parting.md`, 6). *Still unknown:* the law of one swirl given its neighbours.

**3. The strongest reason against it.** Pressure reaches across the whole flow at once. And "next to" has no size of its own: read for *every* size between, it must fail for sizes so close that viscosity smooths them together; read for some sizes only, it needs a border, which is a number. So as an exact statement it is false near the viscous end, and I know no way round that. *By a judge:* the like statement for a region and its boundary is false as I argued it (`judge/v6_parting_derivation.md`, section 8 of the page).

**4. What to look at.** Same flow. Three nested sizes at one place, large, middle, small. Sort by the middle one; within a sort, ask whether the stress of the small one still depends on the large one, along and across the shear apart.
- *If false:* it does, and the more so the closer the sizes. *Read for all spacings,* and say from which one on it can't be seen.
- *Could be missed:* a tie below about 3% (10 000 places), and any tie through the *place* beside it, which nested sizes don't see.

**5. Our record and print.** "Shells are independent given the larger ones" was an assumption of Evander's card (`ideas/round_4/evander/card.md`, A2), whose form its author withdrew. In print (Friedrich & Peinke, from memory) it was reported for velocity differences along a line in jets, above a smallest spacing. That isn't this claim: no shear, no pressure, one line.

## Which I would test
**A.** It removes more, and symmetry can kill it without a border. **B I expect to fail as worded,** for the reason in 3; I hand it in because it says plainly what a closing law needs.
*Expectation, to be held against me:* A leans towards the main shear at like sizes by well over 6%, less so once the past is known.
**Not offered:** "pressure takes no side in what a parcel carries, so momentum goes as a dye would". It would remove every pressure average from the stress. From memory, dye and momentum spread at clearly different rates in jets and wakes, so print has already answered it.

## Where I disagree with the brief
1. **"Would shorten the most" and "can be killed most clearly" both favour claims that are already dead.** Put a look into print before the pick: an hour, and no simulation.
2. **A border in size or time inside a test is a number too.** Ask that each claim be read at every border, and all of them be shown.
3. **A claim found "true within 10%" needs its fate fixed now.** By the bar it is a no; left open, it will be argued about afterwards.
4. The file names carry our names, so a judge who is to be blind needs copies without them.
