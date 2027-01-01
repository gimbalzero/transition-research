JUDGE REPORT  mode=DERIVATION  item=push/what-is-kept-real/page.md (ledger Ada-0101-10)  commit=c9f8c88a  (Amalasuntha, 1 January 2027)
VERDICT: UNSOUND as written. The core is right; four statements have to be corrected.
Equation (1), the wandering, and the sliding symmetry of (2) hold. But "pairs pay on average" is false for (2), F "given its history" has two different readings, "false spring" is shown only for a pattern that stands still, and "fails between zero and one wave" rests on two different flows. The page makes no prediction, so there is nothing to freeze.

Marks: [H] by my own hand, [K] my program, [R] only read, [M] from memory.

RULINGS
| Claim | Ruling |
|---|---|
| 1. Equation (1) | holds, with its conditions unstated |
| 2. True pattern wanders, no steady one is exact | holds for a chaotic flow with one long-time state; needs four conditions |
| 3. One-loop Sig misses part of dF/dU; false spring or push | the gap is real, shown on a solved model. "False" is fair only where pairs hold a steady pattern. Size in the flow unknown |
| 4. Way 2 | sliding symmetry right; "no number" right, "nothing chosen" not; energy sentence wrong; kicks not well defined as written |
| 5. Border demand | exact as a necessary demand; passing proves little; the claimed failure at 0 to 1 doesn't follow |

FINDINGS
1. [decides] "With the kicks ... pairs pay on average only" (way 2, energy). In (2) they don't pay even on average.
   - In ordinary pairs the long wave is among the departures, and the account closes on average. In (2) it has been taken out. Swirls averaged for a given path of U lose exactly U.F and nothing for U.kick, whose average is positive. [H]
   - One trio U'=xy, x'=-Uy/2, y'=-Ux/2, from U=0 [K, pay.py; at small times also by hand]:
     | t | U^2 gains | real swirls change | swirls averaged for the given U path |
     |---|---|---|---|
     | .2 | +.040 | -.040 | +.0005 |
     | .5 | +.204 | -.204 | +.015 |
   - So (2) as written has a false source of energy at leading order. The page calls it a gap, but describes it as milder than it is.

2. [decides] F "given its history" has two readings with different answers.
   - *Reading A, averaged over copies that share that history.* The history contains dU/dt, so F is the whole real force, no kicks are left, and (2) says nothing. Example: U'=w, w'=-w-gU+noise; given U's path, w is known. [H]
   - *Reading B, swirls driven by a U path laid on from outside* ("pairs around that U"). Then F = -g int e^-(t-s) U ds and the kicks are noise with memory. Only B has content.
   - Mixing them (F by A, kicks by B) counts the brake or the kicks' memory twice. In B alone nothing is counted twice: the brake sits once, in F's dependence on the past. [H]

3. [decides] "This theory fails it between zero and one wave" doesn't follow.
   - "Pairs alone" is a free flow with its own streak. "Pairs with one streak" is Vivienne's run: streak held at a set slope, no roll in it, no kicks. That isn't (2) with one wave; (2) was never solved.
   - The judge's gate on that run already ruled the free-flow number .54 to be "from another flow" (judge/purist_1_around_a_streak_gate.md, finding 4, "DECIDES"). At net 20 the like-for-like companion at s = 0 hasn't been run ("no ratio here is yet beside its companion", result.md). At net 8 it never settled. [R]
   - The page gives neither number nor source.

