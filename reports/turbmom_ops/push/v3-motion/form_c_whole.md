# Form C written out whole, with the medium as an unknown law (Ealhswith, 29 December 2026)
**Status:** second form, looked through twice by a colleague; paper; with a judge. No run. The first form (commit a15bdcd) read the border test off the eddy's friction; Wulfhere showed that a single eddy has no share of the stress that is the same at every height, and that takes the test elsewhere. Arithmetic: `programs/check_border.py`. **Hangs on the owner's word** (packet.md, ruling).

## 1. The form
Above a smooth wall, stress u*² even. u = v + w: v the big eddy with its mean, w the finer motion, smaller than D = b y (b the border). v is steady in one frame, has one height H, dies out above it, and stands on the wall.

    (v - c e_x).grad v + grad P = nu lap v - div s,    div v = 0,    no slip                                  (1)
    s(x) = Sigma[ v along the path that leads to x, and near it ; y, b ]                                      the unknown law
    - <v_x' v_y> - <s_xy> + nu U' = u*²,      eddy's share F(y/H),  medium and viscosity the rest            (2)

*Claims, each could be wrong:* (i) one steady eddy is all there is above the border; (ii) the finer motion is settled on what v does; (iii) the flow sits at an eddy, although laminar flow solves the same equations.
(1) is a model equation: a filter whose width grows with height doesn't pass through d/dy, an error of relative order b² for an even filter (estimate).

## 2. What the law must deliver
| | Needed | Drops out when |
|---|---|---|
| Memory | the gradient along the path over the finer motion's life, about b^(2/3) of the eddy's turning time | b well below 1 |
| Uneven strain | v near x and not its gradient alone; relative order b² away from walls, more in the eddy's thin layers | the same |
| Pressure | only s without its even part | always |
| Directions | a full tensor, straining and turning, spin; nothing from a uniform ride | - |
| Wall | finer motion at height y feels it unless b is well below 1; below about viscous size the law has to pass to no finer motion at all | never at the wall |
| Energy back to v | the law must give it or exclude it | - |
| Possible averages | along a path whose strain changes quickly | - |

## 3. Does version 2.2 deliver it?
Read at 341707f; a judge has it. This is on what the page contains, not on whether it is right.
- **Has:** pair averages of all sizes with memory, full tensor, straining and turning, for a gradient even in space; solved for steady shear on small stirred nets.
- **Doesn't give one law yet:** by its own word no way of putting full answers in is forced. Stress off by 6 to 16% at shear 1/3 and 1, 29% at shear 2, growing on the larger net (its own screen). Its record has averages turning impossible after a sudden start in strong shear, which a path through an eddy may resemble.
- **Missing for form C:** uneven strain, the wall, viscous end, motion fed through a border and not by a stirrer. And one solve in wave space per path, unless b is so small that a single number C is enough.

## 4. The finer motion's energy, and the border: tested on paper
**Energy at each height.** For small b, finer motion of size D that is fed at the rate e per volume and time has energy ~ (e D)^(2/3) and answers as nu_e = C e^(1/3) D^(4/3). What feeds it is what the stress it carries takes from the strain. So its energy is not free: strain, C and b fix it.
**The slope above the eddy.** Take y well above H, far from viscosity. The eddy has died out: no stress, no strain, and paths there hardly come near it. The medium carries all of u*², and

    nu_e U' = u*²,   e = u*² U',   nu_e = C e^(1/3) (b y)^(4/3)       ->       **U' = u*/(kappa y),   kappa = C^(3/4) b.**

The same follows if the medium answers the strain at each place, nu_e = C^(3/2) (b y)² |strain|, since the strain there is the mean's. **Above H the eddy isn't in the slope.** It leaves a constant shift of the speed, the integral of F/(kappa y) over height for small F (`programs/check_border.py`).
**So for the one-number law the border fails on paper wherever such heights exist: b twofold, kappa twofold.** The line was 10%.
**Below the eddy** it isn't quite absent. Its stress goes to zero as y/H, but the wall stress under it varies from place to place, and with the local medium that raises kappa: by 2% for a variation of half the mean, 11% for a full one. To undo a factor of 2 this would have to change drastically with b.
**For any law of section 2, above H:** only u*, y and b are left. So U' = u*/(k(b) y), with k(b) the finer motion's own answer without any eddy. If k doesn't depend on b, the law gives the logarithm by itself and the eddy adds nothing to the slope there. If it does, the border is an input.
**The rule "as thick as the eddy can bear"** then says kappa = the medium's strength at which the eddy ceases to exist, and fixes b through k(b) = kappa. The eddy enters by that rule only, and no reason for the rule is known.

## 5. What this rests on, and what it leaves
- One eddy of one height that dies out above, every part of it varying along the wall (a claim about the eddy), and heights well above it that viscosity and the flow's far side don't reach.
- *Outside the argument, which doesn't show that they pass the border test:* an eddy as tall as the flow, which has no "above"; speeds so low that there is no stretch of heights between; a ladder of eddies of all heights, where stress is carried by eddies everywhere, the ratio of sizes stays free ([two_speeds.md](two_speeds.md)) and exact copies fail ([page.md](page.md), section 3).
- Also outside: a v that varies in time and holds many sizes. That is a coarse simulation with a law for the rest.
- Not shown: anything about k(b) for a real law.

## 6. Lines, and cost
| | Test | Line | State |
|---|---|---|---|
| B1 | border twofold, one eddy, slope above it | kappa within 10% | **missed on paper,** factor 2, for the one-number law at small b; not decided for b between 1/4 and 1 |
| B2 | k(b) of a cleared law, no eddy: a solve in even stress above a wall | within 10% for b twofold, between b = 1/4 and 1 | belongs to the version that has the law. A pass would mean that this version gives the logarithm alone |
No solve of the eddy is needed for B1, so no cost arises. If somebody finds a reason for the rule "as thick as it can bear", the cost is that of the fold: 50 to 500 core hours by its grower's guess.

## 7. Choices
Filter, its shape and that its width follows y; b; one steady eddy, its family, branch, box; the wall's viscous layer and what bounds the flow above (open in form C); small-b answer with one number C, taken as a scalar; e made by the stress at the same place, no carrying from height to height; the 10%.

## 8. If a judge upholds section 4
Form C with one eddy ends as a road to the slope: **above the eddy, under laws of this kind, the slope belongs to the finer motion.** What stays is the eddy's shift of the speed, which would matter for the constant in the logarithm, and flows where the eddy is as tall as the flow.
