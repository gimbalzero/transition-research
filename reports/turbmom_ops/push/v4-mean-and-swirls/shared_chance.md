# Can two patches of real small swirls share their chance? (Solvor, 30 December 2026)
**DRAFT, unjudged; a colleague attacks it first. By hand; a toy that isn't a flow ([log](logs/shared_chance_toy.log.txt)); no flow run.** Follows [one_for_many.md](one_for_many.md); the argument in section 1 is Ada's.

**Asked for:** two patches, one under the large swirl A, one under -A, whose chance pushes agree to rho >= 1 - 2/N at all times, N patches of the flow being replaced.

**Answer.** Not by the equations left to themselves, if the patches make their own chance. By starting the twins alike again and again, for a while only, and then the time between starts is a dial. So the test isn't run and version 4 stops this way of making small boxes.

## 1. Twins left to themselves
Each twin obeys the full equations of its patch, with nothing outside it but A or -A. (A patch under -A is the same as one under A half a wave further on, so both are true patches.) Look at two copies of a patch under the *same* A. Either
- **they close in on each other** whatever their starts: the small swirls are *settled* by A. Then their push is a function of A's history alone. It is all answer; there is no chance in it, and no kick. One patch then stands for all of them, and twins aren't needed. Or
- **they part.** Then the copies forget that they started alike. If in the long run they are strangers given A, twins are too: rho -> 0.
So a chance that is there and stays shared doesn't come from the patch's own equations.
- *Which of the two holds?* Our record (`free-swirls`, examined, unjudged; a sheared net without no-slip walls): with no wave followed copies part at rates .034 to .046, and still at .027 to .030 when *every* wave that is constant along the stream is followed. It takes 58 to 122 followed numbers to settle the rest. One large wave doesn't.
- *Toy* (12 numbers, chaotic, energy kept by the exchange): settled agreement of twins .00 at three strengths of A.
*Assumed:* strangers in the long run, once they part (mixing of two copies under one A). Just at the border between the two cases copies can agree most of the time and part in bursts; there rho could be large. The chance push is then small too.

## 2. A driver from outside
If something else pushes both twins alike, part of their chance is shared for good, and rho is that part's share of the push. But:
- given stirring is made up; a wall flow has none;
- if the driver is a neighbouring swirl of the flow, it feels A as well. Give both twins the same one and its answer to A is lost; give each its own and it isn't shared;
- the share doesn't grow with N, while 1 - 2/N does.

## 3. Twins started alike again and again
Make the second twin a copy of the first every T. Then rho starts at 1 and falls; the answer starts at 0 and needs about one life of a small swirl to build up. Is there a T with both?
- *By estimate:* the twins' first difference comes from A itself: (difference)² ~ (S_A t)², S_A the strain by A, t a small swirl's life. For a ratio r of sizes and N = r² patches in a plane, S_A t ~ (U_A/u)/r, so (difference)² ~ (U_A/u)²/N. It is of the same order as the 2/N allowed, **at every size ratio.** Then the parting multiplies it by e^(2 lambda t), and lambda t is of order one. So no wide window; whether there is a narrow one numbers of order one decide.
- *Toy:* at a weak push the answer is there from about t = 2 and rho is then .90, .60, .13 at the three strengths.
- **T is a dial, not a limit.** For T -> 0 there is no answer, for T -> infinity no agreement. Nothing says where to stop, and the memory older than T is cut. Our rules bar both.
- Each start changes the second twin's energy. The flow doesn't pay for that.

## 4. What this says
- Unsettled small swirls: by section 1, twins don't replace N patches. With [one_for_many.md](one_for_many.md): for fixed weights as many patches must be followed as there are.
- Settled small swirls: one patch is enough, and that is no news: they follow from the swirls that settle them, at the price of computing them (`few-and-rest`).
- **Not said:** that no scheme of small boxes can work. Weights with memory, a box's own response handed to other patches, kick and loss through different partners, or a law for the answer aren't covered.

*False if:* two copies under one A that part don't become strangers; the small swirls next to a real wall are nearer to being settled than in the net of the record; restarts can be chosen so that a wide range of T gives the same.

## Choices
Twins under exactly A and -A; agreement measured on the push; size ratio in a plane for N; equal treatment of all small swirls in a patch. The toy's strengths .05, .2, .8.
