JUDGE REPORT  mode=GATE  item=push/fast-sum/follow/amendment.md, up.py  commit=ffb539e2  (Gawain, 2026-12-26)
**VERDICT: NOT FROZEN.** The way up prescribes E, and E itself turns back as soon as the swirls live on the mean shear. In my small test of exactly that kind the path stops there. The page doesn't mention it. The words can also say "no return" when there were two. The wording below is ready; missing are a path that gets past a turning of E, shown on the test in condition 1, and a short check of that commit.
Own tests on the small flow at Re_tau 20, every solve through the row guard: `t/u1` to `t/u5`.

## Findings
1. [decides] **E isn't a good handle on the way up.** Hand-made flow: swirls feel c times the mean flow (laminar stays stable, slowest rate -0.92). Up from E = 0.01 as in up.py, then the same branch with q given and E free:
   | c | E along the branch as q rises |
   |---|---|
   | 6 | 2.70, 2.82, 2.85, 2.87, 2.93: nearly upright, q doubles while E gains 2% |
   | 9 | 2.84, 3.62, 4.08, **4.11**, 3.85, 3.64 |
   | 12 | 4.28, 5.14, **5.50**, 5.32, 4.78 |

   With E prescribed (tried at c = 6) the search stopped at E = 2.82 "at a jump", on a stretch that is smooth. At c = 9 and 12 no step in E can follow. Weak stirring makes long streaks that hold much energy; stronger swirls hold less. Shear is far stronger at Re_tau 150, so I expect the same there, but that is a guess. Section 2's picture, one q for each E, is assumed, not shown. The failure is safe ("no answer"), but the run would probably cost hours for it.
2. [decides] **A return can be missed, and then a false sentence is allowed.** q is looked at only every 30% in E. Made-up curves with two true zeros: a dip to -0.03 or a narrow one to -0.3 is seen in 1 of 8 positions of the steps. The word is then "no return", and the table allows "this branch doesn't come back to zero stirring".
3. [decides] **One zero can be reported as the other.** The solve at q = 0 may land 35% from its neighbours. The true zero lies between them, since q changes sign there.
4. [decides] **Names.** Any falling return is called "between laminar flow and any stronger one", a third one too (tried). "Between" is a claim about states nobody has looked for. "Not turbulence" is right and stays.
5. [decides] **The jump line doesn't tell a jump from a steep stretch.** On the plain small flow a step of 1.3 already moves the shape by 15.5%. At the smallest step (1.7%) a real jump of 15% passes, while finding 1's smooth stretch is refused at 36%.
6. [limits] **The S-shaped case is a real test, of part of the question.** It crosses two zeros and two turnings of q. I solved states at the turnings themselves (E = 1.526, 0.7003), where the system with q given is singular: 6 and 4 rounds, q right to 5e-4 and 2e-5. But the swirls' states are those of the plain path, q only relabelled. No swirl lives on shear, E can't turn, nothing goes negative.
7. [limits] **Cap at small energy: right.** For a stirring that only gives, exact linear survivors never exceed what is there; fading spoils this only in proportion to E. In my shear cases the first maps came at E = 0.02 to 0.04, the first cuts at 0.06 to 0.11.
8. [limits] **Cap at negative stirring.** q < 0 takes energy from every motion, full or empty, so negative averages are likely, and there the cap can't be met. That spoils the states on the way, not a later state at q = 0 whose own averages are fine: its residual decides. So a neighbour's negative averages don't make a return "not a solution", as the table would have it.
9. [limits] **The box.** Critical Re 5772 is Re_tau 107.4: right. At 150 laminar flow is unstable to kx = 1.02; A, B1 and B2 all leave it out, so no repeat tests this. A state at q = 0 stays a solution in the box. "From laminar flow" describes the way of searching, not how turbulence starts.
10. [limits] After a stop by the guard the program still solves the returns met before. If the first state fails, the same solve is repeated four times unchanged.
11. [minor] Holds: words replay (9 of 9; 15 of 15). Program files of the condition tests and of A.log have the same hash.

## Your seven conditions in b141ded2: met
Texts word for word; 1, 2, 3, 5, 6, 7 are in the code as ruled, 4 in the words. One gap: the second solve to 1e-4 around a turning back was never run on real states. Search 5 never got there. Its word, "no stirred state without the cap; nothing followed", is right and says nothing about form 1c.

## The guard: the run ends
**A stop near a row ends the run, whatever the stirring.** Going on by one more factor means choosing another energy because of the stop. That is what the rule forbids, unread or not, and a stop also tells roughly what the bulk velocity is. Whether a stirred flow should count as near a row at all is a question about the guard. Its keeper may decide it before a run, for every program alike, with its own ruling; not this page, and not after a stop.

## Conditions, for the next version
**1. Test before the start:** "Hand-made flow of `t/u5.py`, c = 9 and 12: the path goes from E = 0.01 past the largest E (about 4.1 and 5.5) to at least three states beyond it, no jump, log committed. The S-shaped case is repeated. A path that prescribes E alone isn't run at Re_tau 150."
**2. Returns:** "At every smallest q above zero and every largest q below zero, the stretch between its two neighbours is gone through again in steps a quarter as long before 'no return' is said. A return counts only if its energy lies between those of the two states around it (where E turns between them: its q = 0 state within 20% in shape of the nearer). Each return is solved before the next step is taken."
**3. Jumps:** "A jump is a step whose change of shape per length of step is over 3 times that of the last solved step, and over 2%. A smooth stretch that is too steep is called 'stopped', not 'at a jump'."
**4. Names:** "First return: 'the first state without stirring met on the way up; not called turbulence; not known to last'. Later ones: 'return 2', 'return 3', with energy and largest <uv>, same rider. No return is called strong, upper, between or turbulent."
**5. Negative averages:** "At the return itself: 'not a solution of form 1c'. Only on the way or at a neighbour: 'reached through states that aren't form 1c's', in the same sentence."
**6. Guard:** "Any stop ends the run at once: no further solve, no other energy, step, border, ages, net or stirring to get past it, and no repeats. The page says 'stopped by the guard' and the last kept E and q; nothing is concluded about the bulk velocity."
**7. Box:** "Every sentence carries: 'in a box that leaves out the wave by which laminar flow is unstable at this speed'."

## What may be said (screen-grade, "in this box, on this net, from this stirring", with condition 7's rider)
| Outcome | May | May not |
|---|---|---|
| A return, settled, no negative average in it, repeats agree | "Form 1c's steady equation has a solution with swirls and no stirring at Re_tau 150, found by following from laminar flow. Whether it lasts isn't known." | turbulence; stable; strong; the only one; right; "swirls arise from laminar flow" |
| The same, repeats missing or different | "One net gave such a state; not repeated" / "depends on net, ages or border" | anything about the form |
| Negative averages in the return | "The program finds a state with negative averages, where the cap can't be met. It isn't a solution of form 1c." | "has a state, but negative"; "has none" |
| No return, condition 2 done, path reached its end | "This program saw no return to zero stirring on this branch up to E = 24." | "form 1c has no steady state with swirls"; "needs stirring" |
| Stopped, jump, E turns, guard, no answer, not finished | "No answer", with E and q of the last kept state | anything about the form |

NOT CHECKED: anything at Re_tau 150, the stability log by replay included; up.py's paths by replay (word tests only; my paths use its solver with my own loop); whether my c-cases have a return to zero; negative averages at q < 0 by a solve; B1. **One check was refused by the session's safety control and dropped:** a scan of made-up bulk numbers to see where the guard stops at Re_tau 150. So how likely a stop is, I can't say. The factor 3, the 2% and the 20% are my choices.
