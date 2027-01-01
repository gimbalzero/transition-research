# Route 2: one swirl as a thing in space, stirred by its neighbours (Liutberga, 1 January 2027; unjudged)
**JUDGED 1 January 2027: sound with limits** ([report](../../../judge/push_crowd_alone_derivation.md), Brunhilde; only its safe wordings may be used). A = x/45, B = x^2/315 exact inside the form; only for stirring without memory, and the strong half of the table breaks that. C is never given.
Paper only: no flow simulated or marched. Computer used for linear algebra on the direction equations (crowd.py, run1/2.txt).
No data looked up or compared. Screen-grade until judged.

## 1. In plain words, with the picture
        y ^        / tube (line of spin, axis n)        neighbours: pull and turn it at random
          |     (@)/        ==> shear S                     (@)->        <-(@)
          |      /(@)       ==> (faster higher up)       ~~~~ sheet: layers sliding, normal m ~~~~
          +-------------> x (stream), z out of the page
The neighbours shake a swirl's direction over the sphere and stretch it (energy up). The shear turns every swirl the same
way and feeds the ones leaning along its pulling diagonal. Where the two balance gives the directions, so the stress.
**Found:** the directions depend on one number only, x = S/kappa (shear over stirring rate). The energy books then say
x A(x) = sigma, sigma = what the size loses per stirring. Nothing inside this picture gives sigma, nor the memory time that
turns kappa into a strain. So q/S is NOT forced here, and A and B come only as a curve B against A, not as two numbers.

