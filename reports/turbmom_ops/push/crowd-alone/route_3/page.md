# Route 3: what the exact equations alone force on the crowd in shear (Kriemhild, 1 January 2027; unjudged, one hand)
**JUDGED 1 January 2027: sound with limits** ([report](../../../judge/push_crowd_alone_derivation.md), Brunhilde; only its safe wordings may be used). The freedom proof holds on finite nets with fixed waves, not for plain shear, whose waves drift; "completely free" in the plain words is too strong. The altered fluid parts from the real one at second order in time; m must go to 1 faster than p/k. "A theory built only on these properties can't be right" does not follow.
On paper. No flow stirred or marched. Programs here are linear algebra, one exact Gaussian average and two linear programs. No measured or simulated A, B, C looked at.

## Plain words
- The pair-average laws force almost nothing: A can be anything from 0 up to what positive energies allow, and the strength of the swirls is completely free.
- The reason: rare, strong events can supply any average of three swirls at no cost in the pair averages (already in our ledger for finite nets, T0727; re-proved here, and the shear added).
- The "multiply by lambda" argument is, in a plain shear, only a change of units. It does not touch A or B at all. It also breaks carrying by large swirls, so it does not prove what it says.
- A better twin exists that keeps every symmetry and carrying. What tells it from real fluid is that the real quadratic term is a product at one point of space (the field carried is the field that carries).
- C is not a separate unknown: C = (3/2) A (S l/u0). The unknowns are A, B and the swirls' size times shear over speed.

## 0. Words, and what is assumed
Mean U = S y, S > 0. u = (u, v, w) along x, y (gradient), z. K = <|u|^2>/2, u0^2 = 2K/3. e = loss per mass per time.
A = -<uv>/K, B = (<w^2>-<v^2>)/K, C = e l/u0^3, l = (pi/(2 u0^2)) int E(k)/k dk (integral length; E the energy spectrum).
Assumed: a settled homogeneous state with these averages; unchanged by z -> -z. "High speed": nu -> 0.
l must be the swirls' own length, not a box: if u(x,t) solves the equations in a shear-periodic box at viscosity nu, then u(n x, t)/n solves them at nu/n^2 in the same box, same S (check: every term scales as 1/n).
Same box, same high-speed limit, same A, B, C, but u0 smaller by n. So u0/(S L_box) is not one number.

## 1. The exact budgets (every one I could use)
Pressure: -lap p = 2 S dv/dx + d_i d_j(u_i u_j) (density 1). P_ij = <p (d_j u_i + d_i u_j)> = rapid R_ij + slow Q_ij, trace zero. e_ij = loss tensor, positive, trace 2e.
    uu: 0 = -2 S <uv> + P11 - e11      vv: 0 = P22 - e22      ww: 0 = P33 - e33      uv: 0 = -S <v^2> + P12 - e12
    sum:  e = -S <uv> = S A K                                    (so A >= 0, and C = (3/2) A S l/u0)
Rapid part, exact, Phi_ij(k) the spectrum (positive, k_i Phi_ij = 0): R_ij = 2S int (k1 k_j Phi_i2 + k1 k_i Phi_j2)/k^2 d3k.
 (Check: round spectrum gives d<uv>/dt = -(2/5) S u0^2.)
Fact: <w^2> and <u^2> appear in NO one-point budget outside the pressure and loss terms. B lives wholly in them.
Each wave: 0 = L Phi(k) + N(k) - 2 nu k^2 Phi(k), L = shear stretching, mean drift in k and rapid pressure; N = swirl on swirl, made of averages of three; int tr N = 0.
Spin budget: 0 = <w.s.w> + S<w1 w2> - S<w_i d_z u_i> - nu<|grad w|^2> (w spin, s strain). It is the k^2-weighted sum of the wave budgets: nothing new.
Betchov <tr s^3> = -(3/4)<w.s.w>, and e = nu<w^2>: identities of any solenoidal homogeneous field; they cannot tell two motions apart. Helicity: zero by mirror symmetry.

## 2. The allowed region
**P1 (positivity).** |<uv>| <= sqrt(<u^2><v^2>) with <u^2>+<v^2>+<w^2> = 2K gives
    A <= (1 - B/2)/sqrt2 for B >= -2/3;   A <= 2 sqrt((1+B/2)(-B/2)) for B <= -2/3;   so A <= 1 (at B = -1).
Every positive one-point tensor is a sum of waves across their wave vectors, so nothing more comes from incompressibility. Linear program agrees to 4 digits (region.txt).
**P2 (viscosity).** In a box e >= 2 nu k_min^2 K, so A >= 2 nu k_min^2/S. Goes to 0 at high speed.
**P3 (three-swirl averages are free).** Finite net, n wave pairs, real couplings.
 (a) The map {averages of three} -> {N(k)} has rank 4n - 2: only energy and helicity are missed (third.py: 50 of 52, 246 of 248; general n not proved).
 (b) Any third averages M (kept homogeneous by a random shift of place) can sit beside pair averages as small as liked: write M = sum m_r a_r a_r a_r; let u = a_r (m_r/p)^(1/3) with probability p, and -p/(1-p) times that otherwise.
     Mean 0, third average -> m_r a_r a_r a_r, pair average of order p^(1/3) -> 0. Add independently any field carrying the wanted pairs.
 So ANY positive pair averages with total production = total loss (mirror symmetric) satisfy every wave budget.
**P4 (the region at pair level).** 0 < A <= P1's bound, -2 < B < 2, and u0/(S l) ANY positive number (the wave budgets are linear in Phi), so C anywhere in (0, infinity).
 Proved for a finite net with any linear part L keeping the energy law. Not proved: endless waves; shear-periodic nets with drifting waves (time average needed).
