# A real process whose trios forget by drifting apart: is its one number free? (Waldburg, 28 December 2026)
**HINT, one hand, unjudged.** Rival 8 of `push/rivals/brief.md`, read at 2e7a3b7. Lines for the checks (section 6) were written before any program.

## In five lines
1. **The number is free** under every demand such a process can meet: one process for each value r > 0, all with possible averages by proof. The slope constant goes as r^(-1/2), so r is not a detail.
2. **It has a meaning:** how long a trio lives over how long its disturbers live. The equations do give it in solvable cases, and give *different* values. So it isn't one number.
3. Working out the whole trio's motion fixes the *strength* of the forgetting, not r. It also loses its sign trio by trio.
4. **Between walls the kind itself fails**, whatever r: a process white in time can't have both the right energies and the right cross-averages, even at weak exchange.
5. No form stands. The kill test wasn't run (section 5).

## 1. The process
Copies n = 1..M. In each trio t = (a,b,c) the true coupling phi (energy sum zero) acts between copies with signs w drawn afresh at every moment:

    du_a = L u_a dt + stirring + (1/M) sum_t sqrt(2 theta_t) phi_a(u_b, u_c) o dw_t                    (1)
    M -> inf:   dR/dt = L R + R L^H + Q + sum_t theta_t N_t(R),   theta_t >= 0 a function of R           (2)

N_t is the usual gain less loss at present averages. Energy is kept trio by trio in every draw; linear motion is exact in R. Possible averages: the judged proof (`judge/possible_averages_derivation.md`, claim 5, with its conditions: finite net, theta bounded and Lipschitz). **It asks of theta only the sign.** Kraichnan's test-field model is of this kind; there a helper field gives theta, with one matched number.

Settled theta, with m_t the trio's own losses, S_f >= 0 the strength with which foursome f disturbs it, m_f that foursome's own four losses:

    1/theta_t = m_t + X_t,    X_t = sum_f S_f theta_f,    1/theta_f = m_f + r X_t                         (3)

(3) has exactly one root X >= 0: the left side rises, the right side falls. So "which solution" is no choice here.

## 2. The number is free
**Claim.** For every r > 0, (1) to (3) meet all of these alike:

| Demand | Why r drops out |
|---|---|
| Possible averages; energy per trio | hold for any theta >= 0 |
| Uniform ride, any time course | R at one time, and S, don't see it |
| Equal energies | N_t = 0 for each trio, any theta |
| Weak exchange, scalar losses | theta -> 1/m_t; next order X = sum S_f/m_f, each foursome with its own losses. r enters one order later, as -r X sum S_f/m_f² |
| Slaved swirl c, m_c -> inf | m_f holds m_c too: theta = 1/m_c - (m_a+m_b)/m_c² + O(m_c^-3); r enters beyond S |
| Passive swirl | its R is linear in itself, any theta |
| Covariance | theta is a scalar |

So none of them, nor all together, gives r. **And it matters.** Without viscosity X = sqrt(S/r), theta = sqrt(r/S): exchange at given R is sqrt(r) times that at r = 1. With shear left out of theta, at given stress the shear is sqrt(r) times larger: **kappa ~ r^(-1/2)**, box constant ~ r^(-1/3).

*In the published form* the rate belongs to a swirl, not to a trio, and doesn't know m_c. Then the slaved swirl is wrong at relative order 1/m_c for any number but zero; the exact correction by smooth partners starts at 1/m_c². This forces one loss per trio.

## 3. What finer demands say about r
r = (trio's life)/(disturbers' life). `push/disturbers/` found it is an output of an endless ladder; here are cases the exact equations solve.

**Frozen disturbers.** A swirl that others can't change counts as given motion, so a trio disturbed only by it obeys a linear equation with a random rate matrix M, <M²> = S. With p the density of M's eigenvalues (even),

    theta = int <e^{iMa}> da = pi p(0),      (3) then needs   r = S theta² = pi² S p(0)²                 (4)

| Law of the disturbance | r |
|---|---|
| one Gaussian rate | pi/2 = 1.571 |
| n x n Gaussian matrix, n = 2, 3 | pi/4 = .785, 3pi/8 = 1.178 |
| very many that don't commute | 1 |
| rates spread evenly | pi²/12 = .822 |
| two values ± | 0 |

*Averages of pairs give S only; r needs the density at zero.* Nets with the same S have different r, so no function of pair averages through S alone gives it.

**Forgetting disturbers,** correlation e^{-a/T}: the known continued fractions (Kubo; from memory) are

    one rate:  1/theta = S/(1/T + 2S/(2/T + 3S/(3/T + ...)))        r runs from 1 (S T² -> 0) to pi/2
    very many: 1/theta = S/(1/T +  S/(2/T +  S/(3/T + ...)))        r runs from 1/2 to 1

