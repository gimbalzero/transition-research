# Whose memory does the shear stress feel? Paper and trial (Thordis, version 7)
**Status (30 December 03:03 UTC).** *Route (page sections 15.1 to 15.3):* the judged `endless*` programs, decaying swirls in weak sudden shear. *Done:* per-class factors; sum rule exact on both; range, net and step on the totals and class 4-10; one script for the whole run (`map.py.txt`), tested on class 4-10 at the base set. *Waiting:* a judge (Gunnvor) on plan and programs. **The run that counts is not started.** HINT, one hand, unjudged; screen-grade.

## 1. Is it done already?
**Not found**, here or in print: the response of the shear stress to the memory (or strength) of one class of trios. Searched by search summaries only (four searches), so "not found" is weak.
- *Near kin in print.* Which trios move **energy**, and whether that is local: long studied. Distant trios as the main source of small-scale lopsidedness (Yeung & Brasseur; Brasseur & Wei; read only in a search summary). Weak shear in Kaneda's theory, with the shear-stress spectrum going as k^-7/3 and two constants (Ishihara, Yoshida & Kaneda 2002; Yoshida, Ishihara & Kaneda 2003: on our record, not re-read by me). The 2003 work is closure 2 below in the inertial range; it asks nothing about classes.
- *Ours.* Version 2's switch-off runs **removed** classes of exact interactions and mostly could not tell (theory book, section 4). `push/shear-averages/` and `push/memory-sheared/` test whether memory along paths is right in shear, not where it matters. `first_principles/fp29_edqnm_shear.py` solved pair averages in shear on a 3-D net, with one matched constant and the shear left out of the memory.

## 2. The sum rule
"Multiply theta" and "multiply swirl-on-swirl" are two operations. Section 15 names the first and derives the second.

**Right, and stronger than written, for strength.** Multiply the swirl-on-swirl term of every trio by c, c² = lam. Then v = c u obeys the old equation with the same viscosity, shear and box, and c² times the stirring power P. So uv(lam, P) = uv(1, lam P)/lam, exactly, and

    s_all = d ln uv / d ln lam = -1 + m,      m = d ln uv / d ln P  (same viscosity, shear, stirring shape)

- Far from viscosity m = 1/3 and s_all = -2/3: **section 15's number is right.**
- *With viscosity or a finite range* the number is not -2/3 but -1 + m, still exact, and the same program measures m. With no exchange uv goes as P, m = 1, s_all = 0.
- It holds for a pair closure if the factor stands wherever a coupling squared stands: in the exchange, **and** in the forgetting rates.
- The classes' s_c add to s_all.

**Wrong for theta.** Take theta -> lam theta in the exchange, with each closure's forgetting rates computed by its own rule. Far from viscosity the flux is then lam E^(3/2) (rate goes as E^(1/2)), so E goes as lam^(-2/3); the lopsided part's loss rate goes as lam^(2/3); **uv goes as lam^(-4/3), not lam^(-2/3)**. And once the shear stands inside the memory, its part holds theta twice and scales differently from the exact production, so there is **no closure-free sum at all**.

| What is multiplied, for every trio | Sum, far from viscosity |
|---|---|
| A. strength: coupling squared, wherever it stands | -2/3, any pair closure |
| B. theta in the exchange only; rates by their own rule | -4/3 without shear inside the memory; else depends on the closure |
| C. theta in the exchange and inside the rates' equation | -2/3 without shear inside the memory; else depends on the closure |

**What this means for the question.** A measures how much the stress feels a class's *exchange*; B how much it feels the class's *memory*, which is what a memory rule gets wrong. They are different questions and both can be run.

