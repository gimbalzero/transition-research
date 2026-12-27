# The way up from laminar flow: amendment to the route by following, search 6 (Fitzwilliam, 2026-12-26, for a judge)
**Not run at Re_tau 150.** Search 5 (plan.md, b141ded2) ended at its way in: "nothing followed" ([A.log](A.log)). Program: [up.py](up.py), `src/turbmom/v2_follow.py`, one commit with the bench's files; tested on the first user (Re_tau 20) only.

## 1. What broke, and the change
Search 5 began from made-up averages that carry 3 to 12 times the stress the driving can hold; the first round then throws the mean flow off. **Now nothing is made up.** With a weak stirring the state is known: laminar flow, and the averages of its exact linear response. From there the swirls' energy E is raised step by step and the stirring q solved for, as before.
**If the branch comes back to q = 0 at a finite E, that is a state of form 1c without stirring.**
Laminar flow has to be stable for the first state to exist. It is, **in this box**: every wave decays on nets A, B1, B2 (slowest rate -0.12, -0.12, -0.06). Not in general: at kx = 1.02 the flow is unstable above Re_tau 107 ([log](laminar_stability.log)), and the box leaves that wave out.

## 2. Ada's three points
**(1) What to expect, and names.** Laminar flow is stable here, so if swirls live on their own the curve q(E) should rise, turn, fall through zero, run negative, turn again and come back through zero.
| Crossing | Name on the page and in the word |
|---|---|
| first, q falling | "a state between laminar flow and any stronger one, **not turbulence**" |
| second, q rising | "a stronger state" |
Neither name says stable, lasting or right. Between them q < 0: the "stirring" takes energy out in the pattern of Q1. Those states are only the way across; nothing is said of them. The path goes on through q < 0 and ends three solved states after the second crossing, or at E = 24.
**(2) The cap on the way.** It is on from the first state. With a weak stirring it does nothing: the response of a stable flow to a stirring that only gives obeys L R + R L^H <= 0, so survivors never exceed what is there (seen: no cuts in the first 11 states on the small flow). It starts to cut as the exchange grows. Where averages turn negative, most likely at q < 0, the cap's demand can't be met; condition 4 stands: such a state isn't form 1c's. A crossing counts by itself: its word is marked "of the program's extension" if the crossing state or one of its two neighbours has negative averages, not because the path between had them.
**(3) The mean flow in one round.** A round that moves U by more than 30% of its largest value is a failed solve, halved like any other. That is the fault of search 5's start.

## 3. Everything fixed now
| Item | Value |
|---|---|
| Flow, net A, stirring Q1, ages, border | as in plan.md, sections 2 and 3 |
| First state | laminar profile, linear response to Q1, E = 0.01 |
| Step | E times 1.3; R scaled by it, q carried on in a straight line over ln E; a failed step halved in ln E at most 4 times, the count easing by one after each solved step |
| Solved | rate 1e-3 of the supply (|production| + |stirring|), mean flow 1e-3, E 1e-3, all maps certified, at most 25 rounds |
| Failed | any exception, a number not finite, a linear solve leaving over 0.1, U moved by over 30% in a round, R's shape moved by over 20% in a step (then "at a jump") |
| At each crossing | q = 0, E free, from the nearer neighbour, to 1e-4; plan.md's four tenfold lines by the bench's measure; E within 35% of both neighbours (they are 30% apart). Else "no answer there" |
| End | three states after the second crossing; E = 24; or stopped |
| Ruling's conditions | 2, 3, 4, 6 and 7 hold as they stand. Of 1 the words change to those above; turning points are listed, no word rests on them. Of 5: there is no start to halve, so *both* stops of the row guard end the run, and Ada decides |

**The row guard will probably speak.** The way up starts at laminar flow, whose bulk velocity is several times a turbulent one, so Re_b sweeps a wide range at Re_tau 150 and may pass within 2% of a row's. The flow is stirred and is no benchmark flow, but the guard can't know that, and I won't step round it. **Asked of the judge before the run:** if it says "near a row" at a state with q well above zero, does the run end there for good, or may the state be dropped unseen and the path go on from the last kept one by a step fixed now (one factor 1.3 further)? Until ruled, it ends.

## 4. A case with a known answer
On the first user a second stirring c(E) = 6.5 E exp(-(ln(E/1.5)/0.5)²) is hidden beside q. Then q(E) is the plain curve less c(E): S-shaped, known beforehand.
| Test | Result |
|---|---|
| Two zeros known at E = 1.0717 and 1.9779 | found 1.0717 and 1.9780, off by 1e-5 and 3e-5; both settle on all four lines ([up_S.log](up_S.log), [up_known.log](up_known.log)) |
| Whole curve | q off by at most 4e-5 of its largest; both turning points crossed |
| Steps 1.15 for 1.3 | same words, same zeros |
| Forced failure at state 20, stopped, resumed | same word, same turning points ([log](up_S_failure_resumed.log)) |
| Way up against way down, no hidden stirring | at E = 6: q 35.257 and 35.260 up, 35.263 down |
| Words on made-up tracks | 9 of 9 ([log](up_words.log)) |
*What it doesn't show:* a flow that keeps itself alive by its mean shear, negative averages, or many cuts at once (one cut at most here).

## 5. What may be said (screen-grade, "in this box, on this net, from this stirring")
| Outcome | May | May not |
|---|---|---|
| Second return, settled, no negative average there, repeats agree | "Form 1c's steady equation has a solution with swirls and no stirring at Re_tau 150, found by following from laminar flow." | that it lasts, is turbulence, is the only one, is right |
| First return only | the same sentence plus "it lies between laminar flow and any stronger state; no stronger one was reached" | "form 1c keeps turbulence" |
| Repeats missing or different | "one net gave such a state; not repeated" / "depends on net, ages or border" | anything about the form |
| Negative averages at a return | "The program finds a state with negative averages, where the cap can't be met. It isn't a solution of form 1c." | "has a state, but negative"; "has none" |
| No return up to E = 24 | "This branch doesn't come back to zero stirring below E = 24." | "form 1c has no steady state with swirls": a strong state may lie on a branch of its own |
| Stopped, jump, guard, no answer | "No answer", with E and q of the last kept state | anything about the form |

**Repeats:** borders 1e-7 and 1e-8, ages "fine", net B1, each from laminar flow by itself; same words, E at each return within 5%.
**Known when this was written:** A1, V-A1, A2, search 5, the small flow's paths. **Predictions:** no return to zero is as likely as one; if there is a first return, a second follows more often than not; negative averages at q < 0.
**Cost:** search 5 took 3 to 10 minutes a solve from bad starts; here 30 to 60 solves of perhaps 3 minutes: 2 to 4 hours. States saved after each. "Not finished" after 27 December 07:30 UTC.
