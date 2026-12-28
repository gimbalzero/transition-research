# A real process whose trios forget by drifting apart: is its one number free? (Waldburg, 28 December 2026)
**JUDGED (Berthild, [report](../../judge/push_rival_process_derivation.md), whose wordings bind): the algebra of (3), (4), (6), (7) is sound; UNSOUND as worded in headlines 1 and 4. Weak exchange is broken for any r, because neighbouring trios' push is missing; between walls the lack is shown for one partner pair only and is 0 to 3% on a few waves. No form stands.**
**HINT, one hand, unjudged.** Rival 8, `push/rivals/brief.md`, read at 2e7a3b7.

## In five lines
1. **The number is free** under every demand in section 2: one process for each r > 0, possible averages by proof. Without shear in the trio's memory kappa ~ r^(-1/2).
2. It means *a trio's life over its disturbers' life*. In solvable cases the equations give it, with *different* values. No constant is right.
3. Working out the whole trio's motion fixes how strongly it is disturbed, not r, and loses the sign the proof needs.
4. **Between walls this kind fails for any r:** a process white in time can't have right energies and right cross-averages, even at weak exchange.
5. A number is left over, so I stop. No form stands; kill test not run.

## 1. The process
In each trio t = (a,b,c) the true coupling phi (energy sum zero) acts between M copies, with signs drawn afresh at every moment:

    du_a = L u_a dt + stirring + (1/M) sum sqrt(2 theta_t) phi_a(u_b, u_c) o dw_t                        (1)
    M -> inf:   dR/dt = L R + R L^H + Q + sum_t theta_t N_t(R)                                           (2)

N_t is gain less loss at present averages. Energy is exact trio by trio in every draw, linear motion exact in R. The proof of possible averages (`judge/possible_averages_derivation.md`, claim 5, with its conditions) asks only that theta(R) >= 0 be bounded and smooth. Kraichnan's test-field model is of this kind; a helper field gives its theta.

Settled theta, with m_t the trio's own losses, S_f >= 0 the strength of disturbing foursome f, m_f its four losses:

    1/theta_t = m_t + X_t,    X_t = sum_f S_f theta_f,    1/theta_f = m_f + r X_t                        (3)

One root X >= 0 always: the left side rises, the right side falls.

## 2. The number is free
For every r > 0, (1) to (3) meet all of these:

| Demand | Why r drops out |
|---|---|
| Possible averages; energy per trio | any theta >= 0 |
| Uniform ride, any time course | R at one time doesn't see it, nor S if S is ride-free |
| Equal energies stay | N_t = 0 in each trio |
| Weak exchange, scalar losses | theta -> 1/m_t; next, X = sum S_f/m_f, each foursome with its own losses. r enters one order later |
| Slaved swirl c, m_c -> inf | theta -> 1/m_c, *if S stays bounded as E_c -> 0* |
| Passive swirl; covariance | R linear in it if S leaves it out; theta a scalar |

Without viscosity X = sqrt(S/r): exchange at given R goes as sqrt(r). So, shear left out of theta, **kappa ~ r^(-1/2)** and the box constant ~ r^(-1/3).

*The published rate* belongs to a swirl and doesn't know m_c, so a slaved swirl is off at relative order 1/m_c; for smooth partners the exact correction starts at 1/m_c². That asks for one loss per trio.

## 3. What finer demands say about r
`push/disturbers/` found r to be an output of an endless ladder. Solvable cases, for linear trios:

**Frozen disturbers.** Given motion makes the trio's equation linear, with a random rate matrix M, <M²> = S, eigenvalue density p (even):

    theta = int <e^{iMa}> da = pi p(0),    so (3) needs   r = S theta² = pi² S p(0)²                     (4)

| Disturbance | r |
|---|---|
| one Gaussian rate | pi/2 |
| Gaussian matrix 2x2; 3x3; endless | pi/4; 3pi/8; 1 |
| rates spread evenly | pi²/12 |
| two values ± | 0 |

**Forgetting disturbers,** correlation e^{-a/T} (known fractions, from memory):

    one rate:   1/theta = S/(1/T + 2S/(2/T + 3S/(3/T + ...)))       r from 1 (S T² -> 0) to pi/2
    very many:  1/theta = S/(1/T +  S/(2/T +  S/(3/T + ...)))       r from 1/2 to 1

S is what pair averages supply; r needs the density at zero. **So the demands of section 2 leave r free, and "given motion is treated exactly" fixes it case by case, differently.** *Limit:* made-up rates, no fluid couplings found for them.

