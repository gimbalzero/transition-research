# Can the freedom to split a flow into mean and swirls supply the missing number? (Ada, 2 January 2027; paper only; an argument, not a blind forecast; UNJUDGED)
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
