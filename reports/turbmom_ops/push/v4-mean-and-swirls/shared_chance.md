# Can two patches of real small swirls share their chance? (Solvor, 30 December 2026)
**JUDGED (Eydna, [report](../../judge/v4_shared_chance_derivation.md), whose wordings bind): UNSOUND as worded; the core sound with limits. Not closed by hand.** These words replace the text below:
1. "If the small swirls under A and under -A forget each other even when started alike, twins run forward end as strangers. If A alone settles them, there is no chance of their own, and one patch per value of the pattern, which for f = ±1 is the twins, gives the pushes. Which holds for a large swirl has not been computed; part-and-part is also possible." My two conditions spoke of copies under the *same* A and don't give this (the judge has a case with rho = .5).
2. "In a sheared net without no-slip walls, nearby copies part when nothing, or only the waves constant along the stream, is followed (.027 to .046); they settle when 58 to 122 numbers of the longest waves are followed. A single large wave wasn't tried. One hand, unjudged."
3. "We know no outside driver that gives a wall flow shared chance while keeping the answer and the patch small. Argued, not shown."
4. "Copying one twin onto the other again and again keeps agreement only for a while, and nothing we have fixes the time between starts, so it is a dial. In the toy, agreement is gone within a few time units." For small N there are ages in the toy at which both are roughly right; the estimate in section 3 leaves N = r² with like speeds undecided.
5. Section 4 is an unverified remark on a toy; it supports nothing either way.
6. "We have no scheme of twins without a dial to put to the test, so no test was run and the work is set aside. This is not a closure: whether one large swirl parts the small ones enough to beat 2/N is open." *Withdrawn:* "stop here".
**After the ruling: an exact step that was missing** (found by Sigrdis at the [gate](../../judge/v4_twins_test_gate.md) of a test, which was then not run, [twins_lines.md](twins_lines.md)). If a shift along the walls turns A into -A and leaves the patch's equations as they are, a twin under -A is a shifted copy under A, and its push on A is minus that copy's. So twins run forward share their chance to 1 - 2/N only if two solutions under the *same* A have chance pushes that stay *opposite* to each other to that degree. That holds for one plane wave over a plane; not for several large waves at once.
*My reading, unjudged:* no reason is known why two free solutions should do that, and the settled case gives no chance at all. **Twins run forward are set aside.** Not proved impossible.

**As it went to the judge.** **By hand; a toy that isn't a flow ([log](logs/shared_chance_toy.log.txt)); no flow run.** Follows [one_for_many.md](one_for_many.md). The argument in section 1 is Ada's. Bergdis attacked the first draft; what they found is worked in and marked (B).

**Asked for:** two patches, one under the large swirl A, one under -A, whose chance pushes agree to rho >= 1 - 2/N, in place of N patches of the flow.

**Answer.** Twins started alike and run forward don't keep their chance shared, if copies under one A forget each other. Starting them alike again and again does it for a while, but the time between starts is a dial. True solutions that stay together may exist (B), but we know no way to reach them that doesn't look ahead. **So the test isn't run,** and small boxes by twins stop here. That is less than a proof that nothing of the kind can work.

## 1. Twins run forward
Each twin obeys its patch's full equations, with nothing outside but A or -A. Look at two copies of a patch under the *same* A.
- **They close in on each other,** from any start: A alone settles the small swirls. Then the push is a function of A's history, with no chance of its own; one patch for each value of the pattern is enough, and twins aren't needed.
- **They part.** If under a given A there is one lasting state, and copies that part forget each other entirely, then twins too end as strangers: rho -> 0. *Both conditions are assumed.* With two lasting states, or something conserved in each patch, copies part and still agree in that (B gave a case).
*The record* (`free-swirls`, one hand, unjudged; a sheared net without no-slip walls): with nothing followed copies part at rates .034 to .046, and still at .027 to .030 with every wave constant along the stream followed. 58 to 122 followed numbers sufficed to settle the rest, the fewest found. A single large wave was not tried there.
*Toy:* left alone, rho is .00 within .01 at both strengths.

## 2. A driver from outside
A push common to both twins keeps part of their chance shared; for a linear patch rho is that part's share. A wall flow has no given driver. A neighbouring swirl feels A itself: hand the same one to both twins and its answer to A is lost; give each its own and it is just a larger twin.

## 3. Twins started alike again and again
Every T the second twin is made a copy of the first.
- *Toy,* copies of a patch settled under +a: at a = .8 rho falls to .66 after one unit of time, .17 after two; at a = .2 to .97 and .59. The answer doesn't build up smoothly: it overshoots, dips and rings while rho falls, and just after a start part of the old answer sits in the common part, where the scheme takes it for chance (B). No time between starts stands out.
- *By estimate* the first difference is A's strain times a small swirl's life, squared: (U_A/u)²/r² for a size ratio r. With N = r² patches and like speeds that is already of the order of the 2/N allowed; with N = r³, or speeds growing with size, it is too large at large r. Then the parting multiplies it.
- **T is a dial:** T -> 0 gives no answer, T -> infinity no agreement, and memory older than T is cut. Many pairs at staggered ages don't change that; the spread of ages is then the dial (B). Our rules bar such a number.
- A plain copy also changes the twin's energy at each start; zero on average, and it can be mended by rescaling (B). That isn't the obstacle.

## 4. Twins that stay together by choice of start
In the toy Bergdis found pairs of true solutions, one under each sign, that stay together over windows of 8 to 15 units with rho .91 to .99, by solving for the whole window at once. (Reported by them; the program wasn't kept.) So the equations *allow* shared chance without a dial. But the start then depends on what comes later, most tries didn't converge, and at the weaker push the pair's answer came out about half of the right one. *Not a way to march, and not shown to give the right answer.*
*Not looked at:* twins tied to each other by a coupling. Its strength would be a dial unless something fixes it.

## 5. What this says
- Twins run forward don't replace N patches, under the two conditions of section 1. For unrelated patches with fixed weights and second order, one_for_many holds: as many must be followed as there are.
- Small swirls settled only by many followed ones cost what computing them costs (`few-and-rest`).
- *Not said:* that no scheme of small boxes can work. Open, and not looked at here: weights with memory, a box's own response handed on, kick and loss through different partners, coupled or chosen twins, a law for the answer.

*False if:* copies under one A that part don't forget each other; near a real wall the large swirl alone settles the small ones; some rule without foresight picks the pairs of section 4.

## Choices
Twins under exactly A and -A; agreement measured on the push; one large swirl. The toy's two strengths.
