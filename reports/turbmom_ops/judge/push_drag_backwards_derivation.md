JUDGE REPORT  mode=DERIVATION  item=push drag-backwards, the drag asked backwards  commit=0a1f9dfbecef60b3a4248bfd413f319268982eff
VERDICT: SOUND WITH LIMITS (as a page of identities and a toy; there is no law and no prediction here to freeze)
The central identities are correct and I reproduced them by another route. Four statements are wrong or too strong as written
(findings 1-4), and the step from the toys to turbulence is argued, not shown.
"page" = reports/turbmom_ops/push/drag-backwards/page.md. My programs are in this folder.

VERDICT PER CLAIM
1a No continuous V on a set holding orbits of unlike drag: HOLDS. Integrate along each closed orbit. V must be continuous and
   differentiable along the flow.
1b No measurable V if there is zero-frequency power: NOT AS WRITTEN (finding 1).
1c The only free exact V's are stored things: NOT SHOWN, and contradicted by the page itself (finding 6).
1d Stirred case, sigma^2 = 2 eps<|grad V|^2_Q> and growth as eps^(-1/2): HOLDS, for V square-integrable and sigma finite and
   non-zero in the limit. That is a mean-square, Q-weighted statement.
2  "A stir from nothing, box first": A SELECTION RULE WITH SEVERAL PARTS, not one statement. Separation is argued only (finding 5).
3  <U> = mu - 2 pi eps rho(0): HOLDS exactly for every eps > 0, with rho the density per unit area of the complex a-plane. Both
   limits hold. The degree-2 band is a valid bound, but what is concluded from it is wrong (finding 2).
4a Shape equation: HOLDS with the stated factors, for a plane channel at fixed pressure gradient.
4b Fixed-shape waves: HOLDS, under conditions the page leaves out (finding 3).
5  Closure in another dress, duality, cost: HOLDS in substance; "the same program" as the background bound is not shown (finding 7).

FINDINGS
1. [decides 1b] page section 1, "no measurable V whatever ... [EXACT, given that hypothesis]". The hypothesis is zero-frequency power,
   which is a growth of VARIANCE. The argument needs the DISTRIBUTION of the integral to widen as sqrt T. They differ if V has no
   finite variance.
   Counterexample (cob.py): D-d = +1 for a time H, then -1 for a time H, then an exponential rest, with P(H>h) = h^-2. The running sum
   is a finite measurable V with one fixed law. Inserting that tail in E(V(T)-V(0))^2 gives growth proportional to T. Measured Var/T:
   .86, .94, .96, .90, .73 for T = 10, 30, 100, 300, 1000 (the last is cut by the finite sample), while the median of |integral| stays
   at .88 to .94. So bounded D, power at zero frequency and a measurable V live together.
   The sentence is right if V is square-integrable, or if the integral over sqrt T keeps a non-degenerate limit law.
2. [decides the band conclusion] page section 3, "gives only ... at eps -> 0, d anywhere between turbulent and laminar". V = U is also of
   degree 2 or less, and with E >= 0 it gives nu d <= F. The sharpest degree-2 bounds (ladder.py; V = al(U^2+E) + ga U is the only
   symmetric choice whose cubic terms cancel) are:
       F=2:   [.829, 2.000] at eps=.1, [.962, 2.000] at eps=.02;   page: [.829, 2.171], [.962, 2.039]
       F=.5:  [.238, .501]  at eps=.1, [.430, .500]  at eps=.02;   page: [.238, 1.262], [.430, 1.070]
   For F < nu mu, degree 2 therefore pins d to the laminar value as eps -> 0. The quoted ambiguity exists only for F > nu mu.
   "Higher degree cannot give an equality ... and the laminar point stays" is shown only for no stir, or fixed degree with eps -> 0. At
   fixed eps > 0 laminar flow isn't a stationary state, and no argument is given there.
3. [decides how 4b may be said] The proof (notes.md) is correct; I re-derived it: V' = -|U-U*|^2 + sum E_k(b_k.U* - mu_k) <= 0. But the page
   omits what it needs or doesn't claim:
   - Every wave live in U* must start with E_k > 0. This is in notes.md, not on the page. With one live wave absent at the start the flow
     goes to another profile: (.445, .177, .614) instead of (.633, -.125, .407) (waves2.py).
   - A profile on which no wave grows must exist (true if all mu_k > 0).
   - U* is unique, but the wave strengths need not be. With a duplicated wave E depends on the start (1.44/1.44 against 2.83/.05). The drag
     is unaffected.
   - "Nearest" is plain distance only because the toy's drag is -U. With a drag matrix A the march lands on the nearest profile in the
     A-weighted distance (-.012, -.450, 1.180), not the plain one. A viscous mean flow is of that kind.
   - The b_k and mu_k are given inputs, so "no number" means none beyond that table. Where it comes from is the unsolved part.
   - The end state is a steady state: U itself tends to U*, not just its average. No chaotic motion is covered.