So even one kind of disturber has no fixed r. **Conclusion:** the demands of section 2 leave r free; the demand "given motion is treated exactly" fixes it case by case, at values that differ. A constant r is therefore either chosen or wrong. *Limit:* these are linear trios with made-up rates; I haven't exhibited fluid couplings for each row.

## 4. The whole trio instead of a helper field
Let D be the disturbance on the vector of all trios. A uniform ride gives D phi = 0 before anything is assumed. The strength is then

    S_t = (phi_t^* (D^H D phi)_t)/|phi_t|²                                                              (5)

- *Gained:* no free factor in S, and by the judged count a slow swirl's harm falls as (its wave over theirs)².
- **Lost: the sign.** Only sum_t |phi_t|² S_t = |D phi|² is >= 0. For a slow swirl of wave d, (5) goes as -d² phi''/phi: negative wherever phi is convex across neighbouring trios. Then theta >= 0, all the proof needs, isn't sure. Taking |D phi|² trio by trio mends the sign and counts the slow ride again. A floor at zero is barred.
- With unequal energies D isn't antisymmetric, and the ruler in (5) is a choice too.
- *After a sudden start* the rate form dtheta/dt = 1 - (m + X) theta gives theta = t - S t³/3, exact is t - S t³/6. Following ages mends that and loses theta >= 0 while it swings.

## 5. Shear, streak, viscosity, walls
**White signs can't hold linear motion inside the trio (PROVED, narrow).** Leg a unstirred, b and c one stirred motion each, all weak; a has motions i with losses m_i and pushes p_i; theta_i = 1/(m_i + m_b + m_c). Exact gain:

    G_ij = p_i p_j^* (theta_i + theta_j)                                                                 (6)

In any process white in time the gain is a sum of squares, so |G_ij| <= sqrt(G_ii G_jj). With rates that stay bounded in weak motion, right energies force

    |G_ij| / exact  <=  2 sqrt(theta_i theta_j)/(theta_i + theta_j)  <  1   unless m_i = m_j               (7)

- **Box, no gradient:** both shapes of a wave have loss nu k². No clash. That is why this kind works there.
- **Viscosity between no-slip walls:** a wave has many motions with different losses, so (7) bites without any shear. Averages like uv at a height are made of such cross terms.
- **Shear:** p is no longer one decaying motion of L; the gain has a negative eigenvalue (judged claims 1 and 2). Theta must be cut to a number per trio, in a basis nothing singles out.
- **Streak as given flow:** L ties waves together; the same clash. As a swirl among swirls it is allowed.
- *Scope:* rates singular in weak motion escape (Euphemia's example, two free choices). (7) weakens where X is much larger than the losses; for shear I have no such statement.

**Letting the signs last** repairs (6): with lasting signs the push carries L exactly. But then forgetting and draining share one memory and the ride harms again (N1, `judge/push_riding_pairs_derivation.md`, for non-negative sign memory). *Of possible averages, a harmless ride and right cross-averages between walls, each kind of copies I know keeps two.* Not a theorem about all processes.

**Finite ride's strain:** in R exact through the trios that hold the slow swirl; its turning of other trios is lost in a scalar theta.

**Kill test: not run.** Possible averages and the uniform ride pass by proof for every r. Only the third line, stress nearer the draws than pairs, depends on r; running it would amount to choosing r by a flow.

**Memory (rule 11).** Kept: one number per trio, R. Given up: each swirl's two-time average, and the trio's turning by L. Forced by white signs, which nothing forces but the wish for ride and proof together.

**Cost, Re_tau 180, by hand:** theta per trio of motions with (5): 2e6 wave trios x 288 disturbers x 64^4 = 1e16 operations a round, about 8e4 core hours; line 30. With a helper field, as pairs: 4 to 18 h for 30 rounds.

**Choices nothing forces:** r; one r for all foursomes; the ruler in (5) or the helper field; a disturbed trio is lost, not handed to its neighbours; white signs; scalar theta and its basis between walls; Gaussian copies.

## 6. Checks, lines first
`checks.py.txt`. A miss strikes the statement. (a) Table of section 3 by random matrices: 2%. (b) Ends of both fractions: 1%. (c) Six-swirl net, r = .25, 1, 4: one root from 50 starts; energies positive; exchange sums to zero (1e-12); sqrt(r) law (1e-6); slaved swirl within 1% at loss 1000. (d) (7) against the solved pushes: 1e-3.

*Results: to come.*
