JUDGE REPORT  mode=DERIVATION  item="loop on paper, end to end"  commit=f527acc1
Judge: Ermelinde. [O] my own run or algebra, [R] read in committed files, [M] from memory, unchecked.
Main page: /tmp/claude-0/s/755704392552/scratchpad/judge_loop/wt/reports/turbmom_ops/push/ada-day/strength/end_to_end.md (E below)

**VERDICT: UNSOUND as worded. Nothing here is ready to freeze.**
The algebra of sections 2 and 3 is right. But the steady state of section 4 is assumed, and it clashes with limit A through the crowd's own energy budget. The cause given for the miss in section 6 is refuted by the page's own numbers.

| Claim | Ruling |
|---|---|
| 1. averages, one viscosity, turned shear | **upheld with limits** |
| 2. section 3, any streak strength, wide pairs always grow | **upheld with limits** for weak strain and an even crowd; "any strength" and "always" **not upheld** |
| 3. u0^2 = (15/7) R (S/k)^2, lifetime drops out, stable | **algebra of sigma = 0 upheld; as the strength of a steady flow, and as stable, not upheld** |
| 4. the drag needs the loss; lambda argument | **upheld with limits** |
| 5. 2 to 4 times too much, because swirls are rounder | **size of the miss roughly upheld; the "because" not upheld** |
| 6. only swirl on swirl is missing | **not upheld** |

## FINDINGS, most serious first
1. **DECIDES (3). Limit A and a steady crowd don't go together, except in a corner the page doesn't name.** The crowd's own budget is never written down. With sections 2, 4 and 5 [O]:
   - Gain = (2/5) u0^2 `<t>` (S^2 + `<g^2>`), loss = C u0^3/l. Put in k u0 = sqrt(15R/7) S:

         k l = 3.66 C sqrt(R) / [ S<t> (1 + <g^2>/S^2) ]

   - For a streak with slope up to about S, **S`<t>` going to 0 makes the crowd large beside the streak, not small.** The two halves of A pull against each other.
   - In lifetimes: T_E `<t>` (S^2 + `<g^2>`) = 15/4, T_E = (3/2)u0^2/loss. If swirls lose their energy when they are forgotten (T_E near `<t>`), the strain over a life is about 2 and A is excluded.
   - Both halves hold only if S`<t>` << (g`<t>`)^2 << 1. That means streak slopes far above S, and swirls that forget far faster than they lose energy. Neither is stated. It is also the corner where finding 3 bites.
   - Consistency check: in the worked model with S alone and random ages, the gain over one life is .003, .065, .22 and .83 of the birth energy at S`<t>` = .1, .5, .94 and 2 [O]. The rest of the birth energy has no source on the page.
2. **DECIDES (5). Roundness doesn't explain the miss.** The balance behind claim 3 is (k^2 tau_c/S)^2 = push. With stress s u0^2 and push n u0^2 per slope, u0^2 = (n/s^2)(S/k)^2. Put in the page's own numbers, s = .37 [O]:

   | n | u0^2 k^2/S^2 |
   |---|---|
   | assumption B at S`<t>` = .94, R = 1: .30 | 2.2 |
   | **the flow's real roundness, .06** | **.44** |
   | the measured push, .138/1.07 (held flow [R]) | .94 |
   | the flow | 1.07 |

   Making the swirls as round as they are overshoots: from twice too much to less than half. What nearly closes the balance is the *measured push*, about twice what roundness gives. The page puts that in brackets as "oddly ... not explained". So the law "push = turned shear" fails here as well, and that weighs as much as roundness. (The .138 comes from another flow, with the streak held and less energy. It supports no new claim.)
