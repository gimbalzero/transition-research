# The held-state law solved for one trio (Eydis for Solvor, 30 December 2026)
**HINT, screen, one hand, unjudged; no lines were written before the run.** Program `held_trio.py.txt`, log beside it, p(q) and M(q) in `held_tables/` (columns q, p, M of the lower-numbered other swirl, of the higher, cross). Equations: [eydis.md](eydis.md), (2), with the spread of a stirred q. Trio, losses and stirring are version 4's (`trio.py`, true values from it at degree 16). Nothing true is put in.

**1. Solved by its own equations.** T over the true T; step cut by 1.5 and ends moved from 5 to 6 widths shift T by .1% or less.

| coupling | .1 | .25 | .5 | .75 | 1 | 1.5 | 2 |
|---|---|---|---|---|---|---|---|
| swirl 1 held | 1.000 | 1.003 | 1.008 | 1.010 | 1.009 | 1.000 | .987 |
| swirl 2 held | 1.000 | 1.003 | 1.008 | 1.010 | 1.010 | 1.006 | .999 |
| swirl 3 held | 1.010 | 1.055 | not solved | | | | |

- *1 or 2 held:* T within 1.3%. One average doesn't show how good p and M are; the tables are there for that.
- *3 held:* no answer with possible averages from coupling .5 up; the iterations end on negative ones or on none. **A likely reason, not proved:** with q frozen the other two feed each other when A_1 A_2 > 0 and grow for |q| > (n_1 n_2/(A_1 A_2))^½. That is 3.2 at coupling .5 and the grid reaches 3.5; at .25 it is 6.3 and there is an answer. In the true flow the growing pair drains q at once; "Gaussian given q" seems not to do it well enough. Whether an answer exists that my iterations miss isn't known.
- So which swirl is held isn't only a matter of accuracy: for the swirl whose two partners feed each other the law may have no answer.

**2. Trios without q: no way round that keeps one claim, if the claim is this one.** Try it for every swirl: *given any one of the three, the other two are Gaussian.* Then for each x, ln P is quadratic in (y, z), and likewise for y and z. So ln P is a polynomial with b + c <= 2, a + c <= 2, a + b <= 2 for each x^a y^b z^c. Beyond quadratic terms only xyz is left. But exp(-quadratic + t xyz) grows without end along some direction for any t but 0, so it is no law. **Held for all three at once the claim allows only a Gaussian, that is no exchange.** (Smooth positive laws on the whole space.)
Other ways, each with a second claim: a set of held swirls that touches every trio (many states to follow, and a border); pairs with memory for the trios without q (two theories side by side). I'd take neither as an equation.

**Choices:** the trio (version 4's); which swirl is held; the claim; range and step (numerical); zero flux at the ends.