## 2. The equations (x stream, y gradient, z span; R = <u u>, K = trR/2; A = -R_xy/K; B = (R_zz - R_yy)/K)
Neighbours' velocity gradient G: Gaussian, forgotten at once (gap G1). Round, divergence-free, homogeneous forces
    <G_ij G_kl> = kappa (4 d_ik d_jl - d_ij d_kl - d_il d_jk) delta(t-t'),   kappa = (2/15) q^2 tau,   q^2 = <e_ij e_ij>.
Strain and spin come together in a fixed ratio; no choice.
**The thing.** In a uniform gradient a sheet wave (normal m, velocity u in the sheet) obeys exactly, pressure included,
    dm = -(1 - m m) G^T m,    du = -G u + 2 m (m.G u),    d ln|u| = -a.G a   (a = u/|u|).
A straight tube is a bundle of such waves with m round its axis, so linear response of tubes and sheets is one object:
Phi_ij(m) = <u_i u_j at normal m>. Its equation is closed and linear (Fokker-Planck), and positive by construction:
    dPhi/dt = kappa L_stir Phi + S L_shear Phi - (drain) Phi.
A tube does NOT stay round under a cross strain; "tube = axis n, stress K(1 - n n)" (form F1) is an extra assumption.

**(i) Stirring alone (exact in G1).** For F1: dn = (1 - n n) G n, E grows as line length, dlnE = n.G n, giving
    f(n) = energy per direction:   df/dt = 2 kappa Lap_sphere f + 4 kappa f.
Direction spreads with D = 2 kappa, energy grows at 4 kappa, lines lengthen at 3 kappa (mean log), same for every
direction. Waves (F2): round energy grows at 4 kappa too (computed 4.0000).
**(ii) Shear.** F1: df/dt = -div_sphere( f S (1 - n n) e_x n_y ) + S n_x n_y f; the source is exactly -R_xy S. Waves: above.
**(iii) Steady.** Largest eigenvalue mu of L_stir + x L_shear; mu - 4 = x A holds to all printed digits (check).
Weak shear, exact: A = (4/15) S / (12 kappa) = x/45 (sudden-shear rate 4/15 times the round-off time of a second harmonic).
## 3. Three forms
F1 rigid round tube, direction only, neighbours round.
F2 all sheet waves Phi_ij(m) (exact tubes and sheets), neighbours round.
F3 = F2 with neighbours made of the crowd itself: <G_ij G_kl> = tau k^2 <Phi_ik m_j m_l> (one size k, one tau for all
   directions: choices). Round crowd gives the tensor above exactly. Solved by repetition to 1e-9.

    x = S/kappa     0.5      2        4       8       16      32      64
    F1  A         .0111    .0431    .0791   .124    .154    .158    .146
        B        -.0001   -.0020   -.0071  -.019   -.034   -.042   -.041
    F2  A         .0111    .0443    .0875   .163    .253    .312    .327
        B         .0008    .0121    .0426   .115    .206    .266    .289
    F3  A         .0090    .0365    .0751   .148    .227    .245      -
        B         .0006    .0093    .0326   .091    .184    .256      -
    weak shear:  A/x = 1/45 (F1, F2), .01795 (F3; looks like 7/390 = (21/26)/45, fraction not derived)
                 B = -x^2/1890 (F1), +x^2/315 (F2), +.00244 x^2 (F3)
Convergence: F1 degree 10/14 and F2 8/12 agree within 0.1%; F3 6/8 within 0.3% to x=16, 2% at x=32.
**F1's sign of B is the reverse of F2's and F3's.** The round tube was the failing assumption; drop F1.
## 4. The loop (iv), with exact energy books
Among swirls of one kind, what a swirl gains by being stretched its stretchers lose. So each Phi carries a drain that
returns the gain (4 kappa in F2; 3.9 to 4.2 kappa in F3), and what leaves the size is eps. Steady, per unit energy:
        x A(x) = sigma ,   sigma = eps/(K kappa).
If the drain is the same for every direction it moves the eigenvalue and no direction: curves of section 3 stand.
Then with tau = c/q (c: gap G1) and q^2 = K k^2:   q/S = 15/(2 c x),   u ~ S/k as in end_to_end.md.
q/S is a pure number **only once c and sigma are given**. x A rises steadily (checked to x=64), so every sigma in that
range has one steady state: conservation does not pick one. Rough, by interpolation (interp.txt), NOT a prediction:
    sigma     F2: x, A, B            F3: x, A, B
    1        7, .15, .10             8, .14, .08
    4       16, .25, .21            18, .23, .19
sigma = 4 would mean "all that stretching gives leaves the size". Nothing forces it: a stretched swirl is still there,
thinner by a continuous factor (sizes shrink e-fold in 1/(3 kappa)), and where "same size" ends is a free line.
**Reason the end is not reached:** direction equations are linear and homogeneous in energy. They fix directions from
S/kappa and say nothing on S/kappa. The one further equation, energy, needs the loss, which is a hand-down between
sizes. A picture with one size doesn't hold it. Same missing thing as end_to_end section 5.
## 5. Where else it isn't forced (even the curve B(A))
- The drain's direction dependence. An anisotropic crowd drains a round swirl unevenly; that is first order in the
  anisotropy, like everything kept. With an extra relaxation r kappa of the second harmonic, A = (4/15) x/(12 + r): even
  the weak-shear slope is open. It needs the answer of one swirl to another of the SAME size, which is no uniform strain.
  F3 shows the size of the effect on the forward side: slope 21/26 of F2.
- So B against A (F2: B = 6.4 A^2 at small A; F3: 7.6 A^2) is a statement of these forms, not of the fluid.
## 6. Betchov, and the memory gap
- Homogeneity alone gave the strain-spin ratio (second order) used above. Third order: <tr s^3> = -(3/4)<w.s.w>, both
  zero or both not. The stirred population has mean line stretching 3 kappa > 0, but a Gaussian, memoryless neighbour
  field has tr s^3 = 0. Neighbours "of the same kind" must carry that skewness. Inconsistent at first order in c.
- Betchov ties stretching to the flux but gives no rate: it can't set sigma.
- **G1, memory.** kappa/q = (2/15) c. With c near 1 the stirring is not a diffusion: corrections bring third moments
  (the skewness above) and nested pairings, and the directions depend on the statistics of the whole strain history,
  not on q and tau alone. Limit tau >> 1/q: lines align with the stretching axis of a frozen strain; no spreading law.
- Same size is assumed to act like a uniform gradient (G2). That is the reverse of the truth for equal sizes.

## 7. Choices and what forces each
| choice | forced by |
|---|---|
| Gaussian, memoryless stirring | nothing (G1) |
| neighbours act as uniform gradient; one size k | nothing (G2) |
| strain:spin of stirring | homogeneity, incompressibility (F2); the crowd's own Phi (F3) |
| swirl answers linearly (own self-action dropped between stirrings) | exact for one wave; nothing for a bundle |
| drain same for all directions | nothing |
| sigma, c | nothing |
| tau the same for all directions (F3) | nothing |
Exact demands: positive energies yes; uniform stream no push yes (gradients only); round stays round without shear yes;
turning the axes: F2, F3 are tensor forms, yes (solid rotation of a frame with Coriolis not treated); energy among
swirls kept: on the average per size by construction of the drain, not trio by trio. Viscosity left out throughout.
Wall: not treated. 2-D/3-D: Phi(m) is already three-dimensional and needs a transport term in space (not derived).

## 8. What would kill it
A measured or computed pair (A,B) off the F2/F3 curve in plain shear kills these forms. The core (neighbours' stretching
and shear balance the directions) is hit if the rounding rate of a sheet population in a like-sized crowd is not
proportional to one rate kappa for all its harmonics.
## 9. Dropped and counted
3 forms. F1 dropped (roundness fails: B sign flips against exact waves). F2 kept as the reference; F3 kept as the
self-consistent variant. Not built: finite memory; direction-dependent drain.
## 10. Open
sigma (needs sizes: route 1 or a ladder of sizes); the drain between equal sizes; finite memory with skewness.
QUESTIONS FOR THE LIBRARIAN: is the Fokker-Planck equation for Phi(m) under white random gradients plus shear in print
(it is near Kraichnan-Kazantsev and random rapid distortion)? Is A = x/45 against it known? Not looked up.
Ledger line: ledger_line.json (not entered: the checkout is read-only for me).
