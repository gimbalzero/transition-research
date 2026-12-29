# One-line tests for a rule that says how groups of swirls forget (Yrsa, first edition, two rows mended, 29 December 2026, 22:06 UTC)
**Status.** Unjudged. *Mended before the ruling, on Tyra's word (both checked there with small random draws):* M2 needs averages that are the same everywhere or read at places that ride along; in M5 the added swirls must also be independent of each other, since two tied ones push old averages at once. Second sheet of one desk: the first is Tyra's, on the pressure's push (`push/v6-one-particle/tests.md`, branch `claude/v6-one-particle`); same headings, same words. What Ada's kit already runs isn't repeated (`push/test-kit/`: weak exchange, 100 nets, damped and fed swirls, rides, equal energies): **run the kit too.** Anybody who thinks a row wrongs their form: say so, and the row is looked at before the form.
Swirls u_a, du_a/dt = L u + sum A_a u_j u_k + stirring; L is all linear motion (viscosity, mean gradient, pressure, no slip). For a trio a, j, k: sum of the three A is 0, X = u_a u_j u_k, T = <X>, the **exchange**. R = pair averages. The *rule* gives T, or a memory from which T follows.
**Three kinds of form.** *Every state.* *Stated starts.* *Settled.* A form says which it is before anything is run.
**How a result reads.** *Fails:* the form as written breaks an identity on states it itself offers. *Can't be tried:* it doesn't give the object. *Doesn't apply:* the conditions exclude every state it offers. *Can't tell:* couldn't be finished. *Passes:* worth little. No row speaks about the idea behind a form.

## A. For any form
| # | Test | Conditions |
|---|---|---|
| M1 | **One expression for both sides.** What each swirl of a trio gains through it is 2 A T with one and the same T: the three gains add to zero, trio by trio, at every moment | none |
| M2 | **A common ride of any law.** Give every realisation its own steady uniform speed, drawn from *any* law, lopsided ones too (2 one time in three, -1 otherwise). One-time averages and exchange don't change | averages the same everywhere, *or* read at places that ride along; no walls, or walls riding too; stirring white in time or riding; no rotation |
| M3 | **Strength of the coupling.** Multiply all A by c: the same rule must give R/c² and T/c³, at the same times. Catches any time, size or strength put in by hand | stirring power divided by c² as well |

## B. Under conditions
| # | Test | Conditions | Binds |
|---|---|---|---|
| M4 | **Bend and unbend.** Deform the fluid by a uniform gradient G(t), then run the same path backwards, G reversed and in reverse order, all much faster than swirls turn over and than viscosity acts on the squeezed waves. In that limit every average is back, exchange included, and goes on as if nothing had happened. An age made of accumulated strain says the memory is gone | no walls; homogeneous | every state |
| M5 | **Strangers added at an instant.** Add swirls of zero mean, independent of those present *and of each other*. At that instant the rate of change of every average among the old swirls, T included, is unchanged | none | every state |
| M6 | **A trio by itself.** With one trio only, dT/dt = (L on the three legs) T + A_a <u_j² u_k²> + A_j <u_a² u_k²> + A_k <u_a² u_j²>. The trio's own members add no loss of T | one trio, means zero | every state |
| M7 | **Weak swirls.** Scale all swirl velocities by e at fixed mean gradient, viscosity and finite time. The trio's memory goes to the linear one, and T/e⁴ to a finite value | start from strangers; no stirring | every state; stated starts if such starts are among them |
| M8 | **The part that never fades.** Two-time average <X(t) X*(t-s)> of a trio with exchange: for late s it goes to \|T\|², not to zero | settled, mixing; form gives this two-time average | settled |

## C. What to print, no tests
- **Unknowns taken against unknowns given,** counted for N swirls. A rule that needs three measured or solved memories to give one saves nothing.
- **What is dropped, summed where it acts,** with its couplings and signs, beside what is kept. Its size entry by entry says little.
- Beside every closeness figure: *pairs with whole memory* and *all energies equal*. Beside every "possible": the *whole table* of averages up to four.
- **Two unstirred swirls beside a third of fixed strength c** (losses d2, d3, couplings A2, A3): they live if A2 A3 c² > d2 d3, else die. A rule that sees only <c²> can't know this: with c drawn afresh from a Gaussian for each realisation some always grow. So no fail; print what the form says.
- Say in which geometry a result holds: endless space, or walls.

## D. First customers
*By hand, one hand, unjudged.* "Can't fail" = follows from how the form is built, so a pass says nothing.

| # | Plain pairs with whole memory (direct interaction, at places) | Kaneda's reading on paths, with shear |
|---|---|---|
| M1 | passes; **can't fail** | to be run by its owner |
| M2 | **fails**: it averages the legs apart, so a ride counts as forgetting (known; judged in `v7_rule_that_divides` and before) | " |
| M3 | passes; **can't fail** (no number in it) | " |
| M4 | passes: linear motion is exact in it | " |
| M5 | passes: new swirls have no past, so their part of the memory integral starts at zero | " |
| M6 | **fails**: every trio's own members damp it, as strangers would | " |
| M7 | passes | " |
| M8 | can't be tried | " |

**Where a row comes from.** M1: examiner on a form that booked exchange twice. M2: a judge on my own false claim. M4, M6: Kolfinna's card. M5: judged on form 1c (`judge/lopsided_memory_derivation.md`). M7: lines of Vigdis. M8: a judge's remark on section 12. Theirs is the thought; the wording is mine.
**Not checked.** A second hand on every row; how much each row overlaps with the kit; small programs (after the judge, for rows a form can't settle by hand).
