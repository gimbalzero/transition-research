# One-line tests for a rule that says how groups of swirls forget (third edition, 30 December 2026, 04:59 UTC; Yrsa)
**Status.** The second edition was judged as a whole: *unsound as written, usable after eight changes* (Gyrid, [ruling](../../judge/v7_tests_memory_2_derivation.md); first edition: Steinvor, [ruling](../../judge/v7_tests_memory_derivation.md)). The changes, W-a to W-h, are in, in the judge's words. *May be claimed:* M1, M3, M4, M7 are exact quick checks as worded; M2, M5, M6, M8 with the changes. A pass is worth little.
One of the sheets of the [desk](README.md); the one on the pressure's push is [pressure.md](pressure.md). What Ada's kit runs is repeated only in part: M1 (kit 5b) and M2 for a Gaussian ride (kit 4a). **Run the kit too.** Anybody who thinks a row wrongs their form: say so, and the row is looked at before the form.
Swirls u_a, du_a/dt = L u + sum A_a u_j u_k + stirring; L is all linear motion (viscosity, mean gradient, pressure, no slip). For a trio a, j, k: sum of the three A is 0, X = u_a u_j u_k, T = <X>, the **exchange**. R = pair averages. The *rule* gives T, or a memory from which T follows. *Settled* = statistically steady. *Strangers* = independent swirls of zero mean.
**Three kinds of form.** *Every state.* *Stated starts.* *Settled.* A form says which it is before anything is run.
**How a result reads.** *Fails:* the form as written breaks an identity on states it itself offers. *Can't be tried:* it doesn't give the object. *Doesn't apply:* the conditions exclude every state it offers. *Can't tell:* couldn't be finished. *Passes:* worth little. No row speaks about the idea behind a form.

## A. Tests
| # | Test | Conditions | Binds |
|---|---|---|---|
| M1 | **One expression for both sides.** What each swirl of a trio gains through it is 2 A_a T with one and the same T: the three gains add to zero, trio by trio, at every moment | none | all |
| M2 | **A common ride of any law.** Give every realisation its own steady uniform speed C, drawn from any law, lopsided ones too, independently of the start and the stirring. The one-time averages of all swirls other than the ride, and the exchange among them, don't change. | averages the same along every direction C can point (or taken at places that ride along with each realisation's own C); mean gradient doesn't act on C (G C = 0); walls, if any, parallel to C and riding too; no rotation and no force or field fixed in the frame; stirring riding, or homogeneous and white in time | forms whose states can hold a ride |
| M3 | **Strength of the coupling.** Multiply all A by c: the same rule must give R/c² and T/c³ at the same times. Catches a strength or amplitude of swirls put in by hand; *not a time or a length* | L held; start u(0)/c (start averages of order n divided by c^n); stirring force divided by c (power by c²); any other given data of the swirls likewise | all |
| M4 | **Bend and unbend.** Deform the fluid by a uniform gradient G(t), then run the same path backwards, G reversed and in reverse order, in the limit of fixed total deformation and vanishing duration. Every average is back, exchange included, and goes on as if nothing had happened. An age made of accumulated strain says the memory is gone | no walls; homogeneous; viscosity on the squeezed waves negligible (a force on the mean holds G(t)) | forms that take a G changing in time |
| M5 | **Strangers added at an instant.** Give motion at one moment to swirls that were at rest until then (other members, never more motion in one already moving), of zero mean, independent of those present and of their stirring, whose own pair averages push no old swirl. At that instant the rate of change of every average among the old swirls, T included, is unchanged | the sum over the new swirls of A_a <w_j w_k> is zero for every old a; so for a homogeneous addition when no old swirl is the mean | every state |
| M6 | **A trio by itself.** dT/dt = L T + A_a <u_j² u_k²> + A_j <u_a² u_k²> + A_k <u_a² u_j²>. A form that gives these fourth averages must satisfy it; one that doesn't can't be tried | one trio only, L taking each of the three to itself (L u_a = -d_a u_a, so that L T = -(d_a+d_j+d_k) T), means zero, stirring none or Gaussian white | every state |
| M7 | **Weak swirls.** Scale all swirl velocities by e. The trio's memory goes to the linear one, and T/e⁴ to the value linear motion gives | fixed mean gradient, viscosity and finite time; from a Gaussian start of strangers; no stirring | every state; stated starts if such starts are among them |
| M8 | **The part that never fades.** Two-time average <X(t) X*(t-s)> of a trio with exchange: for late s it goes to \|T\|², not to zero | settled, mixing; the form gives this two-time average; the whole average, not taken about its mean; a response or memory that dies away is not this object | any form with settled states |

