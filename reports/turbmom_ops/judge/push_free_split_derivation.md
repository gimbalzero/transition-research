JUDGE REPORT  mode=DERIVATION  item=push free-split, the freedom to split a flow into mean and swirls  commit=0a89781681027b8c46165d491f9de451fed2d2b6
Judge: Ethelburga. [O] my own algebra or run (toy.py, same folder), [R] read in committed files, [M] from memory, not confirmed.

**VERDICT: UNSOUND as worded; the main negative survives with limits.** Asked in full, the demand does leave only the exact answer. But equation (2) is wrong for the stress, which the page names. The sentence on lambda in section 3 is wrong for one shared crowd. And "in part it says: compute that part" misses at least three partial demands that do narrow closures, one of them forced by a symmetry and free of cost.

| Claim | Ruling |
|---|---|
| 1. equations (1), (2) | **upheld** (factor 1/2 included) for the mean and for total second moments; **not upheld** for the stress or any covariance about the mean |
| 2. uniqueness, (3) | **upheld with limits**: conditions loosely stated, but not needed (finding 4) |
| 3. right without swirls + indifferent to any split = exact | **upheld** for the quantities a closure predicts, Gaussian starts, finite times; its premise is far stronger than the page says |
| 4. section 3 (part; lambda) | **not upheld** as worded |
| 5. DROPPED | **upheld with limits**; the line could hardly have gone the other way |
| 6. strong sentences | three **not upheld** |

