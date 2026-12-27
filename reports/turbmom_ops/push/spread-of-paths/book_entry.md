## 12-27, wander between walls: difference or label (Hedwiga)

**Question.** The spread of paths D grows as age⁴ between walls. How much of it is real, how much the label, and what keeps the memory bounded without a number?

**Reasoning.** Ink read on its own particle never changes, whatever the wander. So D alone is label; it is cancelled by carried pieces inside the bent swirl. For a swirl, with Φ f(x) = f(x+eta), W = Φ v in one draw:

    dW/dt = Φ Λ Φ^-1 W - Φ[(v.grad)u with its pressure]
    <Φ Λ Φ^-1> - Λ = (1/2)<[X,[X,Λ]]> + [c.grad,Λ] + ...  =  B[D] + the carried part of B[S],     X = eta.grad
    along the stream, whole:  Λ(y,y') -> Λ(y,y') exp{ -(1/2)k_x² <(eta_x(y)-eta_x(y'))²> }

Only the difference of wander between two heights linked by pressure is real. It grows as age⁴ too, in an exponent, where it can only weaken the link. At fixed places shear dispersion ends the memory by itself, at rate .509 (k_x²U'²<vv>T)^(1/3) in a uniform gradient between walls, but counts carrying. On paths wander alone never ends it. Labels by today's average drift or at the later time keep the growth; taking off only the partners' own wander makes one uniform slow partner in a uniform gradient cost exp(-k_x²U'²<vv>t⁴/8).

Two bounded rates, equal at second order: (1) M = exp{(1/2)<X²>+c.grad} on S, Z and D alike; (2) the link between two riders, A[Λ] = e^𝒜 Λ with 𝒜O = (1/2)<[X,[X,O]]> + [c.grad,O], and M on the rest. On paper only: (3) (e^𝒜-1)/𝒜 on the whole second-order operator; (4) forgotten wander carries, only the remembered part is expanded.

**Outcome.** *HINT, one hand, two dimensions, slip walls, made-up flow, linear answers inside.* Un-nudged reading against real particles, weak wander, age 5, miss over the linear answer: judged .40, D alone blurred .31, both ways .19, nothing added .27, zero 1.00. Strong wander, age 4: judged 1.96, ways .31 and .21, zero .34, nothing .68; from there zero is as good or better. Way 2 isn't converged in modes at strong wander; way 1 is. For k_x not zero both ways die out at late age and small viscosity; for k_x = 0 way 2 turns up again at the end.

**Broke on.** Blurring D alone: S and Z grow as fast and the answer still rises. The nudged reading at strong wander: no way beats "nothing added" from age 3, and the exact one stops falling.

**Taught.**
- The cure must act on D, S and Z alike. Cutting one term of a cancelling set makes a new leftover.
- The mean of the new height must be blurred with Z, or a leftover returns.
- No label helps. What is real is a difference, and it belongs in an exponent.
- "The exact average is bounded" is safe for two-time averages, not shown for the nudged answer with given partners.

**Unsure.** Full answers inside. Waves with k_x = 0. A strong slow partner switches off S in ways 1 and 2, though it should do nothing. How large the differences are at real walls.
**Files.** `page.md`, `close.py`, `real.py`, `pair.py`, `ways.py`, logs.