## 3. Equations and the two closures
The equations are the committed ones, not retyped here: `push/kaneda-shear/endless_box.md` (commit f2dc4d75c), section 2, judged sound with limits. Round decaying state and its first-order answer to a sudden uniform shear, in one program per closure:
- **Ordinary pair closure** (`endless_pairs.cpp`, Kraichnan's direct interaction): forgets by its own two-time equations; no number; read at fixed places, so being carried counts as forgetting.
- **Kaneda's form** (`endless.cpp`): memory read along paths, with our scattered part; no number; no cap.

My copies (`form.cpp.txt`, `pairs.cpp.txt`, made by `patch.py.txt`) differ only by factors per class. With all factors 1 they give the originals' <u'^2> and sigma to every printed digit (dk .5, 42 sizes, step .05).

## 4. What "change the memory of a class" does (15.2's B, F, A)
A class is the set of trios whose longest over shortest wave size (labels, so a trio stays in its class) is at most 2, 2 to 4, 4 to 10, or above 10; a tie counts half each way. The factor is the trio's, so it stands on all three legs.

| | Kaneda's form | Pair closure |
|---|---|---|
| **B**, exchange at equal times | the trio average T in dR/dt (X) | memory kernel and source in dR/dt only |
| **F**, where memories fade | h, S, Z in the equation of the answer G | both kernels in the equations of G(t,s) and C(t,s), s < t and at the first step off the diagonal |
| **A**, strength | both | both |

| Identity | B | F | A |
|---|---|---|---|
| energy exchange adds to zero, trio by trio | kept | untouched | kept |
| sigma_lam(t; U0) = sigma_1(t; lam U0)/lam | no | no | **exact** |
| s_B + s_F = s_A | to first order in e, class by class | | |
| C = G R stays one relation at all times (equipartition, fading) | Kaneda: by construction | Kaneda: by construction | yes |
| pair closure: two-time and equal-time averages belong to one field | **broken at order e** | **broken at order e** | kept (to rounding of the model) |

**The one thing B and F break.** In the pair closure R(t) and C(t,s) are separate unknowns. Its guarantee of possible averages rests on the same kernels standing in both. With B or F the slope of C(t,t) is no longer twice that of C(t,s) at s = t, so |C(t,s)|² <= R(t)R(s) is no longer guaranteed. At e = .1 the runs' lowest energy stayed positive (the programs print no more than that). Kaneda's form has C = G R and no such seam, but it never had the guarantee.

*Answer to 15.1's question* (can "forgetting only" be written without breaking the closure's identities?): energy, yes; possible two-time averages in the pair closure, not by any guarantee.

## 5. Trial (dk .5, 42 sizes, step .05, nu .03, start k² exp(-2k²/9); e = ±.1, central)
**Sum rule, A with all classes.** Right side from a start with lam times the energy, lam = 1.1 and .9: equal to the six printed figures, both programs, all five grids tried (largest difference 5e-6, print rounding). Energy balance: exchange sum over what is turned over 1e-15 to 7e-15, with factors on too.

| All classes at once, d ln sigma / d ln(1+e) | B | F | A | B+F-A |
|---|---|---|---|---|
| Kaneda's form, t = .8 | -.238 | +.041 | -.197 | .0000 |
| Kaneda's form, t = 1.6 | -.656 | +.209 | -.448 | .0013 |
| pair closure, t = .8 | -.241 | +.052 | -.189 | .0001 |
| pair closure, t = 1.6 | -.581 | +.209 | -.373 | .0015 |

So at t = .8 F's total is below .1 and, by 15.2, gets no words there.

| Class 4 to 10 only | B | F | A |
|---|---|---|---|
| Kaneda, .8 / 1.6 | -.0018 / -.0094 | +.0004 / +.0036 | -.0013 / -.0059 |
| pairs, .8 / 1.6 | -.0025 / -.0082 | +.0020 / +.0105 | -.0005 / +.0023 |

**Cost.** One run: form 22 s, pairs 8 s (one core). 56 sizes: 50 s, 19 s. 84 sizes: form 167 s. Step .025: form 88 s, pairs 27 s.
**Range** (42 to 56 sizes): sigma moves in the sixth figure; the totals by less than .0001; class 4-10 by less than .00003.
**Net and step, against the base** (42 sizes to 56; dk .5 to .25 with 84 sizes; step .05 to .025):
| at t = 1.6 | base | range | step | net |
|---|---|---|---|---|
| sigma, Kaneda / pairs | .170842 / .178622 | .170843 / .178622 | .171065 / .178803 | .170817 / .178901 |
| total A, Kaneda / pairs | -.4477 / -.3732 | -.4477 / -.3732 | -.4455 / -.3714 | -.4463 / -.3706 |
| total B, Kaneda / pairs | -.6559 / -.5807 | -.6558 / -.5807 | -.6547 / -.5796 | -.6542 / -.5774 |
| total F, Kaneda / pairs | +.2095 / +.2090 | +.2095 / +.2090 | +.2105 / +.2097 | +.2092 / +.2083 |
| class 4-10 B, Kaneda / pairs | -.0094 / -.0082 | -.0094 / -.0082 | -.0094 / -.0081 | -.0082 / -.0075 |
| class 4-10 F, Kaneda / pairs | +.0036 / +.0105 | +.0035 / +.0105 | +.0035 / +.0105 | +.0037 / +.0111 |

