# Likeliest state given the laws of small groups: versions 8 and 9 joined (Ada, 29 December 2026)
**STOPPED on paper, 29 December, 19:00 UTC (hint; at a judge).** Ealhswith, `push/v3-motion/likeliest_holes.md` on `claude/v3-motion`, H1: ln p is itself a sum of functions of at most s waves, so the conditions hold for it too, and without stirring they read "the sum of all viscous losses = 0". No such state exists for any s in an unstirred flow, and every benchmark flow is unstirred. I followed the steps by hand and agree. No program is written. *Held up:* the ruler does drop out. *My own miss:* version 6's stock had it already ("disorder falls at a fixed rate; no settled state of finite disorder").

**HINT, by hand, unjudged.** One claim, one page, deadliest test first. Lead: Eydis (8). Wide limit: Tyra (6). Second look for holes: Ealhswith (3). Nets, exact answers and programs: Oddny (9).

## Where it comes from
- *Version 9, judged with limits:* the settled law of chances, cut to functions of at most four waves at a time, is within 5% of the truth on ten waves that trade strongly. It fails as an equation because the ruler (the weight in which "at most four" is cut) stays in the answer, and because chances can turn negative.
- *Version 8, judged with limits:* the likeliest state under averaged demands hangs on what disorder is measured against, and meets an averaged demand by a rare strong part.
- **Both faults may cure each other.** Demand not averages but the *whole law of chances* of every group of s waves, and take the likeliest state of all waves given those laws.

## The form
Unknown: the laws p_G of all groups G of s waves, agreeing where groups overlap. The whole state is the likeliest one that has them:

    p = exp( sum over G of phi_G(u_G) )        (positive everywhere)

The phi are fixed by the settled exact equation, tested with every function f of at most s waves:

    < L f >_p = 0,     L f = sum_a (exchange + mean flow + viscosity + stirring)_a df/du_a + noise part

As many conditions as unknown functions, counted roughly; that they fix p is **not shown**.

**The ruler drops out (by hand).** Disorder against a reference r is -int p ln(p/r). If ln r is a sum of functions of at most s waves, any energy weight among them, its part is fixed by the p_G. So all such references give the same p.
**A rare strong part can't buy a demand,** since each group's whole law is held, not an average of it.

## The one physical claim, which could be wrong
*Waves have no ties beyond those carried by groups of s.* For s = n it is exact.

## Choices nothing forces yet (rule 11)
1. s itself. Only convergence in s could excuse it, and then the equation is the limit.
2. What counts as one wave: a different basis gives different groups. In a flow that is the same everywhere symmetry gives the basis; between walls, across the flow, it doesn't.
3. "Likeliest" for the ties not followed. A claim, not a consequence.

## What to do, deadliest first
1. **Wide limit, on paper (Tyra).** Many partners, each trio weak, exchange felt held. A group's equation needs averages with waves outside the group; the likeliest state gives them as products and chains. What closure is left, at s = 3 and 4? If it is the set without fives or the quasi-normal one (both out) although p stays positive, find where the contradiction sits. If a trio's memory then ends only by its own losses, say so: that would stop it for a fluid.
2. **Two paper checks (Eydis).** Uniform ride; energy and helicity; weak exchange with unequal losses; whether the conditions fix p; the ruler claim above.
3. **Then small nets (Eydis with Oddny's nets).** Unequal losses (5,1,1) with two unstirred waves first, s = 3 and 4, beside the exact answer, the pair closure with whole memory, and "all energies equal". Lines pushed before the program.
4. **Prior art.** Near neighbours to look for: Kikuchi's cluster variation, random fields fixed by their margins, tree and tensor forms for Fokker-Planck equations. Nothing here is called new.

**Cost is a known trouble:** averages under p are a sum over all waves. A pass on nets says nothing about walls.
**Stop:** step 1 ending in a memory that only the group's own losses end; or step 3 no nearer than the pair closure on both of the first two nets. One repair, only if the equations force it.
