# State of line `wildcard`

Kept by the line lead; the coordinator reads it at each strategy review. Newest entry first. Sketch-lane numbers in
this file are screen-grade and are never quoted as results.

## Now

- Lane: sketch. Foundation not yet settled (auditions allowed by the charter; this is audition 1 of 6).
- Lead session: launched 2026-12-11.
- Entry exam: not attempted. Audition 1 is an impossibility statement, not a transport rule, so the entry exam
  (channel and pipe from the foundation) does not apply to it; flagged to the coordinator.
- Audition 1: KEEP (screen-grade). Coordinator reserved D45 for it and ruled: claim lane as derivation + judge
  DERIVATION; entry exam not applicable; needs second-opinion judge ("judged, second opinion pending").
- D45 written on this branch (`reports/turbmom_derivations.md`), check script `validation/turbmom_d45_class_bound.py`
  + `.log`; prior-art report read (`prior_art_reports/wildcard_wake_jet_bound.md`); cites D46 (nonlocal, exact
  reduction). Sent to the coordinator for judge DERIVATION and the second-opinion judge.
- Next: answer the judges; then audition 2 (a transport foundation; the entry exam is owed by it).

## Log

### 2026-12-11, audition 1: a class theorem for the wake / plane-jet row (backlog I3)

**Idea.** In the thin-layer similarity equations of the repository (`src/turbmom/sigma.py`: N f' = -S w, with
w = F f/2 for the plane jet and w = xi f for the small-deficit plane wake, xi = y/y_half, F = integral of f), take
ANY closure in which the scaled shear stress is one fixed function of the local similarity state,
tau/U_s^2 = T(xi, f, f'), with T strictly increasing in f' and T = 0 at f' = 0 (class C; it contains every
eddy viscosity nu_t = U_s y_half N(xi, f) with N > 0, and every mixing length l = y_half L(xi, f)). Claim on paper
(ODE comparison): because F/xi lies strictly between 1/2 and 1 on 0 < xi <= 1, the two profiles can both reach
f = 1/2 at xi = 1 only if S_wake/S_jet lies strictly between 1/4 and 1/2. The benchmark needs plane jet
0.100-0.110 and plane wake 0.060-0.105 together, hence a ratio of at least 0.545 (row band 0.55-1.05). So no member
of class C passes the plane jet, the plane wake and their ratio together, for any constants. Requirements R1 and R3
say why the class is wide: with no transported field and no non-local functional, U_s and y_half are the only scales
a Galilean-invariant local rule has in these two flows.

**Requirements check (paper).** Not a rule, so R1-R10 apply to the class definition only: the class is stated in
Galilean-invariant, dimensionally consistent variables. It avoids repeating Result 58 (numerical, "of the forms
examined", velocity scale sqrt(tau_R) and width W) by being an argument over the class.

**The one cheap decisive test (written before running).** Script `sketches/a1_class_bound.py`: draw at least 200
random members of class C (random positive N(xi, f), random mixing-length laws, sharp-front and near-singular
shapes), solve both similarity problems by shooting for S with f(1) = 1/2, and record the ratio.
- KILL if any member gives a ratio outside (0.25, 0.5) at converged resolution (the paper argument is then wrong), or
  if the members crowd against 0.5 so closely that the band edge 0.545 is not separated in practice (supremum within
  2% of 0.5 would still be a theorem, but say so).
- KEEP if every ratio is inside (0.25, 0.5). Then also report the attained range, and what the same argument gives
  for the round / plane jet row (expected: no exclusion, bound (1/2, 2)).
Limits known in advance: the theorem does not cover a velocity or length scale that is a functional of the profile
(W, sqrt(tau_R): Result 58's numerical territory), a transported field, a non-local kernel, or a rule that senses
the jet's non-parallel strain (dU/dx, V).

**Outcome (2026-12-11, screen-grade).** 300 random members (smooth, rough, front-like, axis power laws, sharp steps
in xi and in f; m = 1, 2 and random 0.4-4): 295 solved, all converged at two tolerances (within 0.2%), 5 solver
failures (rough, near-singular N). **None outside (1/4, 1/2).** Attained range 0.29-0.497 (median 0.451); the upper
end is approached by top-hat-like members, as the proof says. Uniform nu_t reproduces the closed forms (ratio
0.446). Log: `sketches/a1_class_bound.log`. **KEEP**: goes to the claim lane as D45.
Open checks: the nonlocal lead's screen figure 0.50 for nu_t = c U_s b (asked which width b; with b = y_half the
closed form is 0.446); the coordinator's prior-art report.

**D45 (2026-12-11).** Upper end ½ sharp (top-hat family 0.4989); the lower end ¼ is valid but not sharp (members stop
at 0.33-0.39; θ is near 1 wherever the profile falls near the axis). Named classic members: uniform ν_t 0.446,
constant mixing length l = β y_half 0.443, ν_t ∝ f 0.456. The nonlocal lead's 0.50 (Villermaux closure, width
δ_ω) is outside class C (a profile functional), consistent.

**D45 judge report 1 (2026-12-11): SOUND WITH LIMITS.** Fixes 1-7 applied (reflection invariance H1 and the sign
convention; members restricted to N, L Lipschitz and bounded below incl. the axis; edge-width classical forms listed
as not covered; the 0.57 context sentence corrected to 0.55 and marked context; "sharp" -> "numerically approached",
part 4 now at two tolerances; S:wake_march named as not covered; random members described as an error detector).
Optional check done: Schlichting's edge-width mixing length gives 0.355 / 0.280 (outside C, further below).