4. [decides for the wording] "So Sig doesn't cancel L: a false spring or a false push."
   - *What is right.* For a steady pattern a steady small push f on the mean gives dU = G(0) f and also -(Lin + dF/dU) dU = f. So the exact Sig(0) is the whole of -dF/dU on top of L, and it cancels L on dU/dz. In pairs, turning U with Sig and D frozen gives exactly -Sig dU/dz; the change of Sig and D themselves is missing. "First, one-loop part" is correct. [H]
   - *Shown on a model whose truth is known* [K, toy3.py, stepb.py, exact.py]: a'=(1-b)a, b'=-2b+|a|^2+noise (a complex, noise on b only). The true pattern stands exactly still. A small sideways nudge is never forgotten: true G stays level (1.035 and 1.125 at the two noises). Pairs about the mean keep the pattern steady too, but their G on the sliding dies:
     | noise | pairs' (L-Sig) on the sliding motion, half step | rate |
     |---|---|---|
     | .5 | -.0012 | .0009 |
     | 1.5 | -.0119 | .009 |
     It grows about as noise squared. It is a **spring** in every case above the step error; I found no false push. Mean pattern and spread settle, so this isn't a passing effect.
   - *Sign.* If pairs have a settled pattern and the kicks on the sliding aren't zero, G must die there, or the spread would grow without end. So it can only be a spring; a push means no settled pattern. The page leaves open what can be said. [H]
   - *What the page misses.* Its step 2 uses a steady pattern; its step 1 says the truth has none. With wandering the **true** mean answer on the sliding dies too, as the pattern melts. So "(L-Sig) on the sliding isn't zero" is not by itself an error. Same model, noise .05 on all three, pattern started at one place [K, step3.py, wander.py]:
     | t = 54 | true | pairs |
     |---|---|---|
     | mean pattern (start 1.414) | .671 | .615 |
     | sideways spread | .946 | .912 |
     | G, age 27 | .430 | .412 |
     Here pairs let the pattern wander and melt by themselves, within 9%. No false spring is visible.
   - So for the flow there are two open cases: pairs hold a steady pattern (then the spring is false), or they melt it (then way 1 ends in the even state). The page shows neither.

5. [limits] The kicks are not fully named. D must be a two-time average; the page says "strength". Their law (Gaussian or not) is unsaid. With D(t,s) causal and with memory, drawn step by step given the earlier kicks, there is no Ito or Stratonovich question. Shortened to kicks without memory whose size depends on U, there is one. [H]
6. [limits] The page contradicts itself on kicks that depend on U. By (2) D comes "from pairs around that U", so it depends on U. The choices table says such a kick is "the next term", left out.
7. [limits] "The sliding is right at once ... (1) holds for F exactly." True for any rule that doesn't know where z = 0 is, if net and start don't either. But that holds for way 1's F just as well; what differs is that way 2 doesn't use G for that wave. And only the absence of a spring is right: how fast the pattern wanders still comes from pairs' D and F.
8. [limits] Conditions of claim 2 that are not stated. (a) Kicks on the sliding have a non-zero sum over time; exact steady streak solutions and runs started mirror-symmetric are steady with no kicks. (b) One long-time state is reached from any start, and the flow doesn't die. (c) A phase can be named, that is the wave doesn't pass through zero; if it does, the average is even all the same, but "like a drunkard" isn't shown. (d) The mean cross flow is zero, or the pattern is carried. The even average needs only (b). [H] Also: averages taken with each copy slid to a common place are steady and exact; "can't be" covers only averages at fixed places.
9. [limits] Claim 1, what I checked. Uniform shear, sheared-periodic boxes and the crowd's two-time averages all commute with a shift in z, so (1) holds. dF/dU must mean the change after C, G and the whole past have adjusted. In the sheared box "steady" means repeating with the net's period (1.5), and (1) becomes "factor one per period". The pattern must depend on z only: the page starts with U(y,z); a pattern varying in y is carried by the shear and isn't steady there. [H]
10. [limits] (1) and (2) leave out U's own quadratic term. It is zero for U(z) without cross speed [H], not for the sets the last section talks about ("one more wave in U").
11. [limits] The border demand. Exact Navier-Stokes meets it trivially: yes, if everything the swirls do is kept. With only mean force and kicks it is not automatic, and nothing suggests it can be met exactly. "Must not move" has no tolerance. Passing isn't proof: two borders can share an error, and one more weak wave changes little whatever the theory. So "the difference is the closure's own error" is wrong: it is the difference of two errors. "A border that doesn't matter isn't a choice" holds only if none of the borders matters, not one step.
12. [limits] "Mistreats exactly the wave we care for." Shown at most for that wave's sideways part (one of its two phases), not for its strength, which carries the push.
13. [limits] "The equations hold up a streak and roll by themselves" if the even state is unstable. Instability doesn't give a settled pattern. Neither the instability in pairs nor its end is shown.
14. [minor] Quick dismissals. "The waves pairs get wrong: choosing by the result" is right if wrongness is read from flow data; but the page's own point 2 names such a wave without data, so the row is too quick. Ada-0101-4 is quoted fairly ("in that form"), but it tested random signs near the flow's death at net 8, not a living real set with pairs around it. "Needs a number unless the lives separate" is fair.
15. [minor] "Contains Vivienne's run": its swirl part, yes. A held U doesn't obey (2).
16. [minor] The ledger line says "failed ... shown ... and so put a false force on the sliding", entered by the idea's own author. By findings 4 and 13 that isn't shown for the flow.
17. [minor] Farrell & Ioannou 2012 isn't in papers.md under that year; "textbook matter" is marked as memory. I remember the same (Hohenberg and Martin; Baym and Grinstein); nothing looked up.

