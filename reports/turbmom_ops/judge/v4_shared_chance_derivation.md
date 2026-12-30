JUDGE REPORT  mode=DERIVATION  item="v4 shared chance"  commit=797696ea5b1e69d9baf7ad7ce5378e3e39d1c583  (Eydna)

VERDICT: UNSOUND as worded (claim 1 as a theorem, the headline "stop here", two sentences in sections 4 and 5). The core is SOUND WITH LIMITS: the settled case, the dial objection to plain restarts, and "no dial-free scheme is in hand, so there is nothing to test".
One-sentence reason: the two stated conditions do not imply that twins end as strangers (counterexample below), and the closure rests on conditions that nobody has shown to hold for one large swirl.

Page = reports/turbmom_ops/push/v4-mean-and-swirls/shared_chance.md. Marks: decides / limits / minor.

FINDINGS (most serious first)

1. [decides, claim 1; s.1] "One lasting state under a given A, and copies that part forget each other" does not give rho -> 0 for twins. Both conditions speak of two copies under the SAME A. The conclusion is about a pair under A and -A. No step joins them.
 Counterexample: a patch made of a chaotic block c that A doesn't touch and a chaotic block y that A drives. Copies under one A from different starts forget each other, and the lasting state is one. Twins started alike keep c identical for ever, so rho stays near c's share.
 Run (two Lorenz-96 blocks of 12, F=8, a=.8, 4000 members, RK4 h=.01, t=15): same A, different starts rho = -.005; twins A/-A started alike rho = .497.
 The missing assumption is that the change from A to -A itself parts the copies, in every part that carries the push (that the pair's two states become independent). It is not stated. The same gap is in the Answer and in s.5. The split "they close in / they part" also leaves out the partial case: part settled, part parting.
 Also unstated: A is treated as given, though in the flow the twins feed it.

2. [decides, claim 6; Answer] The Answer says more than s.1.
 (a) It keeps one condition ("if copies under one A forget each other") and drops "one lasting state", which s.1 itself says is needed (B's case).
 (b) In the other case of s.1 (A alone settles the small swirls), a patch under A and one under -A give the flow's pushes (f = +-1). Those ARE twins run forward, and they then replace N patches. "Twins aren't needed" and "small boxes by twins stop here" pass over this. The stop holds only if A does not settle them.
 (c) That is not shown for the case at hand. free-swirls tried no single large wave (the page says so), and no near-wall case (its own "False if").
 (d) The requirement is 1 - rho <= 2/N, not rho = 0. For small N (N=4 allows .5) a partial share would do. s.1 argues only the asymptotic extreme, under the gap of finding 1.

3. [decides for "closed by hand", s.3] The estimate does not close the window.
 (U_A/u)^2/r^2 against 2/N is right as an order of size, and "too large at large r" follows for N=r^3, or for N=r^2 with speeds growing with size.
 For N=r^2 with like speeds, 1/r^2 against 2/r^2 is undecided: unknown constants settle it, and the page's "of the order of" shows no failure.
 "Then the parting multiplies it" is not sized. My own order argument, not computed: the life of an answer and the parting time are both small-swirl times, so over one life the factor need not depend on r. The marginal case stays marginal.
 It is a Taylor estimate with no constants, not a bound. Taken with 2(c) above: by the condition put to me ("close it by hand, or test inside the window"), it is not closed by hand.

4. [limits, s.4] "So the equations allow shared chance without a dial" carries more than it can.
 The computation's program and log were not kept (rule 7), so nothing can be checked. It is a 12-number Lorenz-96 toy that the page itself calls NOT a flow, so "the equations" are not the flow's. The pairs depend on a chosen window (8 to 15), and on starting guesses I can't see; most tries failed, and at the weaker push the answer was about half.
 It can be reported only as an unverified remark. It supports no statement, positive or negative. Claim 5's "may exist" is as far as it goes.

5. [limits, s.5] "Small swirls settled only by many followed ones cost what computing them costs (few-and-rest)" is not what the source says.
 few-and-rest says that, given q's whole history, computing the settled rest is the full simulation, however few are followed; its followed sets are 58 to 122 numbers, 0.5 to 1% of all. It doesn't treat one patch standing for N, where s.1 says one patch per pattern value is enough. It is also "HINT: one hand, unjudged", which the page doesn't say.
 The next sentence ("as many must be followed as there are") also drops judged conditions of one_for_many: the same linear answer in every patch, and each followed patch feeling A truly. For twins at rho = 0 it is a second-order, linear-model bound.

6. [limits, claim 2; s.1 record] The numbers match free-swirls (.034-.046; .027-.030; 58/82/122). But they are linearised growth rates along the flow's own path, in one net. They show that nearby copies part, not "one lasting state" or "forget entirely", and not parting under one prescribed large swirl.
 The same record shows the rest settling once the smallest-|k| waves (the LARGEST swirls) are followed. So it does not lean one way for "A" until A is said to be much less than those sets. One hand, unjudged.

7. [limits, claim 4; toy] The toy reproduces exactly (run from a copy: identical to the log). verify_logs.py SKIPS it ("no .log").
 - At a=.2 the committed table's error (.091) is as large as the effect, so it cannot show "overshoots, dips and rings". My rerun (same equations, 60000 members, se .026) confirms an early overshoot (.19 against .104). After it, at t = .75 to 1.5, the answer is .08 to .12 (long run .104) while rho is .99 to .83.
 - At a=.8 the overshoot is real (.74 against .43). At t=.75 the answer is .47 and rho .88; at t=1 they are .36 and .68. These rho values are above 1 - 2/N = .5 for N=4.
 So for modest N there are ages with both roughly right, in this toy. The toy supports "nothing in it picks T, and agreement is gone by a few units". It does not support "can't both be had" without the words "for long".
 - Only one restart scheme was run: the second twin copied from a first that always stays under +a. That choice is not listed under Choices. "T is a dial" holds under rule 11 unless physics fixes T; none is offered. That no physics can fix it is not shown. The staggered-ages remark is not computed.

8. [limits, claim 3; s.2] For a linear patch with common and own noise, rho = the common share: right. The rest is a sketch about two options (same neighbour, or own neighbour). Nothing is computed, and other drivers (ones that answer A weakly, or parts that don't answer it, as in finding 1) are not excluded. "No way shown", not "doesn't".

9. [minor, process] Solvor grew the twins (one_for_many) and here stops them. The page rightly says this is no proof; rule 6 bars the grower from declaring the idea dead. Choices omits the restart scheme, the toy's fixed K, forcing and pattern, and the given (not fed-back) A.

WHAT THE RESULT MAY CLAIM (safe wording, with limits)
1. "If the small swirls under A and under -A forget each other even when started alike, twins run forward end as strangers. If A alone settles them, there is no chance of their own, and one patch per value of the pattern, which for f = +-1 is the twins, gives the pushes. Which holds for a large swirl has not been computed; part-and-part is also possible."
2. "In a sheared net without no-slip walls, nearby copies part when nothing, or only the waves constant along the stream, is followed (.027 to .046); they settle when 58 to 122 numbers of the longest waves are followed. A single large wave wasn't tried. One hand, unjudged."
3. "We know no outside driver that gives a wall flow shared chance while keeping the answer and the patch small. Argued, not shown."
4. "Copying one twin onto the other again and again keeps agreement only for a while, and nothing we have fixes the time between starts, so it is a dial. In the toy, agreement is gone within a few time units."
5. "Pairs of true solutions that stay together may exist. A colleague reports some in a toy (program not kept). We know no way to march to them, and their answer isn't shown to be right."
6. "We have no scheme of twins without a dial to put to the test, so no test was run and the work is set aside. This is not a closure: whether one large swirl parts the small ones enough to beat 2/N is open."
STATUS. "Small boxes by twins": set aside for want of a specified dial-free scheme; an untested idea, neither refuted nor supported for any flow. "Small boxes": open, no specified scheme, as the earlier judges left it; this page adds nothing against it.

WHAT IT MAY NOT CLAIM
That twins are shown to fail; that the two stated conditions suffice; that the record shows a single large swirl leaves the small ones parting; that answer and agreement can never both be had; that the equations of a flow allow shared chance without a dial; that few-and-rest shows settled patches cost the full computation; anything about walls, a benchmark row or a mean flow.

NOT CHECKED: Bergdis's computations and counterexamples (no program kept); free-swirls and few-and-rest programs and logs (their pages only; neither is judged); Ada's condition (known to me only from the task); whether a real Navier-Stokes patch has an A-blind part that carries the push (my counterexample is a logical one, not a flow); print literature. No closed file opened, no benchmark row run. Worktree unchanged; my work directory eydna_work removed; no process of others touched.
