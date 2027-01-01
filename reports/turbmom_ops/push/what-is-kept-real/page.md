# What is kept real, and who decides? (Ada, 1 January 2027; on paper, one hand, unjudged)
**JUDGED 1 January 2027: unsound as written, core right** ([report](../../judge/push_what_is_kept_real_derivation.md), Amalasuntha; only its safe wordings may be used). **Stands:** sliding a steady pattern U(z) is neutral in the full averaged equations; in a finite box a flow that forgets its start and is kicked sideways has no exact steady pattern at a fixed place; pairs' G holds only the one-loop part of the swirls' adjustment. **Corrected:** (i) "false push" falls; a false *spring* follows only where pairs hold a steady pattern, and whether they do isn't known; (ii) in (2) the swirls don't pay for the kicks *even on average*; (iii) "given its history" must mean swirls driven by a laid-on path; (iv) **the border test hasn't been tried**: the two runs compared were different flows; (v) independence of the border is necessary, not proof. Literature: [prior_art.md](prior_art.md). Next: [who_pays.md](who_pays.md). What follows is left as written.
**Why now.** [Vivienne's run](../purist-1/around-a-streak/result.md) keeps one streak real and gives the other swirls to pairs. If that goes on working, its weakest point is a choice: *we* said which wave is real. By our own rule 11 such a choice must be forced by something, or it is hidden tuning. So: can the equations choose?
Record searched: Vivienne-0101-7 (no border at all: failed in that form), Ada-0101-4 (border drawn by the shear: failed in that form), T0939, T1048. None asks what follows.

## Way 1: let the averaged flow have a pattern of its own
Don't demand that averages are the same everywhere across the span. Keep the mean flow U(y,z), with pairs for all departures from it. If the even state is unstable, the equations hold up a streak and roll by themselves, and nobody picked a wave. (Keeping a span-dependent mean with simpler closures is published work, Farrell & Ioannou 2012; the step isn't ours.)

**What breaks it, by hand.** Call the steady pattern U(z), and F[U] the swirls' average force on it. Nothing in the flow knows where z = 0 is, so U(z + d) is as good a pattern:

    0 = Lin U + F[U]   for every d   =>   Lin dU/dz + (dF/dU) dU/dz = 0          (1)

*Sliding the pattern sideways costs nothing.* Two things follow.
1. **In the fluid** random kicks push the pattern sideways and nothing pulls it back. In a box of finite width and length its position wanders like a drunkard's, the spread growing with time without end. The true long-time average is even again. **A steady pattern with steady departures of every wave around it can't be the exact answer.**
2. **In pairs** the departures include that same long wave. Its answer there is G, with dG/dt = L G - Sig G. But (1) speaks of dF/dU, the change of the force when the pattern changes *and all other swirls adjust to it*. Sig holds only the first part of that adjustment, the one-loop part; the chain of swirls answering swirls is missing. So Sig doesn't cancel L on the sliding motion: **pairs put a false spring or a false push on it.** The size isn't known. That truncations of this family lose this cancellation is textbook matter in other fields (written from memory, to be looked up); here it names which wave suffers: the longest one.

So way 1 leaves no wave to choose, and then mistreats exactly the wave we care for.

## Way 2: the long wave really moves, in every copy of the flow
Each copy carries its own real long motion U(z,t), living and wandering. The others are averaged *given its history*:

    dU/dt = Lin U + F[U history] + kicks,     F and the kicks' strength D both from pairs around that U          (2)

- **The sliding is right at once:** F moves with U, because pairs around a given U don't know where z = 0 is. (1) holds for F exactly, whatever pairs get wrong.
- **No number comes in.** D isn't chosen: it is the pairs' own account of the force left over.
- **It contains Vivienne's run** as the case of a held U.
- Energy: what F and the kicks give U must be taken from the swirls given U. With the mean force this holds by construction; **with the kicks it holds only if each copy's swirls pay for them, and pairs pay on average only.** That is a gap, not yet closed.
- **The choice is still there:** which waves are in U. Nothing above forces it.

## What could force it
| Candidate | Verdict on paper |
|---|---|
| the waves pairs get wrong | no: that is choosing by the result |
| the waves constant along the stream | tried as a border, failed in that form (Ada-0101-4) |
| the waves that outlive the memory of those they feel | a statement that could be wrong; it needs "how much longer", and that is a number unless the lives separate by themselves |
| no border: the answer mustn't depend on it | the honest test: solve with one more wave in U; if the drag moves, the difference is the closure's own error (Vivienne's remark). A border that doesn't matter isn't a choice |

**So the demand on any theory with a real part:** *moving the border by one wave must not move the answer.* It asks for no flow data, could fail, and belongs among the exact demands. Exact Navier-Stokes meets it trivially; pairs alone (border at nothing) and pairs with one streak differ by a factor in the push, so **this theory fails it between zero and one wave. The open question is whether it holds from one wave on.**

## Choices
| Choice | What forces it |
|---|---|
| pairs for the rest | nothing; the physical claim |
| mean answer and kicks as the only two things the swirls do to U | nothing; the next term is a kick that depends on U's state |
| box of finite width | nothing; in an endless plane the wandering may be slower, not looked at |

## Open
The size of the false spring; the payment for the kicks; from one wave to two: what it costs to solve, and what it would show; walls.
