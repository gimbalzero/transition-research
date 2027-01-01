# One account: kept waves real, the crowd's own trios by pairs (Ada, 1 January 2027; one hand, unjudged)
**JUDGED: unsound as written, core right** ([report](../../../judge/push_one_account_derivation.md), Wiborg; its wordings bind). The copies do become the rule and energy closes. But crowd swirls in copies with different kept waves lose their common ride (.82 where the flow has .44); the kept waves are *not* the only free choice; the check's lines couldn't fail the idea; the lines and the run came in one commit, and the twin promised beside them was left out (judge: .59, flow .60, rule .79); 'I expect this to mend the push' is withdrawn.
**Searched first:** T0832, T0834, T0952, `average-last` (Theodrada's judged form with its "third group" put back, which that page never computed), `real-above` section 3, `own_answer/`, Ada-0101-4, Ada-0101-11.

## The rule
Waves are split in kept (U) and crowd (v). Many copies of the flow run side by side, **each with its own U and its own drawn v**. N is the true coupling of a trio.

    dU/dt = L U + every trio that touches U, as it is
    dv/dt = L v + every trio that holds a kept wave, as it is  -  int_0^t eta(t,s) v(s) ds + f(t)
    crowd-only trios:  eta = - sum N N G C ,   <f f*> = sum N N* C C                         (pairs)
    C, G: the crowd's two-time averages and answers, **over all copies**, whatever their U

Full memory; no number. The claim in words: *crowd swirls meet each other as strangers; whoever meets a kept wave meets it as it is.*

## Why the account closes: a model whose exact solution this is
Take M copies. Trios with a kept wave stay inside a copy. Each crowd-only trio is joined across copies, v_k(a) with v_p(b), v_q(c), by a random sign s(a,b,c), **the same for its three members**, strength 1/M. As M grows each copy sees exactly the rule above (Kraichnan's argument, the kept waves being spectators in it: claimed, to be checked).
- **Energy:** every joined trio keeps the sum over copies, for any M, any signs. Trios with U are the flow's own. So no hole, no "who pays": the swirls that kick U are drawn and pay themselves; crowd-only pairs pay each other on average over copies.
- **No negative energy:** v are real motions.
- **Sliding:** averages over all copies are the same everywhere along the span, so they can't know where the streak sits. No spring.
- **Equal sharing of energy** is at rest in the model for every M, so in the rule.
- **The two ends are right:** nothing kept: pairs. Everything kept: the flow itself.
- The no-go doesn't bind: kicks aren't blind, and energy in the crowd's own trade is asked on average only.

## What it doesn't do
1. **Which waves are kept is forced by nothing.** It is the one free choice left, and moving the border is the test of the answer, not a repair.
2. Riding: kept waves carry the crowd exactly; crowd swirls carrying each other keep pairs' old fault.
3. **Cost.** v must be drawn, with memory: about (waves) x (past) per copy and step. Cheaper than the flow only if few copies and a coarse crowd do; not shown.
4. It is a way to compute averages with a drawn part, not yet a formula for stress.

## What is already known about its answer (read after writing the rule)
A twin flow with true signs in kept trios and random signs in crowd trios *resembles* this rule (one copy, so strangers meet again):
- lowest speed (.04), 280 waves, longest wave out: keeping all waves constant along the stream gives .52 +- .04 of the energy, keeping none .29 +- .03 (judged with limits). **So at the edge of dying, keeping the streaks would not be enough.**
- at .02 random signs cost nothing measurable there.
- T0834: on small nets with given shear over four fifths of the stress gap stays with streak trios kept.
- Against: Vivienne's held streaks with pairs around them (unjudged) give push .89 and 1.00, brake .79 and .91.
So I expect this rule to mend push and account, **not** the strength at the lowest speeds.

## Lines for the small check (before its run)
Judge Bertrada's net I: U; x1 y1 x2 y2 z; trios (U,x1,y1; 1,-.5,-.5), (U,x2,y2; same), crowd-only (x1,x2,z; 1,1,-2), (y1,y2,z; 1,-.4,-.6). Copies M = 40 and 120, step .02, t to 4.
(1) total energy drifts under 1e-5; (2) round start, all 1: <U^2> stays within .05 or three errors of 1 at M = 120; (3) from U = 0, M = 40 and 120 agree within three errors. Truth and plain sign-scrambling are printed beside it and decide nothing. Missing (1) or (2) kills the page's "why".

## What the small check gave (acc.py.txt, acc.txt)
Lines 1, 2 and 3 held: drift 3e-7; round start .996, .991, .996, 1.009, .996 (+- .02) at M = 120; from U = 0, M = 40 and 120 agree.
Beside the truth, from U = 0: .69, .70, .76, .79 at t = 1 to 4, truth .73, .64, .59, .60. At late times U gets about a third too much: the rule shares energy out evenly where this tiny flow remembers its start. With only two crowd trios that is the case hardest for "strangers"; it decides nothing, but the rule is **not** accurate there.
**Left:** is the "spectators" step sound; the border; the cost; shear and walls.
