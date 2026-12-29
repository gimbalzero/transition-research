LINES  round=v7-1  (Vigdis)  commit=6dd07ba

Nothing computed. F1, F3, S2-A/B/C and much of T3 are largely known from the card numbers. My lines rest on exact demands or growth laws, not on those numbers.

## A. Settled on paper (no large run)

**A4 F1.** The card says it "is Kraichnan's direct-interaction closure written as a process... not new". Line: write its two-time and answer equations for one trio. If they match DIA term by term, it is a form on record (page §11 item 6) and is retired as new. This is not a physical death. If any term differs, PARKED for a net test.
- It also "misses the slaved trio" (.295 where exact is 0). I do not use "must give 0" as a kill line: it would kill DIA, which works for isotropic turbulence at low Reynolds number. That is a change I made.

**A4 F2.** "Free choice, a gap: which quantity is recorded changes the answer." Line: if nothing on the card forces the quantity, it is not one equation: PARKED, not dead (published path closures make this choice too). No run.

**A4 F3.** "Energy is not kept" (10 to 22%). Line: show on paper that what one trio pays equals what the others receive, at finite amplitude. An identity means ALIVE on this point. No identity means run the check below. EDQNM and DIA keep energy, so the line spares them.
- Set-up: y'=-y-2(x1z1+x2z2)+f; xi'=-5xi+y zi; zi'=-zi+xi y; <f f>=30δ. 20000 draws, t=20 to 40, step .01, two seeds. Repeat with 4x draws and half step.
- DEAD if the imbalance falls by less than half on refinement. NOT STOPPED if it falls with the noise and step.
- If F3 cannot be rebuilt from the card (its programs are gone): NO DECISION.
- Also note which trio is "followed" when a swirl sits in many.

**All A4 forms.** "The followed set is not smaller than the flow" (7e9 against 1e9). This fails §11 item 4, which is a cost demand: PARK, not death.

**T3 A-all, A-x, A-x2.** The push has "no rate constant", and the fence "fixes shape, never <u²>".
- Exact limit: as swirl amplitude goes to 0 at fixed St in wall-free shear, Navier-Stokes becomes linear rapid distortion. A long wave then grows at rate κ|ω|, of order κq, which goes to 0.
- Line: FORM DEAD if the added push stays of order one in that limit. The broken assumption is that the wave acts fast enough to hold the state on the fence.
- Published check: "must equal rapid distortion" would kill LRR and SSG, which approximate the linear term. So the line applies only to a term claimed as an addition to an exactly carried linear part. That is my change.
- Separately: A-x "does not hold" and A-x2 "also slides". If their own runs break ω²≥0 on two grids, they have no solution as written.
- Worth another look if the wave's time is shown to be short against 1/S.

**T3 C.** "Needs E(k)... Not computed", and it has no push: PARKED. No homogeneous-shear data may be used.

**S2-A.** "Whole table possible: no"; "ran off"; "More states made A worse". Line: DEAD if a run-off or a scaled eigenvalue below -.01 survives half the step and errors do not fall with D. The broken assumption is the Gaussian weight.

**S2-B.** "Uniform ride... fails", and "This is the pair closure". Line: check that a random uniform ride changes the answer (R1). If it does, DEAD; it is on record either way. A fixed ride should cancel: check the card's "fixed" entry. This repeats DIA's known fault.

**S2-B′.** One sentence, about N³ memories: not built, fails the size demand. PARKED.

**S2-C.** With corotation and Σw=1, the card gives -uv ≤ (2/15)K (K is kinetic energy). Line: confirm the algebra. DEAD (this rate only) if the bound is under .2 and a cited thin shear layer (not homogeneous shear, no solve) has -uv/K ≥ .2. With no source at hand, NO DECISION. Weights, rates and K are also unknowns with nothing given.

## B. Runs, cheapest first

### T3 B
It already has "one missing number, κq/S", so at best it is PARKED. The test is the card's own: does the runaway survive more harmonics? Start from `cards/hallgerd/t7.py.txt` with `f1.py.txt`.
- Use 2H phase groups θj=πj/H. Harmonic h of strain obeys ∂t g_h = (-S g_y,h, 0) + h²κ² R_(x,y)z,h. Start g=1e-3(.6,-.8,0)cos θ. H=1 must reproduce t7.
- κq/S=3 and 10; H=1, 4, 8; to St 20. Steps .03 (κq/S=3) and .005 (10), then halved. Directions 36x72, then 72x144 at H=4.
- DEAD if max |g|/S passes 100, its log growth rate has at least doubled since |g|/S=10, and that time agrees within 10% across H=4, 8, half step and finer directions. Plain exponential growth does not count, since k-ε gives it.
- NOT STOPPED if it stays under 100 at H=4 and 8. Then PARKED for the number. Otherwise CAN'T TELL.
- Also report, per phase, whether spanwise stiffness returns to ≥0 after crossing, and the unpushed values beside it.