4. [limits] page section 3, "One V serves both". For eps > 0 the identity has two unknowns, <U> and rho(0), so it does not determine the
   drag. The F < nu mu limit comes from solving the linear wave separately and putting U = F/nu in by hand (notes.md, "Contact term").
   It is a consistent identity at both ends, not a way to get both.
5. [limits] Section 2. The sentence bundles: an outside stir exists; it is non-zero at laminar; its strength goes to zero; the box goes to
   infinity first; and, unsaid, time goes to infinity before both. Its form is a further free choice, which the page owns up to.
   - Exact: a stir vanishing with the disturbance leaves laminar flow stationary; an additive one doesn't; global inequalities also cover
     laminar flow; the 3-mode counterexample has three kinds of steady state (five points, counting signs).
   - Argued: everything about patches, spreading speed and the order of limits. So "separates laminar from turbulent" is a conjecture.
   - The toy doesn't test it. Its laminar and wave states are never both stable, so the trap of two lasting states never arises in it.
   - White, isotropic stir is not defined for 3-D Navier-Stokes without a cut in scale (infinite energy input). The page lists the
     infinite-dimensional case only as not checked.
6. [limits] Section 1 says the "only" free exact V's are stored things; the Claim says the one that comes free is -ln r. No argument
   excludes others. At fixed pressure gradient the wall friction itself has the exact V = momentum, so whether V exists depends on
   which quantity is called drag. The page never defines D. In the toy d is the mean velocity <U>, not the drag nu U and not the total F.
7. [limits] Section 4, "the same program is the energy-stability / background bound". The constraint with all shapes allowed is that no
   disturbance energy grows on the profile; the usual background bound uses a differently weighted constraint and another
   objective. They are relatives. Equality is not shown and not labelled as argued.
8. [limits] "Keep only eigenshapes and it is Malkus". Eigenshapes change with U, so the fixed-shape proof doesn't carry over, and Malkus
   also adds a maximum principle. Similar structure, not identity.
9. [limits] Support by the committed marches (toy.txt) is weaker than "both limits" suggests.
   - F=2, eps=.02: the contact term is about 1e-4 and the difference is 3e-4, so the row does not test the term.
   - F=.5: the quoted right sides (.31, .47) are far from .253 and .433. They show a trend, not agreement.
   - F=2, eps=.1 is the one real test (.9412 against .9368, still closing).
   My stationary Fokker-Planck solution (fp.py, fp2.py) closes it: see CHECKS.
10. [limits] Section 4 is headed "Exact for Navier-Stokes" without naming the flow. u_tau = 1, 1/nu in front of W and the channel weight belong
    to a plane channel at fixed pressure gradient, with half-height 1 and the weight odd about the centre. Long-time use also needs r bounded
    and ln r/T -> 0.
11. [limits] Factor and name of rho. "The probability density of the wave's amplitude" would normally mean the density of |a|, which is zero at
    a=0. The formula needs the density per area in the plane. "sqrt(2 eps) noise" must mean unit noise in EACH real part (only the code
    says so); with a complex noise of unit total variance the term is pi eps rho(0).