## FINDINGS, most serious first
1. **DECIDES (1). Equation (2) is false for the stress.** page.md section 1 says "any average at time t (mean, stress, ...)".
   - (1) and (2) hold for averages linear in the chance law of the flows: mean, total second moment <u u>, higher raw moments, two-time products. The covariance C = <u u> - <u><u> is not linear in it.
   - Correct for it [O]: C(U0,R0) = < C(U0+U', R0-Q) > + Cov_U'( mean(U0+U', R0-Q) ), and for small Q
         dC/dR0 [Q] = (1/2) Q : d^2C/dU0^2 + sum Q_ab (dU/dU0_a)(dU/dU0_b).
   - One-line proof that the page's form fails: at t = 0, C = R0. The left side is Q, the right side of (2) is 0.
   - Toy (4 modes, 2 energy-keeping triads, damping, t = 1.5; miss relative to the left side): mean 7e-4, second moment 2e-3, covariance by (2) **1.1**, covariance with the extra term 2e-3. The small misses are of the size of my difference steps; I didn't refine those further.
   - The stress is what a closure is for. Section 2 survives because it can be argued from mean and total second moment.
2. **DECIDES (4). "Among the rest lambda stays free" is false for the lambda of end_to_end.md section 5.** There lambda multiplies swirl on swirl, with the average over the whole crowd taken out.
   - Once the copies differ in V, the rest has a different mean in each copy. What was swirl on swirl for the whole crowd is then partly mean on swirl inside a copy, with factor 1. So the demand for V alone reaches the rest as well.
   - Toy: V = mode 1, lambda = 1 in the triad holding mode 1, lambda = .5 or 0 in the other (modes 2, 3, 4 only), no start correlation. Miss of (1) in the second moment: **1.1e-2 and 1.8e-2 at t = 1.5**, 1.2e-3 and 2.7e-3 at t = .75, the same with 7 and 9 points per direction. With lambda = 1 everywhere: 4.5e-5 and 2e-9 (9 points), falling with refinement.
   - It is free only if the closure is *defined* as an average over copies, each with its own rest and its own means. Then (1) for V holds by construction. That is a second definition of the closure, and the page doesn't say it changed.
   - "lambda must be 1 wherever a motion of V takes part" is right in general (lambda = .5 on both triads fails, 3.6e-2).
3. **DECIDES (4), limits (5). "In part it says: compute that part" isn't the only reading. Three partial demands are missed:**
   - **A uniform motion, different from copy to copy** (Q at wavenumber zero). Here the equations themselves give the right side of (1): the flow is the same one, carried along. Nothing has to be computed and no V has to be chosen: a symmetry singles it out. At one time it says that even swirls must not notice a random carrying speed. At two times it says <u(k,t) u(-k,s)> takes exactly the factor exp(-k^2 V^2 (t-s)^2/2) [O]. This *narrows* closures that cost less than the flow. It is Kraichnan's test of random carrying, which his direct-interaction theory fails and theories that follow the fluid, or damp by strain, pass [M]. The ledger's open remark on "pairs or Kaneda's theory" points at it; the page doesn't. It doesn't pick *one* closure and doesn't by itself give the loss.
   - **The demand on rates at the start only.** For a closure whose rates depend on mean and covariance now, (2) plus "right without swirls" forces the third cumulant to zero. That is one definite closure, the quasi-normal one, cheaper than the flow. Toy: its miss of (1) falls as t^2 (5e-7 at t = .01, 2e-6 at .02), so the rate meets the demand, and it then fails (1.7e-2 at t = 1.5). It is known to give negative energies [M]. So taken literally, "picks one closure cheaper than the flow" *is* met by this weaker form. It isn't a rescue: stopping at the first instant is itself a choice nothing forces, and the closure breaks the same demand a moment later. For a closure of this kind, restarted at every instant as if Gaussian, demand at all times and "no third cumulant" clash. That is a sharper negative than the page's.
   - **The stress-level statement.** The corrected covariance identity of finding 1 is, for filters in place of copies, the Germano identity. It is in wide use: given a form with one unknown number, it sets that number from the resolved motion, cheaply [M]. It needs a form, a test width and a way of averaging, none of them forced, so it picks no closure by itself. But "it is no source" of a number is too strong inside a given family. In the lambda family too, one small part of the demand already gives lambda = 1. That member is the exact problem, so nothing is saved there.
4. **LIMITS (2, 3). The conclusion is shorter, and its premise heavier, than the page shows.**
   - Put Q = R0 in (1): M = < M(U0+U', 0) >. With "right without swirls" this *is* (3). No uniqueness theorem is needed if the demand is (1) for every Q.
   - From (2) alone one needs: the demand along the path sR0, M twice differentiable in U0, continuous as s goes to 0, and growth in U0 below exp(a|U0|^2). "Bounded growth" stands for all that. The exact averages meet it on a finite net whose nonlinear term keeps energy. For a closure it is an assumption.
   - "Right without swirls" means right for *every* start U0, unstable and turbulent ones included: it already asks for every solution of the equations. A closure right only for laminar or smooth mean flows isn't covered. The page doesn't say so.
   - The page is right that a closure need respect the demand only for what it predicts and at the start: exactness then follows for those quantities at all later times, non-Gaussian ones included. It says nothing of other quantities. Two-time averages fall under the same theorem, so they give no escape from the demand in full.
   - It presupposes a closure defined for any mean flow and any uneven covariance. For a closure written for even turbulence only, most of (1) can't even be asked.
5. **LIMITS (3, 5). For steady flows the demand on the start loses its bite.** The flows wanted are steady. If a closure forgets its start, M no longer depends on U0 or on R0 > 0, and (2) reads 0 = 0 whether the closure is right or wrong [O]. Only the jump to R0 = 0 is left, where "right without swirls" already means the exact long run. In that limit there *is* an M, not exact, that meets (2) for R0 > 0 and is right at R0 = 0: the page's own killing condition, when the long-time limit is taken first. The page takes it last and says it assumes this; it doesn't say how much hangs on the order.
6. **LIMITS (5). Was the line fair?** Partly. Its first half follows at once from Q = R0, so HELD was impossible for the full demand before any work. There is no line for "narrows but doesn't pick", which is what happens. Page and lines come in one commit, so git can't show that the lines came first. The page does say "not a blind forecast". DROPPED is met for the routes the page treats, and my additions don't reverse it.
7. **LIMITS (6). "No approximation can meet it in full" is false as it stands.** Any approximate solver averaged over copies meets (1) for every Q. Toy with one triad deleted: miss of (1) 5e-6, error against the exact flow 2.2e-1. It is true only with "and is right without swirls". For the same reason (2) tests consistency, not truth: passing it isn't evidence that a closure is right. That a breach "says what it can't treat as swirls" is a guess; the page shows no case.
8. **LIMITS (6). "Could an engineer run it?"** No cost is given. "Dearer than today's tools" fits simple mean-flow models, not simulations of the large motions, which engineers do run. In a steady flow a long time average can stand in for many copies. With few motions in V (mean and streaks only) such reduced systems are cheaper than the full flow [M]. Only "no cheaper than computing V" is supported.
9. **LIMITS (4). Two conditions are missing in section 3.** All of V can be moved into the mean only if V and the rest are uncorrelated at the start; otherwise at most the part of V not predictable from the rest can move. And V is free of swirls only *at the start*: the rest feeds it again at once.
10. **MINOR. "That is T0832's picture" isn't right.** T0832 [R]: copies *share* one V-motion, and the shared part then gets 1/M of the variance of its push. Here each copy has its *own* V-motion, and no such loss arises.
11. **MINOR. Ledger line.** Ada-0102-7 says "the change of any average": wrong for the stress (finding 1). "Steady flows at long times" is rightly open.

**Choices.** Owned: Gaussian starts, finite net, one starting time, long times last. Not owned: which quantity carries the demand (raw or about the mean); the demand on finite times and not on rates; splitting by motions only, not by order in R0, by time or by uniform carrying; what "the rest closed" means (finding 2). Gaussian starts aren't essential: for any law of starts the demand in full says "M is linear in the law", with the same end. I saw no fitted number and no sign of a choice made for its result.
**Prediction.** None, so nothing to freeze. The page says so.

## KNOWN ALREADY (all from memory, none confirmed here)
Gaussian averages obeying a heat equation: Price's theorem; Furutsu and Novikov; the smoothing step of Wilson and Polchinski. Exact statistics as a linear equation for the law of flows: Hopf. Random carrying as a test: Kraichnan 1964. Quasi-normal closure and its negative energies: Millionshchikov; Ogura. Splitting the stress between levels: Germano. Claim nothing here as new.

## MAY BE SAID
1. "For Gaussian starts on a finite net, the mean and the total second moments change with the swirls' starting covariance as half their second change with the starting mean flow. The covariance about the mean has one more term."
2. "A closure that gives the right answer for every start without swirls, and doesn't care about any split of the start, is exact at all finite times for the quantities it predicts."
3. "So the demand in full can't choose among approximations that are right without swirls."
4. "Asked for a chosen set of motions, with the rest closed anew in each copy, it says: carry those motions in copies. Nothing found here says which."
5. "Asked for a uniform motion only, it is forced by a symmetry, costs nothing and rules some closures out. It doesn't pick one."
6. "As a source of one closure the idea is dropped, for the forms examined."

## MAY NOT BE SAID
- That (2) holds for the stress, or for "any average".
- That lambda stays free among the rest when one crowd serves all copies.
- "No approximation can meet it in full" without "and is right without swirls"; that passing (2) shows a closure right.
- That the freedom to split can't narrow closures or set any number, or that a partial demand always means computing that part.
- That the result settles steady flows, or that the road is closed.
- "Dearer than today's tools" without saying which tools and at what cost; that this is new.

## NOT CHECKED
The literature (no search). The real equations in a program: my toy has 4 modes, one parameter set, one starting covariance per test. Whether every connected net forces lambda = 1 among the rest (shown by mechanism and one toy). Kaneda's theory or the project's pair closure against any part of the demand. The pages behind T0832 and T0973, not in this worktree at the paths I tried (ledger lines only). `verify_logs.py`: the page has no script or log.

Ledger: change Ada-0102-7. judged: "with limits". outcome: failed (as a source of one closure). happened: "For the mean and total second moments the demand is a heat equation; the covariance about the mean has an extra term. In full, with the right answer for every start without swirls, only the exact average is left. Moving one motion of four into the mean also fixed lambda among the others, unless each copy has its own rest." why: "shown: put the whole covariance into the mean and the exact average is all that's left; partial demands narrow closures but none examined picks one that keeps the demand." taught: "Say which averages a demand holds for. Parts of it can be forced and free: a uniform motion differing from copy to copy rules closures out. Asked of rates at the start only, it gives the quasi-normal closure, which breaks it a moment later." open: "how far pairs or Kaneda's theory break it, uniform carrying first; the stress-level identity inside a given family; steady flows, where the demand on the start is empty once a closure forgets; closures right only for laminar flows without swirls." reason_checked: "in full". sources: add the stored judge report.
