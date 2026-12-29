# Form C written out whole, with the medium as an unknown law (Ealhswith, 29 December 2026)
**Status:** paper, author's word; to a colleague for faults, then a judge. No run. Asked by Ada. Arithmetic of section 4: `programs/check_border.py`. **Hangs on the owner's word** (packet.md, ruling).

## 1. The equations
u = v + w, v the big eddy with its mean, w the finer motion, by a filter of width D = b y (y the height, b the border). v is steady in a frame of speed c, repeats along the wall with lengths Lx, Lz, and stands on the wall. Far from viscosity, stress u*² even:

    (v - c e_x).grad v + grad P = - div s,     div v = 0,     - <v_x v_y> + < - s_xy > = u*²
    s(x) = Sigma[ gradient of v along the path that leads to x ; D ]        the unknown law

With v = U(y) e_x + eddy, U' = u*/(kappa y). The eddy carries the share F of the stress, the medium 1 - F.
*Physical claims, each could be wrong:* (i) one steady eddy is all there is above the border; (ii) finer motion is settled on what v has done along the path, and nothing else; (iii) the flow sits at an eddy, not at the laminar state of the same equations.
**Another way to draw the line,** without a filter: v = average over all moments with the eddy in the same phase. Exact, and s then holds *all* other motion, larger than the eddy too; the border is the box. It asks more of the law, and nothing in section 4 applies to it. Not followed here.

## 2. What the law must deliver
| | What is needed | Why |
|---|---|---|
| Memory | the gradient along the path over the finer motion's life. Life over the eddy's turning time goes as b^(2/3), so memory drops out only for b well below 1 | the eddy's strain changes along the path |
| Uneven strain | strain that varies over the eddy's size: first correction of relative order b, larger in thin layers of the eddy | D/y = b |
| Pressure | only through s without its even part; the even part goes into P | |
| All directions | full tensor, straining and turning; no part put in as a scalar | the eddy strains differently from the mean |
| Rides and spin | a uniform speed changes nothing; spin enters | |
| Wall | finer motion of size b y at height y feels the wall unless b is well below 1; the viscous layer isn't in the law at all | |
| Backwards | where the finer motion gives energy back, the law must say so, or say it can't | not known for a steady v |

## 3. Does version 2.2 deliver it?
Read: `push/kaneda-shear/page.md` at 341707f, with a judge; so what follows is on what it contains, not on whether it is right.
- **It has:** pair averages of all sizes with their memory, full tensor, straining, turning, uniform rides, for a gradient that is *even* in space. By its own page the equations hold for any gradient and age at the order it works to; solved so far: steady shear, small stirred nets. Its stress there is off by 6 to 16%, by its own screen.
- **Missing for form C:** (a) uneven strain; (b) the wall; (c) motion that lives on strain without stirring, planned there; (d) what enters through the border: in form C the supply at the largest finer size is the eddy's, not a stirrer's; (e) cost: one solve in three-dimensional wave space for *each path*, unless b is so small that the finer motion is nearly round and one number does, nu_e = C e^(1/3) D^(4/3).
- **In that small-b limit** all it has to give is C. Then memory, unevenness and wall drop out together. But claim (i) is then at its weakest: between b y and y there is room for many sizes, and one steady eddy is to be all of them.

## 4. What fixes the finer motion's energy, and the border on paper
**Energy.** By dimensions the finer motion at height y has energy ~ (e D)^(2/3), with e what is handed down through the border per volume and time. In a settled logarithmic layer, averaged along the wall, e = u*² U' = u*³/(kappa y) if little is carried from height to height. So nothing is free but b:

    nu_e = lambda u* y,     lambda = C kappa^(-1/3) b^(4/3)                    (1)
    kappa = lambda / (1 - F(lambda))                                           (2)

(2) is the even stress; F(lambda) comes from solving the eddy in the medium lambda u* y (local, scalar, even along the wall: the small-b form). Two equations for kappa and lambda at given b. *The border is an input unless kappa from (1) and (2) doesn't move with b.*

**What that asks of the eddy.** By (1), b twofold changes lambda by up to 2^(4/3) = 2.5. So kappa stays put only if F(lambda) = 1 - lambda/kappa_0 over that range: the eddy must take over exactly what a thinner medium drops. That is a statement on the eddy alone; **C isn't needed to test it.**
**It is an old question.** Take the eddy's friction with its own medium, C_f ~ kappa², Re ~ 1/(kappa lambda), and C_f ~ Re^(-p). Then ln kappa changes by q = p/(2 - p) per ln lambda, and by 4q/(3 + q) per ln b:
| p | kappa changes, b twofold |
|---|---|
| 1 (all lower families followed far, [published](friction_of_exact_motions.md)); also no eddy at all | 2.0 |
| 0.67, 0.54 (upper families, short ranges near onset) | 1.5, 1.4 |
| 0.19 | **1.10, the line** |
| 0 | 1 |

So the border test is: *does the eddy keep its friction as its medium thins?* The published numbers are for even viscosity between walls, not for a medium that grows with height. They make it likely that the test fails, and don't decide it.

**The other rule for kappa.** Form C as grown said: the medium is as thick as the eddy can bear, lambda = lambda*. Then (2) gives kappa without b, and (1) gives **b as an output**. The border no longer floats; the price is the rule itself, for which no reason is known, and which the examiner parked. One check is then free: b must come out well below 1, or (1) contradicts itself. It needs C, and nothing else from 2.2.

## 5. Lines, fixed now
| | Test | Line | Then |
|---|---|---|---|
| B1, no law needed | one eddy family in the medium lambda u* y, box fixed, lambda and lambda/2.5, starting where the eddy first exists and one step further | kappa(lambda) = lambda/(1 - F) moves by at most a factor 1.13 (q <= 0.107; that is 10% for b twofold): **passes**. By more, in both steps: **the border is an input, form C with a fixed border is out**. No state at lambda/2.5: open | pass: ask for the law. Fail: only the rule "as thick as it can bear" is left, and it needs a reason first |
| B2, only with a cleared C from 2.2 | b from (1) with lambda* | b <= 1/4 (so that b^(2/3) <= 0.4 and b^(4/3) <= 0.16): consistent. Above 1: **out**. Between: the small-b form isn't enough, sections 2 and 3 apply in full | |
| B3 | the box: Lx, Lz each changed by 1.5 | kappa moves by at most 10%, or the box comes out of a condition named beforehand | else the box is an input |
**Order:** B1, then B3, then B2.

## 6. Can the border be tested on paper first?
**In part, and it speaks against the form.** Section 4 turns it into a question on the eddy alone, and all published families followed far enough fail it in the flows they were computed in. It can't be finished on paper: nobody has F(lambda) for an eddy in a medium that grows with height, as far as we have found.
**Cost of B1** (guess, nothing timed): a steady solver to be built; two or three states on two nets, of the order of 10 to 50 core hours in all; above 15 it needs a judged plan. *My advice:* not before a reason is known why one steady eddy should be all there is above the border. A pass of B1 without claim (i) would still leave a coarse simulation with one state in it.

## 7. Choices
| Choice | Forced by |
|---|---|
| filter instead of phase average; its shape | nothing |
| D in proportion to y | no other length far from viscosity; the factor b: nothing, or the rule in section 4 |
| one steady eddy, its family, symmetry | nothing |
| box | nothing yet (B3) |
| small-b form of the law | b well below 1 only |
| e = u*² U' | settled layer, little carrying in height: assumed |
| threshold 10% | the examiner's line, kept |