12. [limits] Solvable "under ergodicity" is too weak: a fast enough loss of memory (or D in the operator's range) is needed.
13. [minor] "Written before any program": the folder has one commit, holding claim, program and output together. Git cannot confirm it.
14. [minor] Nearest ledger lines not cited: T0820 (mean flow set by the waves no other can invade, acting only through the mean) is nearly
    the fixed-shape idea; T0328 is Malkus. notes.md lists neither.
15. [minor] Numbers sit in .txt files, not in a log that verify_logs.py reproduces. Screen-grade.
16. [minor] Cost: the side 5e5 and 2e12 bytes are right for one dense matrix of a degree-4 expression. Symmetry and sparsity are not
    considered, so "no saving" is a statement about the plain method.

CHECKS I MADE
- Contact identity by hand: the generator of a is (U-mu)a.grad + eps Laplacian. Put V = ln sqrt(|a|^2+d^2): the noise part is
  2 eps d^2/(|a|^2+d^2)^2, whose mean tends to 2 pi eps rho(0). Boundary terms vanish: U^2+|a|^2 confines, and the density is smooth,
  because the second commutator of the noise directions with the drift gives the U direction, also at a=0. The noise part of ln|a| is a
  local martingale whose mean square diverges logarithmically, so the page's remark about it is right.
- Stationary Fokker-Planck equation, finite volumes, no identity imposed, finest grid (<U> against right side):
      F=2   eps=.1  .94061 / .94065        F=.5  eps=.1  .25365 / .25369        F=.5  eps=.02  .43260 / .43261
      F=1   eps=.1  .60034 / .60037        F=2   eps=.3  .70921 / .70926
  Two-grid change .84% at F=.5, eps=.1, and under .05% in the other rows listed. <U> also agrees with the committed marches
  (.9412, .2532, .4325).
- Limits: F < nu mu: rho(0) = (mu-U)/(2 pi eps), so <U> -> F/nu. F > nu mu: rho(0) tiny (1e-4 effect already at eps=.02), <U> -> mu.
- Committed fixed-wave part rerun: same digits. Committed F=.5, eps=.1 march rerun alone: .2535 (page .2532).
- Shape equation (reyorr.py, symbolic, one 2-D channel disturbance with a mean part): energy rate - [W/nu - nu|grad s|^2 terms] = 0;
  nonlinear part 0. No factor 2 is missing. Friction weight: int U = 1/(3 nu) - int(1-y)(-<uv>)dy/nu confirmed. By hand the same holds
  for the pipe and plane Couette flow (the laminar shear solves the same linear problem). It doesn't hold as written for boundary layers
  or other developing flows.
- Fixed waves need no fitted constant; b_k, mu_k and F are inputs. Nothing on the page is calibrated. Choices owned up to: noise form, complex
  wave, toy's shape, norm. Not owned up to: what D is, time limit first, plain distance (drag = -U).
- Prediction: none is given, so no band, no blind case, nothing to falsify for a real flow.

KNOWN ALREADY (from my memory; no source opened)
- 1a is the easy direction. Livsic's theorem is the converse (equal orbit averages give a V, for hyperbolic systems).
- Green-Kubo / Poisson equation, Freidlin-Wentzell, Orr (Reynolds-Orr), and friction weight (Fukagata-Iwamoto-Kasagi): credits fit.
- Fantuzzi et al. 2016: fits my memory (sum-of-squares bounds, vanishing noise). The vanishing-noise selector is older: Kolmogorov's zero-noise
  idea, studied as stochastic stability (Ruelle, Young and others). Not "theirs".
- MacArthur's minimum principle for competing consumers and Goh's function sum(E - E* ln E) for partly extinct communities: credits fit.
  The fixed-shape result is that known theorem for a consumer-resource system. <ln growth> = 0 for a survivor is ecology's invasion-rate argument.
- Malkus 1956 and Reynolds & Tiederman 1967 (real profiles not marginal): fits my memory.
- Shape/size splitting of ln r is Khasminskii's and Furstenberg's route to growth rates.

WHAT THE RESULT MAY CLAIM
- "No continuous V solves f.grad V = d - D on a set holding closed orbits or steady states of unlike average D."
- "In the one-wave toy <U> = mu - 2 pi eps rho(0) exactly, rho being the density per area at a=0; a Fokker-Planck solution confirms it."
- "For waves of fixed shape, all alive at the start and acting only through the mean, the mean flow goes to the nearest profile to laminar on
  which none grows; a known theorem of competition."
- "In a plane channel at fixed pressure gradient the disturbance's size drops out of the equation for its logarithm; this is Reynolds-Orr
  rewritten, and it does not give the drag."
- "The law of the shapes is left open; that is the closure problem."
WHAT IT MAY NOT CLAIM
- "Zero-frequency power excludes every measurable V" as exact.
- "The only free exact V's are momentum and energy."
- "A weak stir, box first, picks turbulence" as shown, or as one single statement; or that the toy supports it.
- "One V gives both the laminar and the turbulent drag."
- "Degree 2 leaves d anywhere between turbulent and laminar" without F > nu mu.
- "The drag is exact with no number" without "given the shapes and loss rates, in a toy that ends in a steady state".
- "Same program as the background bound", "it is Malkus".
- Anything about a real flow's drag, or that a closure or a saving was found.

NOT CHECKED: any source (none opened; no search); whether sigma > 0 or ergodicity holds for any flow; the box-first order; the many-mode formula
beyond the algebra of the second derivative of ln r; degree-4 bounds; the committed marches other than F=.5, eps=.1; verify_logs.py (no log to
run it on); T1088's numbers at their source.

Ledger: new line. Idea: ask for one function V with f.grad V = d - D instead of averages. Tested: on paper, plus a one-wave stirred toy and fixed-shape
waves (own toys, no flow). Outcome: holds with limits, no closure. Happened: no continuous V across orbits of unlike drag (exact);
<U> = mu - 2 pi eps rho(0) exact and confirmed by a Fokker-Planck solution, but rho(0) is a second unknown; fixed-shape waves go to the nearest profile on
which none grows (known competition theorem; all waves alive at the start; steady end state). Why no closure: shown, -ln r gives the shapes' balance,
not the energy-weighted stress. Open: the law of the shapes; whether a weak stir with the box first selects turbulence; a V of infinite variance
is not excluded. Related: T0820, T0328, T0608, T1088. Judged: with limits.
