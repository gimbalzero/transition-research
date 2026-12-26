## 12-26, is form 1c's program right? A second one, written from the equations alone (Anatole)

**Question.** Emmeline's program follows form 1c in real time in a small channel. A judge had found two faults in it. Does a program by somebody who never saw it give the same numbers?

**Reasoning.** The same equations, other means. The exchange is written on strains, Y = int [2 D* (C C) D + 4 D* (C H) e R] G^H, with C the survivors, H a partner's answer to a strain, D the strain of a motion. The cap is solved through its price:

    M = (1 + Lam)^-1,   Lam >= 0,   Q = R - M S M >= 0,   Lam Q = 0

These conditions prove the least change whatever way M was found, so nobody has to trust a solver. Lines and cases were fixed before the runs; somebody else compared (Casimira).

**Outcome.** `TESTED`: **agree** in the stirred and unstirred small flow (Re_tau 20), in a made-up case where the cap works hard (Re_tau 60, weak swirls), and in the start of the big case (Re_tau 150) at t = 0.4 to 1; at t = 0.2 there the word is "open". Energy within 0.2% everywhere the word is "agree". So the program solves the equation as written, on that net, to those times. Whether the equation is right wasn't asked.

**What broke.** Nothing in the first program. In mine: Newton stalled on 3 of very many maps, seen only because every map is tested; and I read <uv> through too low a polynomial, up to 0.3% off, which Casimira saw first.

**What it taught.**
- *Negative averages can come from the border's rule for births.* With births entering whole, none of my runs has a negative average. When a birth enters as the projector on motions above the border, as in the first program, mine goes negative too, at 1e-5 to 1e-6 of the largest. A motion below the border then loses its share of what the exchange gives. Words on small negative averages need this test first.
- *Weak swirls remember long.* At Re_tau 60 and energy 1 some motions still stand at the cap's limit at age 1.5, so there the last age is part of the answer. Strongly stirred swirls forget long before.
- *A line should be set by the faults it must catch.* 0.2% came from the two old faults; a line of 1% would have missed them. Even so one of them, put back on purpose, read "open" and not "disagree".
- *Pages meant for a second program must hold every definition:* eleven were missing, three would have been read wrongly.
- *A reading error must be measured where numbers are read,* not at the start and the end.

**Closed.** Doubt about the first program on these cases, at the sizes of the lines. **Unsure.** A longer last age, a finer net, later times, faults smaller than the lines.
**Files.** `push/second-program/` (report, numbers, agreement, questions, method), `push/second-program-comparison/`.