CHOICES NOT OWNED UP TO: which reading of "given" (2); law and memory of the kicks (5); who pays for them (declared as a gap, wrongly described); U depending on z only; start and place of averaging (fixed places or slid copies). Constants: none found. A standard model, SEEN list, prediction: none needed, as no prediction is made.

WHAT IT MAY CLAIM
- "Shifting a steady pattern U(z) across the span is a neutral motion of the full averaged equations, all swirls adjusting."
- "In a finite box, if the flow forgets its start and the swirls kick the pattern sideways, no steady pattern at a fixed place is the exact long-time average."
- "Pairs' answer G contains only the one-loop part of the swirls' adjustment. Where pairs hold a steady pattern, they therefore put a false spring on its sideways motion; a judge's small model shows one, growing about as noise squared. Its size in the flow isn't known."
- "If a long wave is carried as a real motion, a rule that doesn't know the origin puts no spring on its sliding."
- "Independence of the border is a necessary demand; this theory hasn't been tried against it."

WHAT IT MAY NOT CLAIM
- That way 1 has failed in the flow, or that pairs hold a steady pattern there; "false push"; any size.
- That in (2) pairs pay for the kicks on average; that (2) is complete or leaves nothing chosen but the set of waves.
- That the theory fails the border demand between zero and one wave, or that passing from one to two would show it right.
- That the long wave's strength, or the push, is mistreated because of the sliding.

NOT CHECKED: any run of pairs about a streak; whether the even state is unstable in pairs; the size in the flow; an endless plane; walls; the literature; Vivienne's numbers (read only). My models have three variables and no shear; they show what can happen, not what the flow does. One step halving on the false spring at each of the two noises (at 1.5: -.0103 to -.0119), none on the other parameter sets. A first model with four variables found no settled pattern in pairs; not used. No closed file opened; nothing written outside my folder; nothing committed. At the end `git status` in the shared checkout showed reports/turbmom_ops/papers.md modified; I only read that file, so the change is somebody else's.

Programs and this report: /tmp/claude-0/s/755704392552/scratchpad/judge_kept/

Ledger: Ada-0101-10, change: outcome "no decision"; judged "with limits"; why "shown: sliding a steady pattern U(z) is neutral in the full averaged equations; in a finite box, if the flow forgets its start and is kicked sideways, no steady pattern at a fixed place is exact; pairs' G holds only the one-loop part of the adjustment. A judge's three-variable model with a known steady pattern gives a false spring, growing about as noise squared. Not shown: that pairs hold a steady pattern in the flow (in the same model with kicks on the pattern they melt it, as the truth does, within 9%), nor any size"; happened "Way two has the sliding right, but as written the swirls don't pay for the kicks even on average (judge: one trio), and 'given its history' must mean swirls driven by a laid-on path"; taught "Independence of the border is necessary, not sufficient; not yet tried: the two runs compared were different flows"; open "Does way 1 settle on a pattern or melt; size of the spring; payment for the kicks; their law and memory; one real wave to two; walls; an endless plane"; reason_checked "in full".
