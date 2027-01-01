JUDGE REPORT  mode=AUDIT (derivations included)  item="version 2.2 in a lasting streak"  commit=87e008e7b66e6635289aa3b61bf47f1550709a1a
Judge: Mireille, 1 January 2027

VERDICT: UPHELD WITH LIMITS. A and E stand. B, D and F stand with limits. C stands only as a statement about sensitivity to ripples; its reading "2.2 has no limit / no usable value for a wider streak" does not stand.
In one sentence: the algebra and the programs are right, but the blow-up that two pages report as a missing limit is large but, as far as I could resolve it, finite growth, with rounding noise amplified on top; and the average that says "no growth" hides single waves whose answer is 60 times or more too large.

| Claim | Ruling |
|---|---|
| A | stands |
| B | stands with limits; the numbers need changing (7%, not 8 to 9; 3 to 4% over all waves) |
| C | stands with limits: right formula, right word in one precise sense, wrong consequence drawn |
| D | stands with limits: true for a round start and shear time 2 to 4; "cause that" is too strong |
| E | stands; settled numerically |
| F | stands as "does not explain it as it stands"; it is not an exclusion |

I typed (3) to (8), with the corrected (7), and the energy equation again in a program of my own (`mine.py`). It agrees with closure2.py to 1e-8 or better in G, and to 1e-10 in R at d = .25. It agrees with form22.py to within 1.2%. My program uses the same kind of grid and time step as closure2, so it checks the equations and the coding, not the method.

FINDINGS, most serious first