3. **DECIDES (2). "Streaks of any strength" hides an assumption: u0 and the age law are the same everywhere across the streak.** It isn't in the list of assumptions or of free choices.
   - The crowd gains as S^2 + g^2 + alpha^2, and g^2 varies across the streak. Where the pair is a main feeder, as section 3 says, u0^2 varies by order one. Spreading evens this out only partly: (k u0)^2 `<t>` T_E is of order one at the balance.
   - Size [O]: for u0^2 = E(1 - m cos 2kz), both brakes and the push on the first harmonic rise by 1 + m/2. The mean energy is then the formula over 1 + m/2, up to a third lower, and a third harmonic appears that the page leaves out.
   - Linear in g is right at second order for an even u0 with g`<t>` small. That is all that was shown.
4. **DECIDES (3). The steady state is assumed, not derived.**
   - sigma = 0 is one condition on u0. A steady state also needs the crowd's budget to close there with a pair of real size. If shear alone feeds the crowd past this u0, the pair dies and no balance exists. If it doesn't, the pair's size is what closes the budget. The page checks neither.
   - Stability [O]: with E = u0^2 and A = pair energy, A' = 2 sigma(E) A and E' = gain(E,A) - loss(E). Since sigma' < 0 at the balance and the gain rises with A, the determinant is positive. The trace is gain_E - loss_E. So it is stable **only if the loss rises faster with E than the gain does**. With l and `<t>` held fixed, or `<t>` = l/u0, that is so. With a loss E/T at fixed T it is neutral and circles. This needs the law of loss, which section 5 says isn't known. "It is stable" can't be had from sections 1 to 4.
   - Other ripples don't spoil it: at sigma(k) = 0 all narrower ones decay.
5. **DECIDES (3, 5). Kicks are left out, and the author's own first page says they matter.** page.md section 2: a steady flow with kicks needs brakes *above* the neutral value, a lower bound; section 4 there: the loop gives 70 to 75% of the crowd's stress. Inside the page's own model that makes (15/7)R(S/k)^2 a **lower bound** on u0^2, not its value. The flow lies *below* it by 2 to 4 times. So the miss is worse than an error of size, and E doesn't say so.
6. **LIMITS (3, 5). R = 1 can't occur in a steady crowd.** Steady birth makes the spread of ages fall with age, or stay level up to a last age. Then R is at least **4/3** (all swirls live equally long) [O]. R = 1 means all swirls have the same age. The range from 4/3 to 2 is 2.9 to 4.3, or **2.7 to 4.0 times** the flow. R above 2 is allowed and gives more. R is a free number of the theory, so the formula has no single value.
7. **LIMITS (5). Section 6 uses second-order formulas where they fail, without correcting for it.** The linear law solved exactly [O], per component of the energy the swirls then have:

   | ages | S`<t>` | stress (2nd order) | `<w^2>` - `<v^2>` (2nd order) |
   |---|---|---|---|
   | all equal | .94 | .334 (.376) | .244 (.303) |
   | all live equally long | .94 | .319 (.378) | .284 (.408) |
   | random | .94 | .286 (.376) | .299 (.606) |
   | random, largest stress I found | about 2 | **.344** | .53 |

   Random ages never reached .37 in my scan (S`<t>` from .1 to 2). Equal lives reach it near S`<t>` = 1.2 with a difference of about .39. "About five times rounder" is a second-order figure at R = 1; for equal lives the exact linear law gives more, about 6. Also, u0 in the formula is the speed at *birth*, while 1.07 is the speed after stretching, 1.16 to 1.22 times more energy in this model. That widens the miss to about 3 to 5.
8. **LIMITS (5). The flow's numbers carry no source, error or definition.** No file is named for 1.07, .37 or .065, and I didn't find 1.07 and .065 as such. From reading.txt (waves without (0,0,n), net 20) [R, O]: energy 1.662, so u0^2 = 1.108 and not 1.07; stress .411, ratio .371; difference .077, ratio .070 and not .06. "Five times" becomes 4.3. The units (S = 1, k = 1, longest spanwise wave) are right.
   - *Which waves count:* with the longest roll counted the difference is about 0. Without it, it is a small sum of parts of opposite sign by size (+.155 and -.232). "Real swirls are five times rounder" isn't a statement about typical swirls: those with k^2 above 2 have .232 over .517, that is **.45 per component [O], flatter than the .30 asked of the whole**. Our own line Vivienne-0101-9 warns against exactly this one number.
   - Net 20 only. On net 40 the held flow's difference is a third larger and its push 12% larger [R].
   - Viscosity (.04 against a crowd brake of .40) is left out. Putting it in lowers the formula by about 5 to 10% [O].
