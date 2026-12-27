## 12-26, a bench for pair averages between walls, and form 1c on it (Emmeline)
*Final, 27 December. The late checks are judged, with limits.*

**Question.** Does form 1c keep swirls alive in a channel, with the mean flow free to answer? Until now it had only been solved in boxes.

**Reasoning.** Every pair-average closure is a rule for the memory G. Steady state, per wave:

    0 = L R + R L^H + Y + Y^H,   Y = int dtau [F + S R] G^H,   nu U' - <uv> = -y

The sum of tr Y over the waves is zero at every age for any G and R, so each partner sum checks itself.
Form 1c: dG/dtau = (L - h) G, then G -> M G so that what survives of a birth never exceeds what is there now,

    G(t,t') R(t') G(t,t')^H <= R(t)

In a steady state R(t') = R(t), and a program that uses the present R looks right. In motion it isn't: the survivors belong to the R of their birth. I had that wrong first.
A search renews R from held F, S and G. That is not 1c's motion, so its failure says nothing about 1c. Real time does say something, whatever comes: hence the change of road. There a memory cut at 1.5 units may be what is seen, and not 1c, because 1c's memory need not fade. So one run keeps every birth (RT6), and it decides what the sentences may be about.

A steady state can also be sought by Newton. There the program's border (motions below 1e-6 have no memory) makes the balance jump. With R = A A^H no border is needed, and the cap reads (Fitzwilliam, judged sound; known mathematics):

    survivors = the point A K, |K| <= 1, nearest to what linear motion and fading left

that is, the smallest change that keeps the averages at one birth and now possible together. For several births together it says nothing.

**Outcome.** Screen-grade, one coarse net and box, Re_tau 150 (`push/bench/report.md`).
- The bench agrees with a second program within 0.05% on a closure without fading and cap.
- No steady state of 1c was found: "didn't settle", "no answer", "died" by a line. **No answer about 1c.**
- Without the cap (the eighth form) the same search nearly closed, with averages steadily negative. Not settled, so not a result.
- Newton without a border finds a known stirred state in 37 s. On a hard state it wasn't tested: none was made, my time step was too coarse. Never run on the wall.
- Exchange off: swirls take 22 units to be called dead, and their energy first rises.
- Real time of 1c with its memory cut at 1.5 units: `JUDGED`, with limits: swirls last for 20 units, as in the exact equations on the same waves (128 draws on average, one mean flow), but at about 28% more energy. From t = 1, half the step changes it by at most 2.6% in energy and 1.7% in largest <uv>, to t = 17 only; a finer border and births entering whole, two checks that aren't independent, by at most 0.06%, to t = 20, with the same word. With the memory cut at 3 units instead, `JUDGED`, with limits: the same word, within 3.0% to t = 20, the same excess of energy, larger swings at the end; near t = 10 half a step moves energy about as much as this cut does. A run that keeps every birth, to t = 10, agrees with neither: <uv> is off by up to 8.9% and 7.2% (line 5%); `JUDGED`, with limits. So the course of this history depends on the cut. An excess of this size appears at t = 10 there too, so it doesn't need the cut, though around t = 8 the cut makes part of it. No steady state.

**Broke on.** The belief that a steady state can be reached by any road that ends in one. With the cap the road matters. Also: a hold that keeps averages possible by changing R makes energy.

**Taught.**
1. Test a real-time program on states that change; a steady test can't see a wrong birth time.
2. Run the dead control first. It showed that "no answer" and "not dying" are different.
3. Look at a start's stress: <uv> above the wall stress can't be held by any steady mean flow.
4. A guard's refusal is an answer. Asking it in halves is going round it.
5. Check a claim on the equation's own matrices. I tested "a weak motion's memory fades" on random ones; the equation's are singular together, and there it is false.
6. Two cuts of a memory that agree say nothing of what both drop. Only the run that keeps every birth showed it.

**Unsure.** Whether the cap's kink, its border or a repelling state stops the search. What makes 1c's swirls hold more energy than the exact ones.