1. (decides C; decides the "no usable value" sentences) A limit for a much wider partner is there wherever I could resolve it. Equal strength, start wave y0 = 2, z = 0, G_yy at shear time 4, 64 steps:
   | d | .25 | .125 | .0625 | .031 | .016 | .008 |
   |---|---|---|---|---|---|---|
   | G_yy | 2.35 | 18.6 | 57.5 | 99 | 121 | 128 |
   It settles as d falls. At d = .008 the step still matters: 219, 128, 114 for 32, 64, 128 steps (so about 110). The exact value is -.44.
   - In the worst direction (y0 = 3.17) the largest answer settles too: 17465, 23553, 25540, 26074 for d = .031 to .004. At shear time 4 it is not settled in z points (60,000 to 120,000 with 32 steps, 49 to 97 points). Up to 3.5 it is, to better than 1% from 73 points on.
   - Total energy settles up to shear time 3.5 (3.89, 3.86, 3.83 for d = .063, .031, .008). At 4 I get no settled total: -81 (64 steps, 49 points), -172 (64, 41), -84 (128, 41), nearly all from start waves 2.7 to 3.7.
   - run/result.md lists "anything from -1e18 to -88" and 1.5e4 for G at d = .001. The large entries are runs with many z points, where the program's own rounding error is the ripple that grows. With 49 points the values are finite.
   So "its answers grow without bound as the streak gets wider" (page.md), "2.2 has no d -> 0 value" (run/result.md) and "no safe limit for still wider ones" (Ada's note) are not shown, and for the cases I resolved they are wrong.

2. (decides B's wording) "No growth" is false for single waves. At equal strength and shear time 4 the largest |G| in 2.2 is 257 at d = .25, 2,040 at .125 and 44,000 at .031 (48 directions). The exact value there is 4.0. The sum over z hides this, because the runaway part changes sign from wave to wave. That is why d = .25 and .125 agree: the sum has a good limit (gap -6.9, -6.9, -6.8% at d = .25, .125, .031 for the three components together) while the waves under it do not agree at all.

3. (limits B) "8 to 9%" is not settled in directions. For Ada's own reading (yy, |z| <= 3) I get -9.5, -7.9, -7.3, -7.3% with 12, 24, 48, 96 directions; leaving the streak out gives +35%. The cut |z| <= 3 matters: over all waves it is -3.4% against +26%. Over all waves and three components together it is -3.7% against +27%. By direction Ada's table runs from .74 to 1.49.

4. (limits D) The sign depends on time and on the start. s^4 coefficients by my own route (exact: derivatives of the one-shear curve; 2.2: even difference in s^2, d = .02):
   | over start energy | energy, St 1, 2, 4 | stress, St 1, 2, 4 |
   |---|---|---|
   | exact | -.0026, -.063, -.562 | -.0031, +.0035, +.212 |
   | 2.2 as printed | -.0010, +.023, +1.20 | -.0004, -.018, -.685 |
   | linear answers | -.0010, -.022, -.192 | -.0006, +.004, +.078 |
   - At St = 1 both signs are right.
   - Width doesn't change the sign at St = 4 (d = .25: +1.09, -.63; d = .5: +.80, -.51, set against the wide-streak exact). At d = .5, St = 2 the energy sign is right.
   - Start energy mostly in spanwise-varying waves (weight .1 + kz^2/k^2): the stress sign is right at all times (+1.24 against +2.28) and the energy sign is right up to St = 3.
   - Start weight kx^2/k^2: 2.2's energy is +1.96 against -.23, and its stress -1.11 against +.10.
   - At St = 4 "a third of the size" with linear answers holds roughly (.33 to .44) for all three starts, except the spanwise energy at St = 4, where both are near zero.

5. (limits D) "Cause that" is arithmetic, not a cause. Going from linear to full answers does flip the sign. It adds -1.17 through the bent swirl's answer and +2.56 through the swirl's own: two large pieces that mostly cancel. At this order the inserted answers are themselves exact (2.2's G is exact at s^2). So the answers aren't wrong. What is missing is what the product form drops: trios at the start, and crossed meetings. Linear answers are also wrong, by two thirds.

6. (limits C) The link between waves doesn't need shear in general. limit.md and page.md say "without one the term is zero". That holds only without viscosity: (3) also carries -nu (m^2 - k^2), which gives the same first derivative. With no shear and nu = .1 my program shows ripples growing in the same way (s = 1: rises 2.10, 2.80, 3.81; ratios 1.34, 1.36).

7. (limits C) The equal-strength value has an exact partner at finite width, and the comparison was not made. I solved the exact streak of finite width (chain of waves, Gaussian amplitude):
   | s = S, St = 4 | energy, 2.2 / exact | stress, 2.2 / exact |
   |---|---|---|
   | d = .5 | 4.85 / 4.23 (+15%) | .368 / .664 (-45%) |
   | d = .25 | 4.77 / 4.19 (+14%) | .426 / .694 (-39%) |
   | d = .125 | 4.61 / 4.15 (+11%) | .534 / .707 (-24%) |
   (The last exact row is coarser, good to about 1%.) So at the staked strength and time, with finite widths, both of Vivienne's signs are wrong and the size line "10% or more in the stress: 2.2 misses in its exchange" is met. This is a worse failure of 2.2 than claim E shows.

8. (minor) limit.md prints d/dz acting on the whole integral of G(t,r) G(r,s). It acts on G(t,r) only. The growth law is unaffected.
9. (minor) The ripple test was met fairly (section 2). The second line (d = .125) was wrongly derived.
10. (minor) The pages list most choices. Not listed as mattering: the cut |z| <= 3 (halves the number), the yy component standing for "the memory", the round start (decides the sign in D).

1. CLAIM C
- Derivation: redone from (3) to (8), appendix. The link is real. It comes from S in (6), and more weakly from j in (7). h has none. Hand law at z = 0: exp( s (sqrt2 zeta)^(1/2) x integral of sqrt(tau)/|k| dtau ). For the test wave the slope in sqrt(zeta) is 2.32 by hand; I measure 2.48, 2.40, 2.35.
- Whose property is it? Of the equations, in the order "gradient s held fixed, partner ever wider". Not of the programs. Not of the partner never fading: with memory times 1 and .3 the growth keeps the same square root (slopes 1.62 and 1.09).
- Is "ill-posed" right? In Hadamard's sense, yes: no bound on the answer by finitely many derivatives of the start. But it is the mild kind. exp(c sqrt(zeta)) loses against the exp(-sigma zeta) of a smooth (analytic) start, and 2.2's start is analytic. So in the linear argument the smooth answer exists, magnified by about exp(c^2/4 sigma): hundreds at equal strength, a few at half. Finding 1 agrees. This is an argument plus numbers, not a proof for the full nonlinear equation.
- At finite width: zeta is replaced by sin(zeta d)/d, so growth stops at a rate of order s/sqrt(d). Nothing is ill-posed. What remains is a large but bounded false amplification, and it already spoils equal strength at d = .5.
- All sizes: the fixed gradient is what makes the limit bad. For a partner of fixed speed u, s is about u d and the exponent goes as u sqrt(d), which goes to 0. For a spectrum with a finite integral of q E(q) the growth rate has an upper end. So in a flow with finite energy C is no obstacle in principle. It is a warning for strong, lasting, wide streaks and for the numerics. By hand, not run.
- Turning or straining: either part is enough by itself (appendix), and viscosity too.
- "The exact average has no such link" stands: each gradient g gives a bounded linear motion along its own ray, so its response to a ripple is bounded whatever zeta.

2. THE RIPPLE TEST
The line was pushed (0ae1120f) before the results (13794d6b), and limit.md is unchanged since. The first run broke the line's own premise, a small ripple: 1e-7 times e^23 is not small. The imaginary step measures the quantity the line names, with its limit taken. The flawed run is kept and shown. Changing the method after an unmet line is a weakness, but I put the ripple into the start instead of the motion, in my own program, and get ratios 1.37, 1.39 (s = .5) and 1.34, 1.36 (s = .25). Met.
The line at d = .125 is unmet as worded, and should stay recorded so. By sin(zeta d)/d the four ripples sit at .99, .31, .58, .95 of the largest link, so a high, low, middle, high pattern is expected. The run gives 7.77, 6.91, 7.28, 7.80. This supports the law at finite width, but it was seen afterwards.

3. CLAIM B
Equation (3) is coded as printed, with the judged (7). The corrected first term of (7) cancels between q and -q here, so this case doesn't test that correction. B survives C for the sum over z, and only for the sum.

4 to 6. CLAIMS D, E, A
- D: coefficients confirmed; see findings 4 and 5. fourth.txt gives -.553 for the exact energy; I get -.562. The difference is its finite s.
- E: settled. My program at d = .1: 3.3137 and .7315 (48 steps); theirs 3.311 and .731; exact 3.2355 and .7689. Negative averages are present at d = .001 for start waves y0 = 2.9 to 3.35. Together they carry -.00016 of the energy and +.00016 of the stress, so they don't spoil E.
- A: redone two ways. Shear plus streak solved directly, without the turning: energy 4.178, stress .703. The one-shear curve on another grid: 4.177, .702. Without streak: 2.860, .807. What it rests on, to be named with it: start round over all directions, no viscosity, streak steady and much wider than the swirls, streak gradient Gaussian, strength = rms, swirls don't act back. The weight over sizes drops out. For a streak of finite width 4 the exact values are 4.19 and .694.

7. CLAIM F AND THE LITERATURE
- F: in the stirred flow (T0804) energy is 14% and stress 25% too high. Here energy is too high and stress too low, for both strengths. So this case doesn't supply the cause. But it is one class of partner, without viscosity, fading, stirring, or the swirls' action on the streak. It can't exclude that the same fault takes part there. From the energy balance: in 2.2 the small swirls draw too much from the streak and too little from the mean shear.
- From memory, UNCHECKED: u_tt = u_x (heat equation sideways) is the textbook example of this growth, and problems of this kind are well-posed for very smooth (Gevrey) starts; the energy and stress of round turbulence in plain shear are classical rapid-distortion results; that second-order closures do badly for strong lasting random fields is known from Kraichnan's random oscillator. Whether the ripple growth is published for Kaneda-type closures I don't know.

WHAT THE RESULT MAY CLAIM
A. "In a steady, much wider streak on a uniform shear, without viscosity, small swirls that start round see one turned shear, so their energy and stress follow exactly from the curves of one plain shear. For Gaussian streak gradients with rms equal to the shear, at shear time 4, the energy is 46% higher and the stress on the mean flow 13% lower than without the streak."
B. "For streaks 4 and 8 times wider than the swirl and equal in strength to the shear, version 2.2's cross-stream memory, summed over waves and integrated to shear time 4, is about 7% short (|z| <= 3; 3% over all waves), where leaving out the streak gives 35% (26%) too long. Single waves are far off: answers of hundreds and more where the exact one is 4."
C. "When the partner is much wider than the swirl at a fixed gradient, version 2.2's equation for the memory amplifies ripples between neighbouring waves as exp(c s sqrt(ripple number) tau^(3/2)) without upper end, so it is ill-posed in Hadamard's sense for merely smooth starts. Mean shear or viscosity is enough to cause it; the exact average doesn't do it. At finite width the growth is bounded. For 2.2's own smooth start a limit appears to exist, with large false values at equal strength."
D. "Version 2.2 is exact at second order in the streak. At fourth order, for a round start and shear times 2 to 4, its energy and stress have the wrong sign. With linear answers in the exchange the sign is right and the size about a third."
E. As worded, adding "round start, streak much wider than the swirl".
F. "This case doesn't supply the cause of version 2.2's excess in energy and stress in our stirred flow: here the stress is too low."

WHAT IT MAY NOT CLAIM
- That 2.2 has no value, or no limit, for a wide streak, or that its answers grow without bound as the streak widens.
- That 2.2 doesn't let small swirls grow in a streak, or that agreement of d = .25 and .125 shows the waves converge.
- That C rules out 2.2 for flows with swirls of all sizes, or that it needs shear.
- That the full answers inside are the cause of the sign, or that the sign holds for every start and time.
- That streaks play no part in T0804.

NOT CHECKED: fading, swaying or ending streaks for E and F; the cap; a method of solution other than this grid and time step; a proof that the nonlinear limit exists; energy totals at s = S, St = 4 for d below .125; the finite-spectrum argument by a run; the ripple slope for pure strain or pure rotation by a run; the literature. verify_logs.py was not used (the programs are kept as .txt); I did not rerun form22's run.py or Gudrid's run.py as such, but called their solvers directly and compared. No tool refused anything.

APPENDIX: DERIVATIONS
a) The link. k = (1, ky, z), q = (0,0,+-d), C_q = D ex ex^T, 2 D d^2 = s^2, A = ex ey^T, nu = 0. c_q(t,r) = D tau ex, k.c_q = D tau, tau = t - s.
   m^T A = ey^T, so P B_m = [2 P q ey^T]/m^2 + P(ey - ky ex) k^T/k^2. Because m^T G_m = 0, k^T G_m = -q^T G_m. Every surviving term carries one q times D tau G_(k+-q), and the sum over +-q gives s^2 tau d/dz G:
       dG(t,s)/dt = ... + s^2 tau M int_s^t dr [d_z G(t,r)] G(r,s),   M = {2 P ez ey^T + (ky ex - ey) ez^T}/k^2.
   Within the plane normal to k, M has trace -2 z ky/k^4 and determinant 2(1 - z^2/k^2)/k^4, so at z = 0 its eigenvalues are +-i sqrt2/k^2. For a fast ripple, with H = int delta dr: H'' = i zeta mu s^2 tau H, where i mu = +-sqrt2/k^2. One root grows at the rate s sqrt(sqrt2 zeta tau)/|k|.
   Z enters through (A^T - A) k k^T/k^2 with j = +-d G_m^T ez: the same derivative under one more integral and without tau, so weaker by 1/(rate x tau). The first term of (7) is odd in q and cancels. h holds no neighbour.
b) Fading partner: tau becomes int f(r - r') dr' <= 2T. Then H'' = i zeta mu s^2 (const T) H, growth exp(c' s sqrt(T zeta) tau). Still no upper end.
c) Finite width: d_z becomes [X(z+d) - X(z-d)]/2d, zeta becomes sin(zeta d)/d <= 1/d.
   Spectrum: zeta s^2 becomes a sum over q of 2 D(q) q sin(zeta q), bounded if the sum of |q| D(q) is finite.
   Fixed speed u: s^2/d ~ u^2 d, which goes to 0.
d) General A: M = {2 P n (k^T A) - P (A^T - A) k n^T}/k^2, n the partner's direction.
   Pure strain: the second part is zero, mu = 2 n.P A k/k^2, real, in general not zero. Pure turning: with w = A k, M = 2 (w p^T - p w^T)/k^2, p = P n, mu = +-2i |p x w|/k^2. Both grow. (Partners taken as given.)
   Viscosity: -nu (m^2 - k^2) gives -2 nu s^2 tau (k.n) (n.d_k), without any A.
e) Smooth start: a part exp(-sigma zeta) times exp(c sqrt zeta) is largest at sqrt zeta = c/2 sigma, with value exp(c^2/4 sigma). With c = 4.6 (s = S), sigma about 1: about 200. With c = 2.3: about 4.
f) s^4: if X = <f(g^2)>, g Gaussian, the coefficient is (3/2) f''(0), f(x) = e(t sqrt(1+x)) for the energy and tau(t sqrt(1+x))/sqrt(1+x) for the stress.
Programs and outputs, in /tmp/claude-0/s/755704392552/scratchpad/judge_ill/ : mine.py, t1 to t11 (.py, .txt).

