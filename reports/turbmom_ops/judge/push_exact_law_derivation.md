JUDGE REPORT  mode=DERIVATION  item=`push/exact-law/`  commit=3cef2c01  (Ermgard, 28 December 2026)

# VERDICT: the exact law is SOUND WITH LIMITS. The page is UNSOUND as worded; form P is not ready to freeze
[H] by hand, [K] own program, [R] replayed.

## The finding that decides on P
**P can't keep a swirl alive that viscosity damps faster than about twice the rate at which its pushers forget (the exact factor depends on the shape of their memory).** The page says such a swirl "forgets at its viscous rate". It doesn't.
- One weak swirl, u' = -d u + n, <n n> = F exp(-a/tau), losses to partners negligible. Exact: R = F/(d(d + 1/tau)); C lives as long as the pushers do.
- In P, C *rings* at sqrt(d(d + 1/tau)) and decays at 1/(2 tau) [H].
- P's gain per energy is (F/R)/(1/tau + F tau/2R). **It never exceeds 2/tau, however hard the pushers push** [H]. The steady state needs it to equal d. For d > 2/tau there is none, and R falls towards zero.
- [K, `slow.py`, tau = 1] The gain tops out near 2.0 (exponential), about 1.2 (Gaussian), 1.0 (sech). At d = .5, P/exact is 1.12 to 1.17; at d = 1, 1.00; at d = 3 the energy collapses (.01 by t = 6; later steps overflow).
- *In general* [H]: two held pushers give Phi_k a lasting part, so the integral of c_k at that frequency is zero along the pushed direction. They feed k nothing. The exact flow does feed there (n²/d).
- *Limit:* pushers given, not solved in P. Where in a flow this bites is not shown.

## Rulings
**(a) (1) to (3): SOUND WITH LIMITS.** Re-derived; the changing-flow form too [H]. It holds for any steady random process with finite slope.
- [limits] "No boundary term, by no slip": the law needs steadiness only. No slip gives tr W = 0 and F = 0 at the wall.
- [limits] "All forgetting sits in K": on finite nets. A continuum of turning rates can fade by Om alone.
- [limits] Between walls R^-1 is unbounded, so (1) to (3) are formal there. Mixing is needed only for an end.

**(b) "Every smooth possible C obeys it, for any R": SOUND WITH LIMITS.** Both directions hold for R > 0 [H].
- [limits] "Any R" is true of (1) to (3) alone. Exchange conserves energy, so tr W = 0 and feeding must equal total loss: one exact condition on R.
- *End*, and Phi_w R^-1 C_w = 0: right on finite nets [H]; infinitely many motions need the force's strength bounded away from zero.

**(c) Form P: SOUND WITH LIMITS as algebra, UNSOUND as described.**
- *Energy per trio:* exact [H]; 2e-16 [K]. *Second order with any L:* right at fixed age, from a Gaussian start, R > 0 [H, R]. It fails where F/R is large.
- *Possible C:* right, but the printed proof is circular: (4) needs C possible, and C needs (4). It closes by repeated substitution on finite ages [H].
- **[decides] Rule 11: P has no list of choices.** "No number is chosen" is true and isn't enough. Nothing on the page forces: (i) Phi as a product at fixed places; (ii) dropping - W R^-1 W^H (owned); (iii) legs C R^-1 instead of answers, k's own leg included; this takes viscosity out of the trio's first slope; (iv) a product of three separate legs with bare couplings; (v) the source from Gaussian averages; (vi) R at birth, not now, in changing flow (in `march.py`, not on the page); (vii) which solution counts.

**(d) Held trios: SOUND WITH LIMITS.** Every step holds [H].
- [limits] Only for w_k = w_p + w_q. Otherwise the integrand would swing for ever; I found no such case (single-motion trios, detuned by up to 8, all settle [K]).
- [limits] *Cutting only (5)* at age T, two held legs and a third with the a^(-3/2) tail of `sweep.py`: the miss falls as T^(-3/2) if the tail swings, T^(-1/2) if not [H].
- **[decides] Cutting the memory integral in (1)** voids the proof and "possible". With a lasting push, c passes 1 once (Phi/R) A² > pi²/2: 9.5 at A = 3, 21 at A = 5 [K, `cut.py`]. So P does need its whole past.
- [limits] `held.py` doesn't test the proof. The motion "held at full size" is coupled to nothing (coupling 0 in all four nets) [K].

