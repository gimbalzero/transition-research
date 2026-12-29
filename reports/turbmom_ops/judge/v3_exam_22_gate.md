# Judge's report: gate of the carrying exam for version 2.2, with the plan for its draws
Stored word for word. Judge: Estrid (fresh, neutral brief). Items: `push/v3-motion/exam_22.md` at e09e76580; `push/v10-gas-of-swirls/yardstick/plan_D.md` at 5d184e17a. The page was mended afterwards.

JUDGE REPORT  mode=GATE  item=exam 2.2 (A) + plan_D (B, 5d184e17a)  commit=e09e76580

VERDICT A: NOT TESTABLE AS WRITTEN
VERDICT B: CLEARED WITH CONDITIONS
One reason: the same draw values can give different verdicts, because the error that sets every band has no defined recipe.
The draws can't start until A is mended.

FINDINGS
1. [decides] The error e is undefined (A §4). "leaving out one draw at a time, plus grid and step" may be a jackknife standard error or the leave-one-out spread. Grid and step have no number, no rule for carrying level errors (.1 to .6%) to rho, and no rule for adding them. e sets L, F and the second six.
2. [decides] A and B contradict. B says "Four draws"; A says 6, or 12. A gives B "how draws are made".
3. [decides] Check (ii) can stop the exam and reads two ways. "Carriers at half the size" plainly means smaller swirls. The cited method (dk .0125) means half the wave number. It also doesn't say whether the comparison run has largest wave 7 or 14, or at which times.
4. [decides] "Claimed one" can say more than the values carry.
 - With A's e=1.5, n=1 (L=4, F=5.5) and rho_ride-1=6%: d_pairs(.8)=6% and d_pairs(1.2)=3.5% give MISS "+" and "claimed one", although d at 1.2 is inside L.
 - The window never uses rho_pairs. Pairs showing no carrying loss, set against draws below 1, can land in it.
5. [decides] Opposite comparative verdicts need no separation. d_form 3.9 and d_pairs 4.1 (L=4) give "keep it in the form and lose it in pairs"; swapped, "refuted". "Said in the report" changes no sentence.
6. [decides] The quantity differs between programs. A defines 1.5<=k<=10. round.cpp (9ba06670c) sums k>=1.5 up to 14. My V=0 pairs run (dk .05, no carriers) has .80% (t=.8) and .65% (t=1.2) of that above 10.
7. [limits] Attribution. The drain (up to 6% at 1.2) is in the deciding quantity, so a form miss may be drain, or the V=0 fault. "The claim is refuted" then exceeds A's own "carrying alone" caveat. NONE SEEN can come from cancellation.
8. [limits] No power floor. NONE SEEN gets easier as e grows, with no cap after 12 draws. If real pairs lose little (Ermengild's made-up flow: about 3% at V=.7), "both fine" is near certain.
9. [limits] Checks without pass lines or consequences: the half step (".2%"), B's V=3 cut and step check (absent from A §5), the second coder (which program, what agreement, what if not).
10. [limits] Seeds aren't fixed, and nothing covers a failed or discarded draw.
11. [limits] The second set is mild but not free. Stopping on a five-degree-of-freedom e favours low estimates, and 2e is then under 95%. The box effect is honestly declared unmeasured but is in no band; |R0-R4| doesn't measure it.
12. [limits] Cost. 9 or 18 core hours plus 2 omits paths (B's estimate is "without paths"), the half-step run and the V=3 check. The program prints neither the k>=1.5 memory nor the 1.5-4, 4-7, 7-10 bands that A lists beside.
13. [limits] Peeking, declared in B: Hallveig saw one small-box pilot value. Torfrida's carriers-alone figures, which A relies on, aren't committed.
14. [minor] "Kohler & Fuchs" isn't marked snippet; papers.md says "search snippet only", authors unverified.
15. [minor] The 6% drain is at 1.2 but is compared with the effect at .8 (drain there: 2.2%). "1+.06" has no time.
16. [minor] The cited method gives humps at mean k² .0577; A's .068 governs (I checked: .0677 to .0679, 32 waves, mean .0677).
17. [minor] Unlisted choices: jackknife form, seeds, ratio of sums, cut 10, half weight at 1.5, the window's upper side, check (ii), start spectrum, viscosity, cut 14.

Teeth: teeth.py and drain.py reproduce their .out files exactly, and the page's table matches. Their limits are stated. They are adequate for choosing V, not as evidence.

No constant of this exam enters an equation by any route I found.

CONDITIONS (all committed before any draw or closure run)
A1. Give e as a formula, with the source and combination of grid and step.
A2. One number of draws in A and B.
A3. Define check (ii): a, b, run settings for both sides, times.
A4. State whether "claimed one" requires |d_pairs(1.2)|>L and uses rho_pairs; make its sentence match.
A5. State what comparative sentences may be said when |rho_form - rho_pairs| is within the error.
A6. Make the closures' and draws' band limits identical.
A7. Every form MISS or NONE SEEN sentence carries drain, V=0 fault and box as unseparated.
A8. Pass line and consequence for the half step, the V=3 check and the second coder.
A9. A change to the form after scoring is recorded with flow D as SEEN.
B1. Fix seeds for all 12, and the rule for a failed draw.
B2. Commit the flow D program and its checks, printing no values.
B3. Recost with paths and checks.

COST CLEARANCE: once the conditions are met and re-judged, 6 draws are cleared, and the second six only under A's e rule, up to 20 core hours in total (draws, checks, closures). Above that it returns. Nothing is cleared now.

WHAT A RESULT MAY CLAIM (after mending): how each closure's band-energy ratio compares with these draws at V=1, this box, t=.8 and 1.2.
WHAT IT MAY NOT CLAIM: A's own "May not be said" list; also cause (paths, carrying) or anything box-free.

NOT CHECKED: published papers (none opened); round.cpp's physics or its agreement with the judged programs; any run with carriers (by instruction); draw cost timing; verify_logs (the exam's scripts have no logs; I diffed outputs); check_repo.
My scratch directory is removed; the worktree is unchanged.
