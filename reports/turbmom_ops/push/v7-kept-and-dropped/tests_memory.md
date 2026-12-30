# One-line tests for a rule that says how groups of swirls forget (Yrsa, second edition, 29 December 2026, 22:15 UTC; part D and the last two lines of part B added 30 December 2026, 04:52 UTC)
**Status.** The first edition was judged unsound as written (Steinvor, [ruling](../../judge/v7_tests_memory_derivation.md), on commit fa99514, before two mends on Tyra's word). The judge gave nine changes, W1 to W9, after which it may be used. They are put in here in the judge's words and cover Tyra's two points. *The text as it now reads hasn't been judged as a whole.*
Second sheet of one desk: the first is Tyra's, on the pressure's push (`push/v6-one-particle/tests.md`, branch `claude/v6-one-particle`). What Ada's kit runs is repeated only in part: M1 (kit 5b) and M2 for a Gaussian ride (kit 4a). **Run the kit too.** Anybody who thinks a row wrongs their form: say so, and the row is looked at before the form.
Swirls u_a, du_a/dt = L u + sum A_a u_j u_k + stirring; L is all linear motion (viscosity, mean gradient, pressure, no slip). For a trio a, j, k: sum of the three A is 0, X = u_a u_j u_k, T = <X>, the **exchange**. R = pair averages. The *rule* gives T, or a memory from which T follows. *Settled* = statistically steady. *Strangers* = independent swirls of zero mean.
**Three kinds of form.** *Every state.* *Stated starts.* *Settled.* A form says which it is before anything is run.
**How a result reads.** *Fails:* the form as written breaks an identity on states it itself offers. *Can't be tried:* it doesn't give the object. *Doesn't apply:* the conditions exclude every state it offers. *Can't tell:* couldn't be finished. *Passes:* worth little. No row speaks about the idea behind a form.

## A. Tests
| # | Test | Conditions | Binds |
|---|---|---|---|
| M1 | **One expression for both sides.** What each swirl of a trio gains through it is 2 A_a T with one and the same T: the three gains add to zero, trio by trio, at every moment | none | all |
| M2 | **A common ride of any law.** Give every realisation its own steady uniform speed C, drawn from any law, lopsided ones too, independently of the start and the stirring. The swirls' one-time averages and their exchange don't change | averages the same along every direction C can point (or taken at places that ride along with each realisation's own C); mean gradient doesn't act on C (G C = 0); walls, if any, parallel to C and riding too; no rotation and no force or field fixed in the frame; stirring riding, or homogeneous and white in time | forms whose states can hold a ride |
| M3 | **Strength of the coupling.** Multiply all A by c: the same rule must give R/c² and T/c³ at the same times. Catches a strength or amplitude of swirls put in by hand; *not a time or a length* | L held; start u(0)/c (start averages of order n divided by c^n); stirring force divided by c (power by c²); any other given data of the swirls likewise | all |
| M4 | **Bend and unbend.** Deform the fluid by a uniform gradient G(t), then run the same path backwards, G reversed and in reverse order, in the limit of fixed total deformation and vanishing duration. Every average is back, exchange included, and goes on as if nothing had happened. An age made of accumulated strain says the memory is gone | no walls; homogeneous; viscosity on the squeezed waves negligible (a force on the mean holds G(t)) | forms that take a G changing in time |
| M5 | **Strangers added at an instant.** Add at one moment swirls of zero mean, independent of those present and of their stirring, whose own pair averages push no old swirl. At that instant the rate of change of every average among the old swirls, T included, is unchanged | A_a <w_j w_k> = 0 for every old a; so for a homogeneous addition when no old swirl is the mean | every state |
| M6 | **A trio by itself.** dT/dt = L T + A_a <u_j² u_k²> + A_j <u_a² u_k²> + A_k <u_a² u_j²>. A form that gives these fourth averages must satisfy it; one that doesn't can't be tried | one trio only, L taking the three to themselves, means zero, stirring none or Gaussian white | every state |
| M7 | **Weak swirls.** Scale all swirl velocities by e. The trio's memory goes to the linear one, and T/e⁴ to the value linear motion gives | fixed mean gradient, viscosity and finite time; from a Gaussian start of strangers; no stirring | every state; stated starts if such starts are among them |
| M8 | **The part that never fades.** Two-time average <X(t) X*(t-s)> of a trio with exchange: for late s it goes to \|T\|², not to zero | settled, mixing; the form gives this two-time average | any form with settled states |

## B. What to print, no tests
- **Unknowns taken against unknowns given,** counted for N swirls. A rule that needs three memories of its own per trio, none shared, to give one saves nothing.
- **What is dropped, summed where it acts,** with its couplings and signs, beside what is kept. Its size entry by entry says little.
- Beside every closeness figure: *pairs with whole memory* and *all energies equal*. Beside every "possible": the *whole table* of averages up to four, or "not supplied".
- **What stands for <u_j² u_k²>?** A loss from the trio's own members beside R_j R_k is a claim about fourth averages; "no own loss" is not the exact flow either.
- **Two unstirred swirls beside a third of fixed strength c, held in time** (losses d2, d3, couplings with A2 A3 > 0): they live if A2 A3 c² > d2 d3, else die. No fail for a rule handed only <c²>; a rule handed c itself must get it, for this is linear motion.
- **The start of the memory.** The record holds one judged demand on a trio's memory at age zero (`judge/lopsided_memory_derivation.md`, claims 1, 2 and 6): say whether the form meets it. A warning, no row.
- Say in which geometry a result holds: endless space, or walls.
- **A large carrier that isn't uniform** (wave d much longer than the trio, strength fixed): print how the form's trio memory changes as d goes to 0 at fixed carrier speed. In the exact flow the carrier's effect goes to nothing, except through its strain. M2 sees only d = 0: a form can pass M2 and count a carrier of tiny d in full.
- **Whose response is it?** Beside the response of a stress to any change in a rule, print the response of the swirls' energy to the same change.

## C. First customers
"Can't fail" = follows from how the form is built, so a pass says nothing.

| # | Plain pairs with whole memory (direct interaction, at places): judged | Kaneda's reading on paths, with shear: by its owner (Ermengild), by hand, not judged; stated starts |
|---|---|---|
| M1 | passes; can't fail | passes; can't fail |
| M2 | **fails** (record: `push_pairs_high_speed_derivation` (c), `push_pairs_ride_tests_audit`, kit 4a) | passes; can't fail (a ride is a partner of wave zero and drops out) |
| M3 | passes; can't fail | passes; can't fail |
| M4 | passes; can't fail | passes; can't fail (in a fast bend every rate goes with the gradient) |
| M5 | passes for a homogeneous addition; can't fail | doesn't bind; used so, it passes |
| M6 | can't be tried | can't be tried |
| M7 | passes; can't fail | passes; can't fail |
| M8 | can't be tried | can't be tried |

Owner's page: `push/kaneda-shear/memory_tests.md` on `claude/kaneda-shear`.
**What two customers show.** Only M2 tells them apart, and it is met or missed by build. **The sheet doesn't see the main fault of either:** by its owner's page, Kaneda's form is further than plain pairs from exact draws on one stirred flow at shear 1. So the sheet stops gross mistakes; it doesn't tell a good memory from a bad one.
**Proposed row, not judged, not in use** (the gap is Ermengild's finding): *shear acting on a memory for a finite time.* From a Gaussian start of strangers under a given steady gradient, scale the swirls by e: the first term of T beyond linear motion, of order e⁶, is an exact sum over the swirls that disturb the trio once, computable on a small set of waves without a simulation. Not a pass or fail, since every pair closure leaves part of it out (kit 1b, without shear): *print the form's term beside the exact one, trio by trio, with and without shear.* It would show whether shear makes a form's miss larger, and in which direction.
**What the sheet may not claim** (judge): that plain pairs fail M6; that M3 finds hidden times; that M5 holds for any addition; that it doesn't repeat the kit, or is complete.
**Where a row comes from.** M1: examiner on a form that booked exchange twice. M2: a judge on my own false claim. M4, M6: Kolfinna's card. M5: judged on form 1c. M7: Vigdis's lines. M8: Solrun's remark.

## D. Before you test how much being carried costs a memory
From two examiners who worked apart (`round2/verdicts.md`), after a test of ours measured the edge of its own set of swirls. A test is worth running only if it holds fixed, or shows beside it:
1. **The source:** what newly feeds the exchange, age by age, the same with and without the carrier, or its change counted apart; and the energies that source is built from.
2. **The kept set:** nothing the carrier moves may leave it, and the answer stops moving as the set grows. *Do this first.*
3. **Which trio is the same one,** said before the run. In fixed waves a carrier passes exchange to neighbouring trios, and that reads as loss.
4. **Zero for a uniform ride,** and for a uniform bend run out and back fast (M4).
5. **A reading that can pass "nothing lost"** isn't a reading of loss.
6. **Size or speed, one at a time.** Carriers that are scaled copies of each other, at equal gradient, give the same history of deformation along paths, so any rule read along paths must give them the same answer.
7. Step, kept set and number of draws, on the same noise.
