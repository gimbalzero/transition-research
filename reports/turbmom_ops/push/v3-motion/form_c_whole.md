# Form C written out whole, with the medium as an unknown law (Ealhswith, 29 December 2026)
**Judged** (Wynthryth, [report](../../judge/v3_form_c_whole_derivation.md), whose wordings bind): the second form (commit e1c90da42) UNSOUND as a whole; its algebra above the eddy right under its assumptions. This page now holds sections 1 to 3 with the judge's corrections, and of section 4 what may be said. Paper only, no run. **Hangs on the owner's word** (packet.md, ruling).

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
| Memory | the gradient along the path over the finer motion's life, about b^(2/3) of the eddy's turning time | b well below 1, but only against the *eddy's* changes: the finer motion's life times the mean shear is the same for every b |
| Uneven strain | v near x and not its gradient alone; relative order b² away from walls, more in the eddy's thin layers | the same |
| Pressure | only s without its even part | always |
| Directions | a full tensor, straining and turning, spin; nothing from a uniform ride | - |
| Wall | finer motion at height y feels it unless b is well below 1; below about viscous size the law has to pass to no finer motion at all | never at the wall |
| Energy back to v | the law must give it or exclude it | - |
| Possible averages | along a path whose strain changes quickly | - |

## 3. Does version 2.2 deliver it?
Read at 341707f; a judge has it. This is on what the page contains, not on whether it is right.
- **Has:** pair averages of all sizes with memory, full tensor, straining and turning, for a gradient even in space; solved for steady shear on small stirred nets.
- **Doesn't give one law yet:** by its own word no way of putting full answers in is forced. Stress off by its own screen: 7 to 10% too low at shear 1/3, 11 to 16% too high at shear 1, both growing on the larger net; 29% too high at shear 2, base numbers only. Its record has averages turning impossible after a sudden start in strong shear, which a path through an eddy may resemble.
- **Missing for form C:** uneven strain, the wall, a solve down to the viscous end below a cut, motion fed through a border and not by a stirrer. And one solve in wave space per path. (I had written that a single number C is enough for small b. Not so: the finer motion is as strongly sheared at any b, so C would have to be that of sheared motion, whatever b is.)

## 4. What may be said about the slope and the border
**Above one eddy.** One steady eddy of height H that has died out above; heights far from viscosity and from the flow's far side; the finer motion in local balance and settled, answering with one fixed number C, one steady profile. Then

    nu_e U' = u*²,   nu_e = C e^(1/3) (b y)^(4/3),   e = u*² U'       ->       U' = u*/(kappa y),   kappa = C^(3/4) b,

so at small b kappa goes as b. More generally any law that sees only the width b y above the eddy gives U' in proportion to u*/(b y), whatever the eddy.
**This is the mixing length, not a new result.** It follows from reading the slope where there is no eddy. Such heights lie between H and H/b, so they exist only for small b; higher up the "finer" motion is larger than the eddy.
**What it settles:** with a fixed border and one eddy, the slope read above it is put in by the border. *Not settled:* b between 1/4 and 1; the slope at and below the eddy.

## 5. What stays open for form C
- **The card's own rule,** kappa as the largest at which the eddy exists, has no border in it and isn't touched. No reason for it is known. With a general law it is a condition on b, not on a "strength", and whether it has a solution isn't shown.
- **A ladder of eddies in a finer medium.** I had written that exact copies fail there by [page.md](page.md), section 3. **They don't by that result:** it is about copies of the whole motion, and here the medium, which isn't a copy, takes the heat. Then eddies carry an even share F of the stress at every height, kappa = lambda/(1 - F), and two numbers are unforced as far as we know: the border b and the ratio of sizes ([two_speeds.md](two_speeds.md): nothing found that forces it, no proof that nothing does).

## 6. The border test
As first written (commit a15bdcd): solve the eddy at two or three strengths of its medium and see whether lambda/(1 - F) stays put. I dropped it, unrun, because one eddy has no share F that is the same at all heights. *For a ladder it makes sense again,* with the ratio of sizes as a second dial: kappa may move by at most 10% when b moves twofold, **and** when the ratio does. Nothing is planned: a ladder of moving eddies has no solver, no cost estimate and no rule for its ratio.

## 7. Withdrawn
"Form C ends as a road to the slope"; "the slope belongs to the finer motion"; "exact copies fail" for ladders; the shift of speed as the integral of F/(kappa y) (for small F it is half or three quarters of that, by the medium); 2% and 11% as the size of the effect below the eddy (they left out the stress across the stream; with it up to 27% in the judge's example).

## 8. Choices
Filter, its shape, its width in proportion to y; b; the height where the slope is read; one eddy or a ladder, and its ratio; family, branch, box; the wall's viscous layer and the far side; C the same whatever the strain; local balance; a settled finer state, and only one; the 10%.
