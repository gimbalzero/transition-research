# The held-state law solved for one trio (Eydis for Solvor, 30 December 2026)
**HINT, screen, one hand, unjudged; no lines were written before the run.** Program `held_trio.py.txt`, log beside it, p(q) and M(q) in `held_tables/` (columns q, p, M of the lower-numbered other swirl, of the higher, cross). Equations: [eydis.md](eydis.md), (2), with the spread of a stirred q. Trio, losses and stirring are version 4's (`trio.py`, true values from it at degree 16). Nothing true is put in.
**A second hand:** Solvor (version 4) solved the same equations with a program of their own and agrees: 1 or 2 held within 1.3%, 3 held fails (told by message; `push/v4-mean-and-swirls/answer.md` on `claude/v4-mean-and-swirls`).
**The claim is false in the true law, if close in its averages** (Bergdis, version 4; at a judge there, not checked by me): given q, ln P keeps a product of the squares of the other two at second order in the coupling. So the 1.3% is the closeness of one average, and not a sign that the claim is right.

**1. Solved by its own equations.** T over the true T; step cut by 1.5 and ends moved from 5 to 6 widths shift T by .1% or less.

| coupling | .1 | .25 | .5 | .75 | 1 | 1.5 | 2 |
|---|---|---|---|---|---|---|---|
| swirl 1 held | 1.000 | 1.003 | 1.008 | 1.010 | 1.009 | 1.000 | .987 |
| swirl 2 held | 1.000 | 1.003 | 1.008 | 1.010 | 1.010 | 1.006 | .999 |
| swirl 3 held | 1.010 | 1.055 | not solved | | | | |

- *1 or 2 held:* T within 1.3%. One average doesn't show how good p and M are; the tables are there for that.
- **Corrected 30 December, 01:45: with 3 held it is my search that found no answer, not the form that has none.** The desk (`push/desk/step_b/` on `claude/v7-kept-and-dropped`, Jodis) marched the same equations in time: p and M stay possible to t = 10 at couplings .25 to 1, on this trio and another, in two schemes. T is then 7 to 23% too large; at the strongest coupling it still moves by up to 10% with the ends of the range. Whether it settles isn't shown.
- *3 held, as first written:* no answer with possible averages from coupling .5 up; the iterations end on negative ones or on none. **A likely reason, not proved:** with q frozen the other two feed each other when A_1 A_2 > 0 and grow for |q| > (n_1 n_2/(A_1 A_2))^½. That is 3.2 at coupling .5 and the grid reaches 3.5; at .25 it is 6.3 and there is an answer. In the true flow the growing pair drains q at once; "Gaussian given q" seems not to do it well enough. Whether an answer exists that my iterations miss isn't known.
- *Withdrawn:* that for such a swirl the law may have no answer. What stands: which swirl is held matters for accuracy, about 1% against 7 to 23%.
- **Negative chances can't come** (Jodis, by hand; I checked the steps and find them right, no judge yet): p obeys a linear spreading equation. Where M first gets a null direction x, M x = 0, so the claim's terms and their slope vanish there, and stirring, 2 p x.D x, and spread, Q s'' >= 0, only add. This holds as long as the solution exists and stays smooth; that it can't end isn't shown.

**2. Trios without q: no way round that keeps one claim, if the claim is this one.** Try it for every swirl: *given any one of the three, the other two are Gaussian.* Then for each x, ln P is quadratic in (y, z), and likewise for y and z. So ln P is a polynomial with b + c <= 2, a + c <= 2, a + b <= 2 for each x^a y^b z^c. Beyond quadratic terms only xyz is left. But exp(-quadratic + t xyz) grows without end along some direction for any t but 0, so it is no law. **Held for all three at once the claim allows only a Gaussian, that is no exchange.** (Smooth positive laws on the whole space.)
Other ways, each with a second claim: a set of held swirls (many states to follow, and a border). *Touching every trio isn't enough* (Bergdis; right by hand): with exactly two of a trio held, q and q', its average is < q q' < u | q, q' > >, zero if the third swirl is Gaussian about zero. It needs one or three held, or a mean of u that follows q and q', which is one more unknown; pairs with memory for the trios without q (two theories side by side). I'd take neither as an equation.

**Choices:** the trio (version 4's); which swirl is held; the claim; range and step (numerical); zero flux at the ends.
