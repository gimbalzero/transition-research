# Who pays for the kicks? Way two: keep the crowd as real motion (Theophanu, 1 January 2027; unjudged, screen-grade)
**JUDGED: unsound as printed, core right** ([report](../../../judge/push_who_pays_derivation.md), Bertrada). The printed equations leak with two real waves (dU lacks the crowd's push in those trios); by the words, one factor for all three members, energy holds. The strength th is free and moves the answer. The no-go is stated too widely.
## In plain words
A kick on the long wave is the chance part of a few swirls. The bill closes only if the SAME swirls that give it pay it, and nothing tops them up afterwards. So: carry one drawn crowd, exactly one; let every exchange with the long wave be the
real one; replace only what crowd swirls do to each other by chance couplings that cannot create energy. Energy then closes in every copy. The price: as many unknowns as the flow itself, and only a Markov (short-memory) closure for the crowd.
## The rule (form C). u = U (waves kept) + v (crowd), ONE drawn v per copy of the flow
    dU/dt = Lin U + N(U,U) + P_U N(v,v)                                              exact
    dv    = [Lin v + N(U,v) + N(v,U) + P_v N(U,U)] dt                                exact
            + sum over trios (k,p,q) wholly in the crowd:  sqrt(2 th_kpq) M_kpq v_p v_q o dW_kpq
dW_kpq: one real white noise per trio, shared by its three members, independent between trios; "o" = Stratonovich (its drift is the crowd's loss, so loss and kick are one object). th = age of the trio, from the crowd's own damping. Smallest flow: U' = xy, x' = -Uy/2, y' = -Ux/2.
No crowd-crowd trio: **the rule there is the three equations themselves.** For pairs (x_i,y_i) on one U, with no trio among them, also the truth.
## What is shown
| Demand | Result |
|---|---|
| (a) energy | Each crowd trio's real factor multiplies all three members, so its own sum rule holds: dE = 0 from it, for every draw and any th >= 0. The rest is Navier-Stokes. **Exact in every copy** (viscosity: the true loss). closes.py: 30 noisy trios, drift 3e-12 of 9 |
| (b) sliding | w real, attached to wave triads with k+p+q=0: sliding U and v together multiplies each term by one phase. **Exact in every copy**, so no spring for any th |
| (c) squares, number | v are real numbers: no square can be negative. Copies of the crowd: one (below). No constant IF th is self-consistent; see choices |
| (d) U one of many | U feels N partners at 1/sqrt(N) each. As N grows: U' = kick (their drawn start and crowd noise) - memory(U), paid by them: ordinary pairs. N pairs, no crowd trios: account exact at every N; large N gives U' = eta - s^2 int U. With crowd trios this is Markov pairs, NOT Kraichnan's memory closure (guess, not derived) |
| (e) "given its history" | Neither reading. No conditional average is taken: U and one crowd move together. An average enters only th, and th cannot touch the energy |

**One crowd, not more (shown).** Any store larger than the flow's own crowd that sets the level the crowd relaxes to gives back what U took. Form B below, from U=0, s=1: **total energy gains +1.01 +- .03**, that is the whole of U's own energy (N=4, 40000 copies,
two steps; N=20 agrees, +-.2). By hand: D = crowd energy - start obeys D' = -2 mu D - 2Uf + noise; at rest <D>=0 while <U^2>=s^2.
**No-go for the light version (proven).** If the crowd is known only by averages and U gets a Gaussian kick whose law does not look at this copy's remaining swirl energy, then |U|^2 exceeds all there is in some copies.
Energy per copy then forces a negative swirl energy. So: either the kick's size vanishes as its payers run out, or the payers are drawn.
## Forms tried (6)
| Form | Outcome |
|---|---|
| A. M copies of the swirls on one U, coupling 1/sqrt(M) (random-coupling bath); work of F and of the kick charged to them | U + bath exact per copy. But it is ordinary pairs for U: response LINEAR in U, and the bill exceeds one crowd: trio at t=1.57, a swirl's square < 0 in 16% of copies; <U^2> 1.00, truth .56 |
| B. One drawn crowd, loss and noise (Langevin) at the level of twins under a laid-on U | leaks: +1.01 of <U^2>=1.0. The judge's hole in another place |
| B'. Same, level = this crowd's own shell energy | closes on average only: N=20, spread over copies 26 at t=4, 73 at t=16 (a random walk, no restoring). Cheap: cost linear in waves |
| C. Chance couplings, one crowd (above) | closes per copy; cost and memory below |
| D. Identical pairs: draw only the 2x2 strength matrix Q = (1/N) sum z z+ (Wishart, N = count of partners); swirls given U are M Q M+ | equals C without crowd trios to 5e-15, energy to 2e-14, Q >= 0. "Drawn copies of the strengths", exact. Only for partners with identical couplings: not a real flow |
| E. Rescale the crowd each step to restore the energy (of B') | dropped unrun: nothing forces who is rescaled |
## What broke, and what is weak
- **Cost.** One noise per crowd trio cannot use fast transforms: about N^2 per step for N waves, above the flow's own simulation (N log N). The rule as it stands saves nothing; it is a statement of who pays, not yet a way to compute.
- **Memory.** White couplings drop the crowd's memory (rule 11 asks for it whole). Coloured w(t) keeps energy per copy the same way, but its averages are not then pairs' closure (vertex terms; not derived). Frozen w with one copy likewise (T0733).
- **Riding.** Large crowd swirls no longer carry small ones exactly (chance factors break it inside the crowd; U's carrying stays exact). Self-consistent th built from loss rates includes sweeping: expect the -3/2 spectrum, not -5/3 (memory, not checked).
- **Averages.** That C's second moments obey pairs' equations needs many partners (fourth moments factor): guess. At few partners they need not.
- **The trio tests only half.** It has no crowd trio, so it cannot test the closure part at all. No run compares C with truth on a net that has them.
- **Small novelty.** Real long waves with drawn small ones is the restricted / generalised quasilinear line (Thomas, Farrell, Ioannou, Gayme 2014; Marston, Chini, Tobias 2016), chance couplings that keep energy are Kraichnan's Langevin models
  (Leith 1971) and T0763's white process. All from memory, to be looked up.
## Choices
| Choice | What forces it |
|---|---|
| one drawn crowd | energy per copy (shown above) |
| exact couplings wherever U takes part | energy per copy and (d) |
| one factor per trio, Stratonovich | energy per copy |
| the factors real, fixed to wave triads | sliding, reality |
| independent between trios, Gaussian | nothing; the physical claim ("crowd swirls meet as strangers") |
| white in time | nothing; so the averages close |
| th, including the 1 in front of it | **nothing forces it.** Self-consistent 1/(mu_k+mu_p+mu_q) is a Markov assumption, and which average builds mu is free |
| which waves are U | nothing; unchanged from the parent page |
| round Gaussian start of the crowd | nothing (as in the charter) |
## What would kill it
C: on a net with crowd trios and many partners, U's spread or answer further from truth than ordinary pairs. Core ("real kicks from a drawn crowd"): a demand that the crowd be known by averages only AND energy hold per copy with Gaussian kicks is excluded above.
## Surprise it predicts
A long wave's kicks cannot be set independently of it: starve the partners and they die. Trio, U from 0: <U^2> at t=1.57 is .56, where a bath with pairs' fixed kicks gives 1.00. (This is the exact trio, so it tests form A, not C's closure.)
## Open
A memory version whose averages are DIA's with one crowd; a cheap conservative noise (separable factors keeping each trio's sum rule); th with nothing chosen; C against truth on a net; walls; viscosity and forcing checked only by inspection.