## B. What to print, no tests
- **Unknowns taken against unknowns given,** counted for N swirls. A rule that needs three memories of its own per trio, none shared, to give one saves nothing.
- **What is dropped, summed where it acts,** with its couplings and signs, beside what is kept. Its size entry by entry says little.
- Beside every closeness figure: *pairs with whole memory* and *all energies equal*. Beside every "possible": the *whole table* of averages up to four, or "not supplied". And for every trio the line <abc>^4 <= <a² b²> <b² c²> <c² a²>, which the table doesn't hold (added 30 Dec 11:01 UTC; [door](both_ends_door.md), E7, 4).
- **What stands for <u_j² u_k²>?** A loss from the trio's own members beside R_j R_k is a claim about fourth averages; "no own loss" is not the exact flow either.
- **Two unstirred swirls beside a third of fixed strength c, held in time** (losses d2, d3, couplings with A2 A3 > 0): they live if A2 A3 c² > d2 d3, else die. No fail for a rule handed only <c²>; a rule handed c itself must get it, for this is linear motion.
- **The start of the memory.** The record holds one judged demand on a trio's memory at age zero (`judge/lopsided_memory_derivation.md`, claims 1, 2 and 6): say whether the form meets it. A warning, no row.
- Say in which geometry a result holds: endless space, or walls.
- **A large carrier that isn't uniform** (wave d much longer than the trio): print how the form's memory of a trio of fixed waves, and of its sum with the neighbouring trios the carrier joins it to, changes as d goes to 0 at fixed carrier speed and finite time. In the exact flow the one-time exchange at places, or so summed, loses the carrier's effect except through its strain; one trio of fixed waves does not, however small d is. M2 sees only d = 0.
- **Whose response is it?** Beside the response of a stress to any change in a rule, print the response of the swirls' energy to the same change.

## C. First customers
"Can't fail" = follows from how the form is built, so a pass says nothing.

| # | Plain pairs with whole memory (direct interaction, at places): judged | Kaneda's reading on paths, with shear: by its owner (Ermengild), by hand, not judged; stated starts |
|---|---|---|
| M1 | passes; can't fail | passes; can't fail |
| M2 | **fails** (record: `push_pairs_high_speed_derivation` (c), `push_pairs_ride_tests_audit`, kit 4a) | passes, in the endless box; can't fail (a ride is a partner of wave zero and drops out) |
| M3 | passes; can't fail | passes; can't fail |
| M4 | passes; can't fail | passes; can't fail (in a fast bend every rate goes with the gradient) |
| M5 | doesn't apply (stated starts) | doesn't apply (stated starts); used so, it passes |
| M6 | can't be tried | can't be tried |
| M7 | passes; can't fail | passes; can't fail |
| M8 | can't be tried | can't be tried |

Owner's page: `push/kaneda-shear/memory_tests.md` on `claude/kaneda-shear`.
**What two customers show.** Only M2 tells them apart, and it is met or missed by build. The sheet sees the ride fault of plain pairs and no other fault of either. So it stops gross mistakes; it doesn't tell a good memory from a bad one.
**To print, in use since the third edition: shear acting on a memory for a finite time** (the gap is Ermengild's finding; the judge's words). "Print, no pass or fail. A finite set of swirls, a given steady gradient, viscosity stated; Gaussian start of independent zero-mean swirls; no stirring; the start scaled by e. At a fixed time, T = e^4 T4 + e^6 T6 + O(e^8). Print trio by trio the form's T4, T6 and any odd term beside the exact T4, T6, gradient on and off, same set and start. It speaks of weak swirls, that set and that time only. One pair plug misses part of the like correction in settled stirred nets (kit 1b); this start has not been tried. A form that takes no such start: can't be tried." *Beside it:* (T/e^4 less its linear value) falls as e^2, never as e. A memory whose clock is a speed read from the start fails this and passes M7. No program for the e^6 term exists yet.
**What the sheet may not claim** (judge): that plain pairs fail M6; that M3 finds hidden times; that M5 holds for any addition; that it doesn't repeat the kit, or is complete; that a trio of fixed waves is unaffected by a long carrier; that plain pairs pass M5; that every pair closure misses the e^6 term.
**Where a row comes from.** M1: examiner on a form that booked exchange twice. M2: a judge on my own false claim. M4, M6: Kolfinna's card. M5: judged on form 1c. M7: Vigdis's lines. M8: Solrun's remark.

## D. Before you test how much being carried costs a memory
From two examiners who worked apart (`push/v7-kept-and-dropped/round2/verdicts.md`), after a test of ours measured the edge of its own set of swirls. A test is worth running only if it holds fixed, or shows beside it:
1. **The source:** what newly feeds the exchange, age by age, the same with and without the carrier, or its change counted apart; and the energies that source is built from.
2. **The kept set:** nothing the carrier moves may leave it, and the answer stops moving as the set grows. *Do this first.*
3. **Which trio is the same one,** said before the run. In fixed waves a carrier passes exchange to neighbouring trios, and that reads as loss.
4. **Zero for a uniform ride,** and for a uniform bend run out and back fast, under the conditions of M2 and M4.
5. **A reading that can pass "nothing lost"** isn't a reading of loss.
6. **Size and speed go together at equal gradient.** Scaled copies of a carrier, with the same time dependence, give along the carrier's own paths, averaged over places, the same history of velocity gradient; so a rule that reads nothing else must answer them alike. The exact flow need not unless both carriers are much larger than the trio.
7. Step, kept set and number of draws, on the same noise.