Ledger:
- Ada-0101-2. outcome "failed" may stay (the excess isn't explained). Change "why" to: "shown by three programs: summed over waves (yy, |z| <= 3) the memory is 7% short at equal strength, 3% over all waves; leaving out the streak gives 35 and 26% too long." Strike "no growth" and "the printed form ... doesn't [grow]": single waves reach 257 (width 4) and 2,000 (width 8) where the exact answer is 4; the sum over waves hides it. Strike "a second program" from "open". judged: with limits.
- Vivienne-0101-3. "Version 2.2 itself ... does not grow there" becomes "its sum over waves doesn't grow; single waves do". The rest of that line was not judged here.
- Vivienne-0101-4. "No usable value at the staked point" is wrong. At equal strength, shear time 4, with widths 2 to 8, 2.2 is 11 to 15% high in energy and 24 to 45% low in stress against the exact streak of the same width; both signs wrong, size line met. "its full answers inside the exchange cause that" becomes "with linear answers the sign is right and the size a third; the sign holds for a round start from shear time 2 on". judged: with limits.
- Vivienne-0101-5. Outcome "held" stays for the growth law (second program, other way in: ratios 1.37, 1.39; slope 2.35 against 2.32 by hand). Strike "It needs the mean shear": viscosity alone does it too. Add: growth survives a fading partner; bounded at finite width and, by hand, for finite energy; a smooth start appears to have a limit (answer at y0 = 2, z = 0 settling near 110 to 130 as d falls to .008), with single answers of a hundred to tens of thousands where the exact are of order 1. Note that the line at d = .125 was not met as worded. judged: with limits.