The largest movement of s is .0014 (pairs, A, class 4-10, net): .004 of that total, inside .02. In itself it is large for so small a class (pairs A: +.0023 to +.0037), so a small class's sign or size shouldn't be quoted from one net. Cost of the whole trial, with the parked solver: about 2.5 core hours.

**Seen, to be said before any judge reads a line:** the totals above; class 4 to 10's s; and, printed by the program's W lines, every class's share of exchange (Kaneda, t = 1.6: uv .47, .46, .066, .0007; energy .48, .47, .049, .0004). No other class's s.

## 6. Parked: a stirred, settled solver of my own (screen; not refined further)
`stress.py.txt`: Kaneda's response equation for the round stirred state, then the first-order answer to a uniform shear with the shear acting on the pair averages only (the memory stays round), so **not** memory along paths. At first order the answer is two functions of wavenumber, so it costs a minute. Logs: `check`, `trial`, `plateau`, `err_*` (`err_*` runs stopped where they stood).

- **It works:** round transfer equals the scalar form to 1e-10; a lopsided trio conserves energy to 1e-16; the assembled operator equals a direct 3-D integral of the whole tensor to 0.4% at 8 bins an octave; the strength sum equals -1 + m to five figures.
- **What it shows** (nu = .02): theta-only sum -1.27 to -1.28 against strength -0.659.
- **Traps for any such map.** (1) One sample point per trio cell converges slowly: Kolmogorov's constant 1.60, 1.64, 1.66 as cells are split 1, 2, 3 (Kaneda 1.72), and the one class tried moves from .18 to .155 of the sum. (2) The answer to weak shear has a slow tail from scales larger than the stirred ones: moving the lower end from 1/4 to 1/16 takes that class from .12 to .20. A range must be moved until this stops.
- **Seen:** the values of one class (w 0.1 to 0.25), no other. Shares of |exchange| for all four classes were printed; they move with the grid.

## 7. Choices and what forces them
| Choice | Forced by |
|---|---|
| decaying flow, its start, nu, first order in the shear | the committed programs (15.1); a different flow gives a different map |
| the two closures | what is committed and judged; nothing forces these two, and both put three memories side by side |
| class by longest/shortest of the label sizes, borders 2, 4, 10 | 15.1 and 15.2; labels so that a trio keeps its class (by present size the shear would move trios between classes at first order) |
| a tie counts half each way | nothing; many grid trios sit exactly on a border |
| W: sizes of the net rate of each (k, pair of partners), summed over waves, integrated from 0 to t | nothing: "share of the sum of |exchange|" depends on how the sum is cut and over which times |
| e = ±.1, central difference | 15; one-sided values differ from it by 5 to 7% |
| F in the pair closure includes C's first step off the diagonal | C(t,s) there is where memory begins to fade |


## Lab book entry
### Whose memory does the stress feel: what exactly is multiplied? (Thordis, 30 December 2026)
**Question.** Which single operation on a class of trios has a sum fixed beforehand, so that a map of it can be checked?
**Reasoning.** Multiply swirl-on-swirl by c in every trio: v = c u obeys the old equation with c² times the stirring (or from a start with c² times the energy). So uv(lam, P) = uv(1, lam P)/lam, and in decay sigma_lam(t; U0) = sigma_1(t; lam U0)/lam. Multiply theta instead: the closure's forgetting rates don't carry the factor, and in a settled flow far from viscosity the flux goes as lam E^(3/2), uv as lam^(-4/3), not lam^(-2/3).
**Outcome.** Only strength (A) has an exact sum. Exchange at equal times (B) and fading (F) add to it class by class at first order; neither alone is fixed. Checked on both endless programs to the printed figures.
**Label.** HINT by hand; screen-grade programs; unjudged.
**What broke.** Section 15's "multiply theta" with the sum derived for swirl-on-swirl.
**What it taught.** (1) Name the terms a factor stands on before naming a sum. (2) In the decaying box flow 93% of the exchange is in trios within a ratio of 4: it can say nothing on far trios. (3) B or F alone parts the pair closure's equal-time averages from its two-time ones.
**Not checked.** The map; a second hand on the factors; the pair closure's two-time averages for Cauchy-Schwarz under B or F.
