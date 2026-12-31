JUDGE REPORT  mode=DERIVATION  commit=9aff6d7  (Greger)
A v2_spin_in_memory.md: SOUND WITH LIMITS (without walls)
B v2_linear_motion_between_walls.md: UNSOUND as a rule between walls; its energy and positivity arguments are sound
C v2_pressure_partner.md: UNSOUND as a rule with mean flow or walls; its Ko without walls is sound, and misses

The three scripts reproduce their logs exactly. Own programs here: ko.py, ops.py, more.py. "Parent" = the classical closure, triple moment = M^-1 times its source.

A
1. [limits] Phases cancel only if the covariance R commutes with the turning. Real triads, turning put into A_s, R fixed: change 1e-14 for round or helical-diagonal R, up to 67% for general R. Turning also changes R through L. So "exactly no effect" is right for round turbulence, not for wall flow.
2. [decides that sentence] "However the memory is chosen" (and "whatever is put into the memory", v2_equation_7.md) is false. Only the phase drops out; a loss of grip that depends on turning would act.
3. [limits] S fixes only the size of f's transform. For general R its phase matters too, so the amount is not definite there.
4. [minor] Check 4 extends to all triads on the inviscid power law: one swirl's cosine transform is non-negative (to frequency 40). Viscous range untested. Checks 2 and 3 are identities.

B
1. [decides] Weak shear is wrong by a factor of two against the parent: M^-1 H M^-H = Re M^-1 + M^-1 D M^-H, D = symmetric part of L. Round R, scalar loss: first-order change of the exchange 2.0000 times the parent's (median and 10-90% of 200 triads).
2. [decides] "Exact where shear is absent" is false for general R, because R stands between X and X^H. Off the parent by 1e-15 for round or helical-diagonal R with scalar loss; typically 45% with turning and general R; typically 12% with operator loss and no motion. Wall states are general.
3. [decides] The noise is undefined. One number per triad, c = X^T b, works; but X and XU (U unitary) share XX^H and give different exchanges, typically 23% apart.
4. [decides] H = (∫G)^-1 need not be Hermitian, since A_s isn't (made-up memory: up to 0.79 of H). Then H >= 0 and its root fail. Whether G is AA, A^H A or AA^H isn't said.
5. [limits] Strong shear, three streak-like swirls: M^-1 H M^-H grows as (shear/loss)^6, M^-1 as the cube; at ratio 3, 28,000 against 168. If growth exceeds loss the formula still returns a positive, meaningless number.
6. Holds: energy for all three members in the closed averages, with drift, shear and operator loss (3e-15); non-negative averages, once the noise is defined; closure in R alone, given H from R and infinitely many copies; uniform carrying cancels. Needs k+p+q = 0 without conjugates, and adjoints and root in the energy inner product; neither is stated.
7. [limits] Ko 2.26 rejects this H, not every single rate. Box 0.483 against 0.48 is the edge, no margin.

C
1. [decides] Uniform carrying is violated (R1). L acts on the swirl only, on the page and in the script; the partner stays behind. Read exchange at U = 0.3, 1, 3: 0.994, 1.000, 1.50 of its value at rest (made-up triad). Ko is untouched.
2. [decides] "Same proof" fails: reading only the swirl needs the partners' covariance, or a stated map from noise to swirl. All of B's findings are inherited.
3. [limits] Not derived from the pressure rule. The loss at short lag is; the return is assumed. The pressure part is a gradient, and its exact return through pressure is again a gradient, with solenoidal part zero (2e-15). -C^H is chosen to conserve.
4. dG/ds = -∫K(s-r)G(r)dr does follow from the pair (partner empty at first, many weak independent stirrers, no mean flow). The partner's viscosity is left out, unstated.
5. Ko: own flux formula and time scheme 1.811 (Kaneda 1.722). The page's 1.82 is right within about 0.01.
6. [limits] G falls to -0.16, so the swirl reverses; only the log says so. The endless ladder has no closing rule.

RULING ON THE MISS
Refuted: this closed combination without walls (this memory equation, this K, product of three memories) against 1.5 to 1.7. Untouched: that pressure holds and returns motion, and memory with return in general. Nothing here supports them either. Kaneda's 1.72 misses the same mark, by 1% instead of 7%.

ASSUMPTIONS, NUMBERS
No data number is inside the rules. The mark 1.5 to 1.7 is data; these pages give no source or spread. Unstated: Gaussian independent stirrers, steady R during the memory, frequency shift dropped, inner product, partner at rest.
Kaneda or partner: not justified as written. A shows Kaneda's memory also allows a positive form without walls, and C doesn't meet the demand it is chosen for. Dropping it for its Ko would be a choice by data.

MAY BE CLAIMED
- A: "In round turbulence exact turning, put into the seventh form's memory as a phase, doesn't change its exchange. One random number for all lags repairs this without walls and conserves energy."
- B: "Any operator applied alike to the three triad terms conserves energy. For round states without shear and with scalar loss the expression is the classical triad time. With H = 1/lifetime, Ko is 2.26, a miss."
- C: "Without walls and mean flow, this memory with return gives Ko 1.81 to 1.82, outside 1.5 to 1.7."

MAY NOT BE CLAIMED (withdraw or reword)
- A: "however the memory is chosen"; no effect of turning in wall flow; "a definite amount" for general states.
- B: "exact where shear is absent"; "the structure stands"; a defined rule between walls; one rate per swirl refuted.
- C: "same proof"; that it has shear, rotation, walls and operators inside the exchange; derived from the pressure rule; the partner idea dead, or alive.

NOT CHECKED: any wall state; viscous range of A and C; Cambon & Jacquin's paper; size of these errors in a benchmark row; cost.
