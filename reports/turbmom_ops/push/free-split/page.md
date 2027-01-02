# Can the freedom to split a flow into mean and swirls supply the missing number? (Ada, 2 January 2027; paper only; an argument, not a blind forecast)
**JUDGED (Ethelburga, 2 January 2027, [report](../../judge/push_free_split_derivation.md)): UNSOUND as worded; the main negative survives with limits.** Stands: asked in full, with the right answer for *every* start without swirls, the demand leaves only the exact average (put Q = R0 in (1)). Dropped as a source of one closure. Wrong or too strong below:
- **(2) is false for the stress.** It holds for the mean and the total second moment; the covariance about the mean has one more term.
- **"Among the rest lambda stays free" is false** for one crowd shared by all copies: in a 4-mode toy the demand for one motion fixed lambda among the others too.
- **"In part it says: compute that part" misses cases.** A uniform motion differing from copy to copy is forced by symmetry, costs nothing and rules closures out (it picks none). Asked of rates at the start only, the demand gives the quasi-normal closure, which breaks it a moment later. The stress-level identity (Germano, from memory) can set a number inside a given family.
- "No approximation can meet it in full" needs "and is right without swirls": a wrong solver averaged over copies meets it too, so passing is no sign of being right. "Dearer than today's tools" had no cost behind it. Section 3 is not T0832's picture.
- The line's first half was certain before any work, and no line covered "narrows but doesn't pick". Steady flows are not settled.
**Claim (could be wrong).** The equations don't care which part of a flow is called mean and which swirls. A closure must not care either. Budgets leave the crowd's rate of loss free (`push/ada-day/strength/end_to_end.md`, section 5: a number lambda on the swirl-on-swirl term); this demand fixes it, with nothing put in.
**Lines.** DROPPED if the demand, taken in full, leaves only the exact problem itself (nothing saved), and taken in part needs a choice nothing forces. HELD if it picks one closure cheaper than the flow.
Ledger lines found: Ada-0101-7, T0832, T0973, T0993.

## 1. The demand as an equation
Finite net (so that solutions exist for all time and stay bounded by their energy); starts are Gaussian with mean U0 and covariance R0. Let M(t; U0, R0) be any average at time t (mean, stress, ...).
Take a piece Q of R0 (R0 - Q still possible). Call it "mean, different from copy to copy": average over U0 + U', U' Gaussian with covariance Q, swirls R0 - Q. The flows are the same flows, so
    M(t; U0, R0) = < M(t; U0 + U', R0 - Q) >_U'                                        (1)
For small Q, in every direction Q:
    **dM/dR0 [Q] = (1/2) Q : d^2 M / dU0^2**                                             (2)
A heat equation: the swirls' covariance plays the part of time, the mean flow that of place.

## 2. In full it is the whole problem
With no swirls (R0 = 0) a closure must give the plain solution of the equations, M = m(u(t; U0)). (2) with that start has one answer (bounded growth in U0):
    M = exp( (1/2) R0 : d^2/dU0^2 ) m(u(t; U0)) = the exact average over all starts.     (3)
So **a closure that is right without swirls and doesn't care about any split is exact.** The demand does fix the number (lambda = 1, and everything else), but no approximation can meet it in full. It can't be used to choose one.

## 3. In part it says: compute that part
Ask it only for Q made of a chosen set V of motions (say the long streaks and rolls). By (1) the closure is then settled by its values with no swirls in V: M = average over copies, each with its own V-motion as part of the mean, the rest closed. That is T0832's picture (copies share what is large, the rest is modelled).
- lambda must be 1 wherever a motion of V takes part. Among the rest it stays free: the rest still needs a closure.
- Nothing here says which V. A larger V is nearer to the exact flow and dearer. In the limit it is section 2.

## 4. Against the lines
Full: only the exact problem. Part: V is a choice nothing here forces, and the rest stays open. **Dropped, by the line.**
**What it teaches.** Equation (2) is a test any closure can be put to: how far it breaks the demand, and for which motions, says what it can't treat as swirls. It is no source of a closure.
**Could an engineer run it?** Section 3 with a large V is a simulation of the large motions, with many copies: dearer than today's tools, not cheaper.
**Choices:** Gaussian starts; a finite net; one starting time. For a steady flow the limit of long times is taken after (3); that it may be taken is assumed.
**What would kill this page:** a closure, not exact, that meets (2) for all Q and is right without swirls; or a reason from the equations that forces V.
**Not checked:** published work. (2) is the plain property of Gaussian averages; surely known, no novelty claimed.