**(e) R in P: "not shown" is right.** The inner-limit bound carries over up to the first touch of zero; there R^-1 ends the equation [H]. R may also empty (above).

**(f) Form D: SOUND WITH LIMITS, known.** At fixed places, in continuous time, a random system stands behind it, shear included. That our limiter came with C = G R and with paths fits the record as history, no more. Its second job, ending memory, is open in D.

**(g) "The fault is in W, not in C": UNSOUND [decides].** (4) has it too. Under a frozen uniform speed the exact force on k fades as exp(-k²V²a²/2), P's product as exp(-(p² + q²)V²a²/2) [H]. `sweep.py` contains no trio and feeds in only the carrying push, so it can't see this. P's C there is also 20% short in area. *Earned:* "In that test the exchange suffers more than C."

**(h) Marked fluid: law SOUND, "with the averages R of u" UNSOUND between walls.** Particle and field are steady together [H]. But averages seen from X are averages over height, unless X's height is part of the state; then R is by height and the law holds.
- *Q:* a hint; nothing written that could be programmed. *K:* possible for J >= 0 [H]; no viscosity, shear or exchange of its own.

**(i) 23 to 35%: the numbers SOUND [R]; what they show is narrow.** Two settled set-ups of random couplings, where D is exact for endless copies. They say nothing on a fluid, nor that D is better in one. The second has one step size. `toy.py` gives nearly the same settled uv for P, .708 against .714 (not fully converged) [K].

**(j) Cost: arithmetic consistent, basis not shown.** (4) does sit inside (5)'s gain [H]. ".1 core hour", "two to three times" and the rounds have no committed count. Nobody has shown that 24 ages resolve turning and ringing.

**(k) Page and programs: they agree.** All six programs with logs replay with identical numbers. Not on the page: R at birth in (5); `toy.py` keeps only the turning part of Om while R is unsettled; `toy.py` has no log of its own.

**(l) Tests.**
1. Can fail, and **has failed**: the second set-up misses by 34 to 35% in all three numbers. "At that line already" is too mild, and the line was written after the result. It scores only the weakly damped groups; the strongly damped one is where P breaks. To fix beforehand: groups, losses, couplings, steps, starts, reference and spread, which groups are read.
2. Can't be run: closed Q isn't written, "as strongly" has no measure.
3. Can fail. The line is borrowed from other forms; net, starts, draws and age aren't named.

## May be said
- "In any steady state, driven, viscous and between walls, the two-time average obeys dC/da = Om C - int K C, with K R a force's average with itself and Om R purely turning. It is an identity for R > 0, evidence for nothing, and leaves energy and stress open."
- "Form P keeps C possible without a limiter, keeps energy per trio and is right at second order at fixed age. Its choices aren't forced."
- "On two made-up systems P's settled energy and stress are 23 to 35% too low. In P, lasting parts whose frequencies add up exchange nothing. By the same algebra, lasting pushers feed a damped swirl nothing, which is wrong in the exact flow."

## May not be said
That P keeps swirls or memory whole (the identity does; P replaces its force); that P needs no last age; that carrying harms only the exchange; that P "forgets at the viscous rate"; that D or P is right for a fluid; that the law is a closure or a prediction; that any cost is measured.

## Not checked
P with solved pushers of unequal loss; anything between walls or with real waves; the papers and novelty; the archive search; the cost of D; Kaneda's factor beyond memory. `verify_logs.py` can't take .txt; I ran copies. Background read in part (theory book by search; candidate page partly). Nothing refused, no closed file opened, repository unchanged. Programs and logs here: `slow.py`, `trio1.py`, `cut.py`, `cross.py`, `rep/`.