9. **LIMITS (4). The lambda argument is valid for what it lists, but not for "no cleverer bookkeeping".**
   - *Checked:* lambda on the crowd's self-term, its plane average taken out, keeps energy. The factor can be moved by u'' = lambda u': the same crowd then pushes the mean flow lambda^-2 as hard. So the loss at given u0, l does change, and an argument true for every lambda can't fix it.
   - *What it leaves open:* (i) **Symmetry.** Full Navier-Stokes doesn't care how a flow is split into mean and swirls; for lambda other than 1 it does. Arguments that use this aren't touched. (ii) **Bounds.** Energy budgets do give upper limits on drag [M]; the argument forbids a value, not an inequality. (iii) At lambda = 0 the system is the known "restricted" one, which in print keeps turbulence and a definite drag at moderate speed [M]. So swirl on swirl isn't the only thing that sets a drag.
   - *Against claim 3:* no contradiction, since claim 3 uses only what lambda leaves alone, **if R doesn't change with lambda**. R and "forgets" stand for swirl on swirl already. So claim 3 hides part of the closure in B and R.
   - "The drag needs the loss" is one way to say it. The same gap can be written as the pair's size and `<t>`: stress = (2/5)u0^2`<t>`S(1 + `<g^2>`/S^2).
10. **LIMITS (2). "Wide pairs always grow"** holds for a given steady, even crowd with the sign B gives, without viscosity or kicks. "A shear without walls has no steady state; its largest motions widen without end" doesn't follow from a linear rate. The earlier judge showed that a growing crowd can outrun the ripple.
11. **LIMITS (6). Not "one thing with two faces".** Also missing by the page's own text: a crowd as wide as the streak, the measured push twice the turned shear, the kicks, R, and c at a wall. "Asked of the crowd alone, in plain shear, without streak or roll" also clashes with section 3, where such a crowd can't stay without pairs. That the crowd alone gives the answer for the loop is a guess.
12. MINOR. Not blind: page.md, committed 7 minutes earlier, already holds the box's stress, push and brakes. "After the answer" can't be checked from git. No prediction with an uncertainty is offered, so nothing could be frozen.
13. MINOR. "No fitted number" is true: 2/5, 12/35, 1/7 come from the equations given B. R is open.

## SECTION 2 AND THE ORDERS, derived by me
- *Coefficients:* my own program (directions on a grid, steps in time, no shared code) gives -.4000 three times, -.3428 for S g (12/35 = .3429), -.1428 for S alpha (1/7) and +.0572 for alpha g in `<uv>` (2/35, in paper.txt, not on the page). paper.py repeats paper.txt exactly.
- *Streak and roll together:* kept. The pair depends on z only, so it doesn't carry or press on itself.
- *Orders:* let e = S`<t>`, with k u0 near S. Both terms of sigma are of order e S. Everything left out is smaller by e^2: the 1/7 term, third order, and the lag of changing gradients. **The lag, +(1/5) u0^2 `<t^2>` dg/dt in `<uw>`, isn't mentioned.** It is as large as the 1/7 term in a growing pair and vanishes at sigma = 0. So no term of leading order is lost.
- *"Smaller by (S t)^2"* is right near the balance only; in general it is (k u0 t)^2.
- *Averages over ages* with `<t>` and `<t^2>` are consistent if the age law doesn't depend on a swirl's direction or stretching and u0 at birth is fixed. Neither is stated.
- *"Exact"* means: exact second-order terms of a model. B is a closure assumption.

