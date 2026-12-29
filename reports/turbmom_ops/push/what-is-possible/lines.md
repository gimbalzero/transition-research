# What do the exact laws allow? A toy test (Ada, 29 December 2026)
**Lines, pushed before any program was written.** The owner agreed to this small test. Ours before: `push/other-foundations/page.md` F1, `ideas/round_3/ladder_candidates.md` no. 4 (neither was run). Judged: averages up to three say nothing beyond the mean and energy balances (`judge/push_exact_laws_pairs_derivation.md`), so averages of four are the first that can. The method is known in print (sum-of-squares bounds); nothing here is claimed as new.

**Question.** Of all lists of averages that obey the exact steady laws, and in which no square averages negative, which carry the least and the most momentum? Do the two ends close in as larger groups are included, and on the true flow?

**Toy.** The nine-wave model of a sheared flow between walls (Moehlis, Faisst, Eckhardt 2004; box 4 pi x 2 pi), mean flow included as a wave, a = (a1..a9), coefficients by quadrature from the published shapes. Plus molecular agitation, needed to have one steady state: noise 2 nu V_i theta on wave i, so that the fluid at rest has energy theta in each. theta is a fluid property and tiny in a real fluid; here 1e-2, 1e-3, 1e-4.
**Quantity.** s = 1 - <a1>: the momentum the swirls carry (0 for smooth flow).
**Degrees.** Averages up to 2, 4, 6 (8 if the solver can). Laws <L phi> = 0 for all products phi of one degree less, and for the power of the energy at the top degree.
**Speeds.** Re = 100 and 400 (the paper's Re).

**Controls, first**
1. Swirl on swirl switched off: the ends must meet at degree 2 on the known answer.
2. One stirred trio with unequal losses, against a long run: the run's answer must lie inside at every degree.
3. The true nine-wave run must lie inside every bracket. If it doesn't, the program is wrong, not the idea.
4. Truth from two starts (smooth, strongly disturbed), two steps; if they disagree after the longest run, the flow has no settled answer there and that cell isn't counted.

**Verdict,** read at the smallest theta with a settled answer, at each Re where the run has s above .05:
- **Closes in:** at degree 6 the width (most less least) is below 20% of the run's s, at both speeds. Then the next step is planned, with a judge.
- **Empty: the idea is dropped as a way to an equation:** at degree 6, at either speed, the least end is below 20% of the run's s, or the most end above 2 times it.
- Anything else: can't tell; degree 8 decides by the same lines if it can be solved, else it stays open.
- A solve counts only if both sides of it agree within 1% of the run's s.

**Known danger, said beforehand.** Smooth flow stands by itself at these speeds. With weak agitation it is left very rarely, so the least end may stick near 0. My guess: that happens, at the small theta.
**Cost.** Unknowns grow as (waves)^degree. Whatever the verdict, the page must say what a wall flow with some hundred waves would need.
**Free choices.** The toy, the box, the two speeds, the form of agitation, the three levels, the lines. None is changed after a number.
