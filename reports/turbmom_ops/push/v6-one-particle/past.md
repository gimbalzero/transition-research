# One particle and its past (Tyra, 29 December 2026)
**Status:** by hand, one hand, all `HINT`, not judged. Nothing run. Follows section 8 of [page.md](page.md).

## 1. The past fixes the push, and that is empty
Where fluid paths are smooth enough to be expanded in time (shown in print for ideal fluid: Zheligovsky & Frisch 2014, seen only as cited in a search result), any short piece of a path already fixes all the rest of it. So "the push given the whole past" has nothing free. But:
- the same holds for *any* smooth motion, so it says nothing about fluids;
- the rule reads ever higher time derivatives. Smear the past by any small amount and the hidden patches of T1 are hidden again: far off and weak, their push is within the smear.

**So my stop for this step is met:** what the past fixes by law is empty, and a useful rule from a smeared past would have to be learned from data or by solving the flow. In print that is what people do (Mori-Zwanzig models of particles learned from data, arXiv 2507.16058, seen as a search result). An *averaged* past, as a memory kernel, is version 7's field and version 2's.
**Withdrawn:** the hope in page.md, section 8, item 2, that the past removes the freedom in a way that helps.

## 2. A theory of paths with no number in it, and why it is out
**In print:** Brenier's generalised flows. Take chances for whole paths, let the fluid fill space evenly at all times, and make the action least. Pressure comes out as the multiplier of "evenly". With viscosity: Arnaudon, Cruzeiro, Léonard & Zambrini 2020, paths that jitter as viscosity demands. No constant, no closure, one particle and its chances. *Read as abstracts and search summaries only.*
**Physical claim in it:** fluid at one place is many streams passing through each other, all feeling *one common pressure* p(x,t).
**Test by hand.** v = velocity towards the wall-normal direction, no rotation. Mean shear feeds only the motion along the stream. So the only source of <v'v'> is pressure:

    half the rate of < v'v' >, box or whole channel  =  - < v' dp/dy >  -  loss to viscosity                       (P)

With a common pressure dp/dy is the same for all fluid at a place, so < v' dp/dy > = < v' > dp/dy = 0. Then <v'v'> only falls, and with it the carrying of momentum. **Out, for every steady flow without rotation or curvature.**
**The assumption that broke:** that fluid at one place feels one pressure. Fluid must be pushed differently according to how it moves, in total along its motion. (*Corrected, Ketil:* P is a total; it doesn't say this of outward and inward fluid each.)

## 3. A demand to add to the list
> **P.** In steady plane flow without rotation, summed over the channel, the push goes with the motion: - < v' dp/dy > = loss of <v'v'> > 0.

It is exact and well known (pressure feeds the wall-normal motion). Used as a test it takes one line and stops: every rule whose push depends on place alone; streams that share a pressure; every rule whose push is even in v' while the chances are even too.
Together with page.md the next form must therefore have:
| Needed | Because |
|---|---|
| a push that depends on the particle's own velocity, along it in total | P |
| something odd under u -> -u | page.md, section 6 |
| order that the followed chances don't show is not thrown away at each instant, unless a *derived* random stirring puts disorder back (corrected after the second judge) | page.md, section 5 |
| every rate that isn't viscous or due to the mean fades with the swirls' strength; far places independent | the two judges |
| a time that no one puts in | page.md, section 2, "no clock" |
| a claim about which states are visited | T1 |

## 4. Can the push be a sum of many strangers' pushes?
If many independent pieces of fluid made it, chance laws would fix its form without a number (a Gaussian). *By scaling:* fluid of size r near the particle pushes with about u_r²/r for a time of about r/u_r, so it changes the particle's velocity by about u_r. What matters for carrying momentum is thus the largest nearby swirls, and of those there are about one at a time. **Not many, so no such law.** This agrees with what is judged elsewhere: nothing is small near a wall.

## 5. Next
Two inventors, apart from each other, get the table in section 3 as their blocker. One starts from paths and least action, the other from the particle and its surroundings as a pair of random things with the same law. An examiner who grew neither tests what comes back, on paper first.

## Lab book entry (29 December 2026)
**Question.** Does the followed particle's past fix the push? Is there a theory of paths without numbers? **Outcome** `HINT`: the past fixes it only in an empty sense; Brenier's theory is number-free and out by (P).
**What it taught.** Ask of every closure first: *what keeps the wall-normal motion alive?* One line, before anything else.