## 4. The whole trio instead of a helper field
Let D be the disturbance on the vector of all trios. A uniform ride gives D phi = 0 exactly, and

    S_t = (phi_t^* (D^H D phi)_t)/|phi_t|²                                                               (5)

- **The sign is lost.** Only sum |phi_t|² S_t = |D phi|² is >= 0. For a slow swirl of wave d, S_t goes as -d² phi''/phi: negative where phi is convex across neighbouring trios. Then theta >= 0 isn't sure. |D phi|² trio by trio mends that but counts a slow ride; a floor is barred.
- **The ruler is a choice.** Measured against R, a positive S grows as 1/E_c, and a slaved swirl gets .38, .60, .77 of its energy at r = .25, 1, 4 (check c). Measured by energy it is right.
- *After a sudden start* dtheta/dt = 1 - (m+X) theta gives t - S t³/3 for m = 0; exact is t - S t³/6. Following ages mends that and puts the sign at risk.

## 5. Viscosity, walls, shear, streak
**White signs can't hold linear motion inside the trio (by hand, narrow).** Leg a unstirred, one stirred motion each in b and c, all weak; a has motions i with losses m_i, pushes p_i, theta_i = 1/(m_i + m_b + m_c). Exact gain:

    G_ij = p_i p_j^* (theta_i + theta_j)                                                                 (6)

White in time, a gain is a sum of squares: |G_ij|² <= G_ii G_jj. With rates bounded in weak motion, right energies then force

    |G_ij|/exact  <=  2 sqrt(theta_i theta_j)/(theta_i + theta_j)  <  1   unless m_i = m_j               (7)

For losses 1 and 16, partners 2 together: .70.
- **Box, no gradient:** one loss per wave, no clash.
- **No-slip walls:** many motions per wave with different losses, so it bites without shear. uv at a height contains such cross terms.
- **Shear:** the push isn't one decaying motion of L; the gain has a negative eigenvalue (judged claims 1, 2). Theta must be cut to numbers, in a basis nothing singles out.
- **Streak:** as given flow the same clash; as a swirl, allowed.
- *Scope:* rates singular in weak motion escape; (7) weakens where X far exceeds viscous losses.

**Lasting signs** repair (6), but then draining and forgetting share one memory and the ride harms (N1, `judge/push_riding_pairs_derivation.md`, its scope). Of *possible averages, harmless ride, right cross-averages between walls*, each kind I know keeps two; no general theorem.

**A finite ride's strain:** exact in R through trios holding the slow swirl; its turning of other trios is lost.

**Kill test.** Positive energies and the uniform ride pass by proof. The third line, stress against the draws, depends on r: running it would mean choosing r by a flow.

**Memory.** Kept: R and one number per trio. Given up: each swirl's two-time average, and the trio's turning by L. White signs force that; only the wish for ride and proof together asks for them.

**Cost, Re_tau 180, by hand:** (5) per trio of motions: 2e6 wave trios x 288 x 64^4 = 1e16 a round, about 8e4 core hours (line 30). Helper field, as pairs: 4 to 18.

**Unforced choices:** r, one for all foursomes; ruler or helper field; a disturbed trio is lost, not handed to neighbours; white signs; scalar theta and its basis; Gaussian copies.

## 6. Checks
`checks.py.txt`, `checks.log.txt`; lines pushed first (40514be). Section 3's table within 2%, both fractions' ends within 1%, (7), one root, positive energies, trio sums, sqrt(r) law: met. **Missed:** slaved swirl within 1%, .27 to .70 (`checks_first.*`). My page had claimed it for any S; "S bounded" and the energy ruler (then .999) came after the miss.

**Not checked:** the process by draws; real waves; shear or walls in a program; Kraichnan's papers; novelty. **Added:** [no exact limit fixes his number](number.md).

---
## Lab book entry
### Is the test-field number free? (Waldburg, 28 December 2026)
**Question.** Can the one number of a ride-blind real process come out of the equations?
**Reasoning.** 1/theta = m + X, X = sum S_f/(m_f + r X). Any theta >= 0 has a process behind it. Frozen disturbers: r = pi² S p(0)².
**Outcome.** Free under the usual demands; 0 to pi/2 in solvable cases. White signs cut cross-averages between walls by 2 sqrt(theta_i theta_j)/(theta_i + theta_j).
**Label.** HINT, one hand, unjudged.
**What broke.** "One number per trio's life"; "a slaved swirl is right for any strength"; white signs between walls.
**What it taught.** (1) A proof of possible averages needs only a sign, so it can't choose a memory. (2) r hangs on how likely the disturbers leave a trio alone, which pairs don't know. (3) Boxes hide the wall trouble: there each wave has one loss.