### S2's claim
This is about the surroundings. The quantity is r3, the number of states needed for 3% error over strong, multi-channel pasts.

**First:** run the counter with the trio x'=-5x+2yz+f, y'=-y-xz, z'=-z-xy, <f f>=40δ as the sea. This is only a counter check.

**Prods (8 channels).**
- 4 kicks u+=a b (|b|=1, added energy 30% of the sea's).
- 4 linear operators K u held for .5 (2 antisymmetric, 2 symmetric traceless, rms |Ku|/|u|=1).

**Outputs (8).**
- 4 linear c·u.
- 4 quadratic u^T W u.

**Pasts and futures.**
- 48 pasts, each 3 prods at random times in the last 4 units, random channel and sign, rng [17,seed].
- Futures at 20 times over 0 to 5.
- Subtract the unprodded run with the same noise.

**Counting.**
- Matrix H is 160x48, each output scaled by its rms.
- Two independent halves of 10000 draws; Heun step .05, then half step on the smallest size.
- Noise n² = |H1-H2|²/2.
- r3 is the smallest r with sqrt(max(0, |SVD_r(H1)-H2|² - n²)) ≤ .03|H2|.
- CAN'T TELL if n > .03|H| or r3 ≥ 30.

**Positive control (run before reading any sea).**
- u'=Ωu-.05u+noise (strength .1), Ω antisymmetric with frequencies uniform in [0,10]; N=8, 16, 32; source prods and linear outputs.
- It must give r3(32) ≥ 2.5 r3(8). If not, double the future horizon for control and seas alike. If it still fails: CAN'T TELL.

**Family R (random driven sea).**
- N=8, 16, 32, all triples, energy-keeping couplings as `round1/cards/ljufa/comp.py.txt`, rms rate 1, seeds [7,N,0..2].
- Losses log-spaced .1 to 10; noise strength 2×loss; spin-up 40.
- c random unit; W random symmetric, zero diagonal.
- Three nets, as I expect about ±1 state between them. Use medians.

**Family W (real waves).**
- Plane Euler couplings as `dividing.py.txt`, |k|²≤5, 10, 18 (20, 36, 60 real unknowns).
- Losses .02|k|². White forcing on |k|²≤2 with total energy input .02 per unit time.
- Spin-up 200; time unit set to the measured rms rate 1.
- Outputs are the linear and quadratic pushes on the four longest waves.
- Three noise seeds per size.
- Repeat with 4x forcing on |k|²=1 (an uneven sweeping ride).

**Lines.** The claim is STOPPED if, in either family:
- R: r3(32) ≥ 2.5 r3(8) and r3(32)-r3(8) ≥ 4;
- W: r3(60) ≥ 2 r3(20) and r3(60)-r3(20) ≥ 4.

NOT STOPPED needs both families to have largest/smallest ≤1.7 (log growth). Otherwise CAN'T TELL.

**Band claim.** In W, also keep only r3 sea waves of largest energy. "No band does it" is counted against if their error is ≤10% at 60. In R swirls are exchangeable, so this cannot fail there; report it only.

Beside each r3 give the error with no states. "All energies equal" and pair closure do not apply to a rank count. The states here are fitted to the run: diagnosis, never a rule.

**Fairness.** R alone is fair only to the claim, because dense random couplings average themselves out. Hence W and the control.

**Outcomes.**
- Stopped: S2's core is PARKED with a strike; small-state forms would need states growing with the sea.
- Not stopped: compressibility stands, and a way to compute the states is still missing.
- Can't tell: more draws or a longer horizon.

## C. Cores

**A4** (partners act as strangers, plus their reaction).
- No run: with F1 identified as DIA, a box test would give the same decision (PARKED) either way.
- Against the core: an exact follow of a real-wave system where records with the exact mean response, ride aligned, still miss transfer, with the miss not shrinking with system size or record count.
- Not against it: F1's ride miss (Eulerian records are unfair to the path version), or success on dense random nets (true by construction).
- PARKED.

**T3** (shape gives stiffness, and pushback restores it).
- Against: the exact finite wave with full history never restoring the stiffness at any κq/S, harmonics converged.
- Not against: A dying on wave speed, or C not being computable.
- A-x and A-x2 are one construction and B another, so that is at most two different ways: no CORE DEAD by the three-forms rule.

**S2** (pasts no prod can separate are one state).
- The definition cannot fail. The testable claim is that the number of states does not grow.
- A, B or C failing does not count against it.

## Not checked
- I ran no program, the cards' included.
- I did not read the judge reports or `disturbers/page.md` beyond search hits.
- DIA identity, rapid-distortion limit and published-model behaviour are from memory.
- Run times are not measured. Split the N=32 jobs so that none exceeds 20 minutes.
- No closed file was opened and the repository is unchanged. I removed only my own empty scratch directory.
