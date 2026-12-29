JUDGE REPORT  mode=DERIVATION  item=v3 box and stretching  commit=c261115ac661db41a86f8964109761e8a7514bb5
VERDICT: UNSOUND
The Statement and its proof are correct, but claim 2 drops premises it needs and claim 3, with the "Consequence" built on it, is false as a complete list.

Page = reports/turbmom_ops/push/v3-motion/stretch_and_repeat.md. Paths are under reports/turbmom_ops/.

FINDINGS (most serious first)

1. decides (claim 3, page:24 and page:32 "Above the wall layer the object can only be a crowd"). A third kind of motion is neither an average over a crowd nor a lone patch. It is one motion filling the flow, exactly invariant under stretching, repeating along the wall at each height with a period proportional to that height. With c=sD and n=ln y/ln s:
   xi = x/y - (c/s)(t/y) n ;  u = D n e_x + F(xi, z/y, t/y, {n}), F of period 1 in xi and z/y.
   Then u(gq) = u(q) + D e_x and u(x+y,y,z,t) = u(x,y,z,t). It is divergence-free if the fluctuation is the space curl of y*a(same arguments). My check (s=2, D=1.3, one choice of F, 1000 random points): stretch residual 3e-14, period-y residual 2e-14, fixed period 1 residual 2.6. It does not satisfy condition 1, because no one period serves all heights, so the theorem does not touch it. It is not shown to solve Euler or Navier-Stokes; neither are the page's two alternatives, and the theorem itself uses no equation. So "never repeats along the wall" does not follow from stretching about one centre.

2. decides (claim 2, "no single motion ... with a logarithmic mean"). A logarithmic mean is a property of averages. The proof needs the field itself to satisfy u(gq)=u(q)+D e_x at every point (and time) above y0 (page:11), up to infinite height. Nothing shows that a motion with a log mean must do this. The page's own page.md section 3 states its demand S on averages only, and page:24 lets averages repeat under stretching. So the theorem says nothing about a box motion whose averages repeat but whose field does not, including a chaotic one. "Chaotic motion in the box alike" (page:22) is true only for chaos that is pointwise self-similar about one instant, which is not what a statistically steady chaotic motion is. What claim 2 supports is "no motion that both has one box at all heights and is exactly self-similar".

3. decides (claim 2 as worded). It also needs the motion to carry the shear stress (-<uv> -> u*^2). That is in none of conditions 1-2 nor in the sentence. Without it, "without viscosity" is false: u = U(y) e_x with U = (D/ln s) ln y above y0 (anything below) is an exact steady Euler solution. It repeats in every box, satisfies 2 and has a logarithmic mean. The page's "-<uv> = 0" (page:21) is the contradiction only once a nonzero stress is assumed. The v=0 step also uses incompressibility and no flux through the wall, neither stated.

4. decides ("may get infinitely fine", page:4; "none is the clean limit", page:28). The result holds for one locally integrable field, so for a limit of finer and finer motions only if they converge strongly enough that <uv> of the limit field is the limit of <uv>. Fine-scale limits generally do not. Example: u = U(y) + cos n(x+y), v = -cos n(x+y). It is divergence-free with box 2*pi; it converges weakly to (U(y),0), which satisfies 1 and 2, while <u'v'> = -0.5 for every n (checked n = 4, 64, 1024). The example is kinematic, like the theorem. So a sequence of box motions whose limit is stretch-invariant only in the weak or statistical sense is not excluded, and it can keep its stress in the fine structure. That is the case the page says it set out to answer.

5. limits (the step at page:21, "Such motion can't keep itself alive ... JUDGED"). The cited line, theory_book/README.md:30, does not cover this use. Here the field is x-independent only above y0 and may be three-dimensional below, so it can be fed from below. The nearest judged text (judge/round_4_exclusions_derivation.md:38) is about endless stacks of copies in uniform shear, with viscous decay. The record's own wording is "dies unless shorter motion feeds it" (ideas/round_4/marks.md:31). Without viscosity it is also false for streaks: u = f(y,z) e_x is an exact steady Euler flow. Condition on the outcome:
   - Box in BOTH x and z: the step is not needed. u=u(y,t), continuity and zero wall flux give v=0, so there is no stress (with finding 3's premises). Claim 2's narrow form survives this way, for steady, periodic or chaotic time dependence.
   - Only a length, or only (X,0,T), so that variation along z remains: the page's chain does not establish it. An x-independent field with v,w not zero can carry stress above y0.

6. limits. At finite viscosity condition 2 is practically never met by an exact solution. Applying g to Navier-Stokes leaves a viscosity nu/s, so it requires grad(P) = nu (1/s - 1) laplacian(u). A box flow u(y,t) with U'' = -D/(y^2 ln s) cannot satisfy this with the x-momentum balance. The page does not say that its hypothesis is an inviscid or limit property. Finding 4 then limits which limits are covered.

7. minor. page:11, "c = D for the change of frame that goes with the speed gain", is wrong. Under g, dx'/dt' = dx/dt + c/s, so c = sD. The proof uses only c != 0, so it is unaffected.

8. minor. "Another centre of stretching changes nothing" holds for centres at heights <= y0. For a centre above y0, gq can be lower than q and the step "g q lies higher still" fails there.

9. minor. No table of assumptions or choices, which this mode and rule 11 ask for. The unforced choices are: one period at all heights, pointwise rather than statistical self-similarity, unbounded log range, and a single factor s. There are no constants. check_shifts.py has a .out but no .log, so verify_logs.py SKIPs it; run directly, its output is identical to the .out.

10. minor (prior art). "I expect the fact to be known", with "outside: not searched", is honestly labelled. "Its use here may not be" is unsupported either way. From memory, not checked: that a fixed box cannot hold a log layer far beyond its own size is familiar (attached eddies, minimal-span channel studies). The page should not be read as having established novelty.

THE QUESTIONS, BRIEFLY
- Proof steps: correct. Condition 2 is used at q and at g^-1 p g q (same height, both >= y0), and condition 1 at height s y. The composition and order give (X/s - cT/s^2, Z/s, T/s); the induction is right. The lemma (integer multiples plus continuity of translation in L1_loc) needs no smoothness. A discrete s suffices. The mixed case with T is right; c is unchanged by a Galilean change of frame, so c != 0 is meaningful.
- Conditions 1 and 2: they ask more than a person means by "repeating motion with a logarithmic mean" (findings 2 and 1). Also, a finite log range gives no contradiction; the page concedes this.

WHAT THE RESULT MAY CLAIM
- Claim 1 as stated (locally integrable field, both conditions, centre at or below y0), including the three listed cases.
- An incompressible field with no flux through the wall, with one box in both x and z at all heights, that is pointwise invariant under the stretching at all y >= y0, has v=0 there and so carries no Reynolds stress. It therefore cannot be a flow whose motion must carry u*^2.
WHAT IT MAY NOT CLAIM
- That no box motion can have a logarithmic mean, or that chaotic box motion in the ordinary sense is excluded.
- Anything about weak or statistical limits of infinitely fine motions.
- That only crowds or lone patches remain, or that "which motion?" must become "which crowd?".
- That the x-independent step is covered by a judged result, or holds without viscosity.
- The case with a length but no width.
NOT CHECKED: judge/neighbouring_bursts_derivation.md beyond two grep lines; the page's record search beyond a few greps; lab_book.md for a source of blackboard line 30 beyond greps; outside literature (not searched); existence of any dynamical solution of the form in finding 1; no sealed, scores, closed or runs/v3 files opened.