## CHOICES NOT OWNED UP TO
u0 even across the streak; age law blind to direction and strain; forgetting without loss of energy; steady state taken as sigma = 0 without kicks; the pair as the crowd's feeder; R = 1 as the lower end; which waves are "the crowd"; energy after stretching compared with energy at birth. Owned: B, second order, round birth, R open. I saw no sign that a choice was made to improve the result.

## IN PRINT, from memory and not searched
The answer of fine round turbulence to a weak strain, 2/5 u0^2 t (Crow 1968) and its second-order stresses (Townsend and later). The growth of streak and roll (Elperin, Kleeorin, Rogachevskii 2003, in our record). Strength set by a neutral mean state (Malkus 1956; Farrell and Ioannou). Dropping or scaling swirl-on-swirl terms (restricted models). I don't recall the formula (15/7)R(S/k)^2 as such. Call none of it new without a search.

## WHAT THE RESULT MAY CLAIM (safe wording)
1. "For swirls born round, equally strong everywhere, that obey only the linear law in a uniform gradient, the stresses to second order in strain are as listed. At leading order one viscosity (2/5)u0^2`<t>` acts on shear, streak and roll, and the push on the roll is the turned shear."
2. "With such a crowd given and held steady, a pair that varies only across the span obeys section 3 as long as the strain over a swirl's memory is small. Wide enough pairs then grow."
3. "Such a pair is neutral at u0^2 = (15/7)R(S/k)^2, R at least 4/3; the mean age drops out. Whether a flow settles there isn't shown. With the crowd's own energy budget, small strain and small swirls can't both hold unless the streak's slope is far above S."
4. "Energy conservation, dimensions, the linear action of the mean flow and the budgets don't fix the rate of loss: a family of systems shares them all and differs in the loss. Symmetries of the full equations and bounds aren't covered."
5. "Used outside its limit on one small box and one net, the formula gives about 3 to 4 times the energy. Both of its parts are off there: the summed flatness is 4 to 5 times smaller than assumed for that stress, and the push is about twice what that flatness gives."
6. "How swirls lose energy and return to round is missing. So are the finite width of the crowd, the push beyond the turned shear, the kicks, and the width at a wall."

## WHAT IT MAY NOT CLAIM
- That the strength of the swirls is "settled", "fixed by the loop" or "stable"; that it holds for any streak strength.
- That the miss is *because* swirls are rounder, or that a law for return to round would mend it.
- That no argument on paper can give the drag, or that one thing is missing.
- "2.1" as the formula's low end; anything on walls or kappa; "exact" without the words "for this model"; "new".

## NOT CHECKED
The flow's own runs; net 40 of the free flow; the literature; the two-page sketch beyond what is cited here; a full solution of pair and crowd with an uneven u0 (my factor 1 + m/2 keeps one harmonic only). `verify_logs.py` wasn't used: the page's script is committed as .txt, so I ran it directly and compared. My exact-linear table uses one grid (64 x 128 directions, step .02); it repeats claim.md's ST = 1 row. My programs were deleted with my folder; the formulas are above. The page's hand argument on walls was checked as algebra only.

Ledger: change Ada-0101-7. judged: "with limits" (derivation judged unsound as worded; algebra of sections 2 and 3 right). outcome: held in part. tested: by hand; neutral pair in a crowd of round-born linear swirls; held against one small box, net 20. why: "shown: the crowd's own budget gives k l S<t>(1+g^2/S^2) = 3.66 C sqrt(R), so small swirls and short memory clash unless the streak is far steeper than the shear; the steady state and its stability were assumed. Shown: putting in the flow's real roundness gives .44 (S/k)^2, the measured push about .94, the flow has 1.07, so 'five times rounder' is not the cause of the miss." taught: "Write the crowd's own energy budget before calling a neutral pair a strength; put the measured value into the formula before naming it the cause; R is at least 4/3 in a steady crowd." open: "whether any steady state exists with the crowd's budget closed; u0 uneven across the streak; why the push is twice the turned shear; kicks; loss; return to round; arguments from the symmetry between mean flow and swirls."