**P5 (all orders, less).** Any list of settled averages linear in the probabilities is also met by "turbulent with chance q, laminar otherwise". A, B, l unchanged, u0^2 -> q u0^2, e -> q e, so C -> C/sqrt(q).
 So no such list, to any order, bounds C above (T0608). It says nothing on A or B. P3 does not go past pair level: at higher order only the top averages are free (T0791: toy, order six).
**P6 (for comparison, an ASSUMPTION: Q = 0 and e_ij = (2/3) e delta_ij).** Even then, with the exact rapid integrals closing vv, ww, uv, the region stays wide (region.py, inner approximation):
    B          -1     0      0.4    1
    P1 bound   1.000  .707   .566   .354
    with Q=0   .779   .609   .491   .308      (and A >= 0 down to 0)
 Linear action of the shear forces little by itself.

## 3. Two lawful motions
**3a. The lambda argument (end_to_end.md section 5), attacked.** In a plain shear, u solves the equations with swirl-on-swirl times c exactly when c u solves the real ones. So A, B, e/(S K) are UNCHANGED;
 only u0/(S l), hence C, scale with c. "The rate of loss changes with lambda" is false for loss per energy (it is S A in any settled state); true for loss against speed.
 In the page's own setting (c on crowd-crowd only, streak at 1) it is no change of units, but it then breaks an exact demand: a large crowd swirl stretches a small one c times as hard as a mean flow of the same gradient would.
 So it does not show that exact demands cannot fix the loss. Already on record: T0607 ("slow carrying does fix c = 1"); blackboard section 3, row 1.
**3b. A twin that obeys carrying.** Multiply the coupling of each trio by m(triangle shape), m smooth, m -> 1 when one side is much shorter than the others.
 Keeps: energy and helicity trio by trio; uniform-stream and turning invariance; the scaling; real dynamics (no negative energies); round stays round without shear; the linear action of the shear exactly
 (shear is the endlessly long side, m = 1); one and the same term for mean flow and swirls; pair region P4 (m nonzero).
 Differs: shown exactly (twin.py; 13 wave pairs, Gaussian lopsided mirror-symmetric start, m = 2 on the equilateral shape |k|^2 = 2):
    second time-derivative at t = 0:   d2<uv>/K  .997 -> 1.319;   d2(<ww>-<vv>)/K  -1.78 -> -3.04.   Energy stays exact.
 Adding the shear adds the same terms to both (cross terms are odd in a Gaussian). So from one start the two part at order t^2.
 **Not shown:** that the SETTLED A, B differ. Likely (a factor of shape cannot be absorbed in units), no proof; that needs the settled state itself.
**The separating property:** the real term is (u . grad)u, a product at one point. From it follow Kelvin's circulation law and fixed ratios between couplings of like-sized swirls; the twin has neither.
 If the settled values do differ (likely), any theory that fixes A, B must use the couplings of like-sized trios. Symmetry, energy, carrying and linear response see only the limits. (T0829: circulation at every state is the flow equation itself.)
**3c. Within real fluid.** Proved pairs: copies u(nx)/n (same A, B, C, other u0/(S L)); turbulent/laminar mixtures (same A, B, other C; statistics, not one history). Two turbulent states of one box shape with different A: not shown.

## 4. The least information that would fix them
- At pair level the allowed set has about as many dimensions as there are pair averages (4n - 1 before symmetry). So no short list of extra numbers closes the exact budgets; what is needed is N(k) as a consequence of the state, wave by wave.
- One-point shortcut, and its limit: given the settled P22 - e22, P12 - e12 in units S K, the budgets give A = (3/2) P22/(S K) (if loss is round) and <v^2>/K = P12/(S K). ww does not appear. These numbers ARE the answer; nothing smaller than N produces them that I can show.
- What must be excluded: (i) rare events (so: a statement about time, how long three swirls stay in step, or a bound on rarity; a bound put in by hand is a number); (ii) mixtures (one history, not a list of averages);
  (iii) the twin (so: the like-sized couplings of the real term must enter, not just its symmetries).
- For C alone beyond A: one length-over-time ratio S l/u0, which by (3a) needs the absolute strength of swirl-on-swirl, coefficient 1, carried into the statistics.
- In one sentence: **which settled state the dynamics reaches from a typical start, equivalently how long the real couplings let three swirls remember each other.** "Equivalently" is likely, not proved. I found no smaller proved substitute.

## 5. Choices
| Choice | What forces it |
|---|---|
| l = integral length | nothing; any intrinsic length gives C = (3/2) A S l/u0 with its own l |
| settled, mirror-symmetric, homogeneous state exists | nothing; assumed |
| finite net in P3 | nothing; only where it is proved |
| round loss e_ij | nothing here; used in P6 and section 4 only, assumed |
| Q = 0 in P6 | nothing; comparison only |
| m(shape), factor 2, equilateral, the start in 3b | nothing; a counterexample needs only one |

## What broke, what is open
- Broke: the hope that spin, Betchov, realizability or positivity add bounds at pair level; they are identities or already used.
- My first hand value for the rapid integral (4/15) was wrong; the program gave 2/5, which is right by hand too.
- Already known to us: T0727 (rare events), T0608 (mixtures), T0607 (rescaling). New here at most: P1/P6 regions for shear, that rescaling leaves A, B alone, the shape-factor twin as a counterexample with carrying kept, copies. Novelty in print not looked up.
- Open: endless waves; settled difference of the twins; whether degree-four laws with realizability bound A or B; an exact upper bound on S l/u0 for one ergodic state.
