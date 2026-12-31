JUDGE REPORT  mode=DERIVATION  item=`push/system-behind/page.md`  commit=b04e8cd5  (Reinhild)

# VERDICT: SOUND WITH LIMITS
The core holds: the algebra for copies at places, the path system, and its second order. **Three conclusions are wider than their proofs and may not be used:** "no such system stands behind (3) to (8) or Kaneda's theory", "one linear Langevin equation can't serve (3)", and the closing either-or. One table row carries the wrong name.

## Rulings
**1. Copies at places: SOUND for one kind of system.** I derived it again. Zero energy per trio makes phi symmetric (40 random trios: two independent conditions, so phi_abc = phi_bca = phi_cab). Harmless carrying gives (V o x) o y = V o (x o y) = x o (V o y). Symmetric and commuting matrices share axes, so the copies are separate. "Averages don't rescue it" is also right.
 - *Assumptions:* quadratic coupling by the true b **with its two partners treated alike**; phi real, scalar, frozen, the same for all trios; every copy free to have its own uniform speed; no effect asked exactly, for all fields. "Random" isn't needed, nor is N finite if the coupling matrices are bounded. phi must not depend on size or direction.
 - *[limits] An unstated assumption.* Let copy b carry copy c, (u^b.grad)u^c, with the two roles kept apart. Energy then asks only phi_abc = phi_cba. phi_abc = w_b delta_ac meets every demand and isn't "separate fluids": one speed w.u carries all copies (checked, 1e-15). By hand, the general solution is groups of copies, each carried by one speed that is itself a true fluid, plus passengers. So nothing is averaged there either, but "forced to be separate" is false for that form.
 - *Limits N -> infinity: open.* At fixed N, a vanishing effect forces nearly unmixed copies (closed, bounded set of phi). That bound may weaken with N. Nothing on the page excludes growing N, approximate associativity, or an effect that vanishes only in averages. `assoc.py` shows only that plain random phi gets worse with N.

**2. The path system: SOUND.** By hand: D is antisymmetric in copy and wave together, so pressure does no work; xi = 0 leaves linear motion whole; a uniform speed drops out of D; the energy bound and G R(0) G^H <= R(t) hold.
 - *Second order equals (3) to (8): confirmed.* My own program (graded expansion against nested Gauss points), three cases, lopsided complex partners: no main flow, nu .15: 7e-13; general gradient, nu .08: 6e-12; simple shear 3, nu .05: 3e-9. Putting the quadratic part of D back changes nothing (3e-13), as the page says. Both programs run one copy; weight 1 for many copies is by hand, for N large.
 - *"Possible by construction"* covers averages over the system's own draws, of its own fields, by starting label, while the solution exists. It covers neither (3) to (8), nor the many-copy equations, nor averages by later place, nor given partners. That D D stays invertible isn't shown, so existence at all times isn't either.
 - *Many-copy equations [limits]:* the page claims them only "by Kraichnan's argument", and that is honest. The argument fits in form, since all products join two fields. But lam and W have no time derivative of their own, and D D may become singular. So: expected, not proved. "Possible" may not be carried over to those equations.
 - *"Nor a steady state by size"* is argued, not proved.

**3. "Where it breaks": SOUND for this family, UNSOUND as a general "no".** The commutator is right, and more simply than on the page: its leading part is quadratic in the wave acted on, while the part of D quadratic in xi gives only linear terms, so it can't cancel. New labels as joint derivatives need commuting couplings, for one frozen scalar phi.
 - **[decides] "No such system stands behind them" doesn't follow** for (3) to (8) or Kaneda's theory. Not covered: a separate field for every labelling time, matrix or per-trio couplings, couplings white in time, processes that aren't copies at all. Our own judged record already has a random process, white in time, that gives Kaneda's theory in round steady flow (`push/possible-averages/report.md`; 1.72 and 0.61, shear left out of the memory). The page lists it as a "way round", but answer line 3 doesn't say so.
 - *Widest safe sentence:* "In the path system with one frozen scalar coupling for all sizes, mixed copies can't be labelled anew by place; so this family doesn't supply a system behind (3) to (8)."

**4. Langevin sentence: UNSOUND as worded [decides].** Right: the loss *as written* in (3) starts at the nudge, so it can't be copied into one equation. Wrong: that one linear equation therefore can't serve. u(t) = int G(t,s) f(s) ds is one linear system for any family G. For smooth G with G(s,s) = 1 its loss kernel eta(t,r) follows uniquely from a Volterra equation and knows no nudge time.
 - *Counterexample from the page's own test:* at a = 0 the printed form gives dG/dt = -(4/15)(t-s)G, a loss that depends on s. One matrix rebuilds G for all nudges (2e-15), and exp(-(2/15)(t-s)²) is a possible average (its cosine transform is positive).
 - So neither "averages impossible" nor "a family of equations" follows. Only this shortcut to a proof is missing. The question stays whether C = G R, both halves together, is nowhere negative. The cosine test is right for round steady flow, wave by wave.

**5. Random uniform gradient: SOUND WITH LIMITS.** My own values: exact by power series and an exact Gaussian rule, no draws; forms from my own limit q -> 0. The coefficients in `uniform.log` agree. Page in brackets.

| s^4 at age 1 | a = 0 | .5 | 1 | 2 |
|---|---|---|---|---|
| exact | .02583 (.0243) | .01820 (.0174) | .01296 (.0126) | .00525 (.0052) |
| as printed | .00889 (.0088) | .00847 (.0084) | .00667 (.0066) | .00285 (.0029) |
| carried back, linear | .00889 (.0088) | **.01025 (.0093)** | **.00868 (.0078)** | .00381 (.0037) |

 - The page's s^4 numbers are finite differences in s, up to 6% low, more than their quoted errors. The conclusion stands: all forms agree at s², every listed one misses s^4 at the four a tested.
 - **[limits] Wrong name:** in `uniform.py` the word `blin` also switches on the linear bent swirl (`'bl' in choice`). So "carried back, linear", late ages included, is a *double* choice. My double choice gives .00945, .00787, .00374, as on the page.
 - **[limits]** "The late growth comes from rare strong draws" isn't shown: without the strongest 1% on each side the mean still grows, .58 to 1.73 (a = 0, ages 3 to 6; its log).
 - Dividing by the full answer: the breakdown is real, not a matter of step (mine stops at age 1.15, 1.13, 1.125 as steps halve, on a net of a up to 6; I didn't isolate its age at a = .25).
 - *For the choices:* this speaks against dividing by the full answer. It ranks no other: s^4 is beyond the order kept, and a gradient held for ever isn't a fluid.

**6. Table of demands: SOUND WITH LIMITS, for those tried only.**
 - *Composition isn't a demand:* the exact average breaks it too (.887² = .787 against .694, a = 0). Strike it.
 - *Small fast partner* and *equal sharing* hold by algebra, the first with its "if".
 - *"A system behind it: none"* must read "none from this family".
 - "Demands choose nothing" means: none of those listed picks one form. Possible averages of the solved forms and the start at S t^4, among others, weren't tried.

**7. The author's view: DOESN'T FOLLOW.** What follows: within this family, mixing and new labels exclude each other. Still open beside the two ways named: a direct proof, or a failure, of C = G R >= 0 for a solved form; other couplings; the page's own B. "Stop looking for a proof through a system" is advice.

## May be said
- "Copies coupled by one frozen real scalar phi, partners treated alike, can't be mixed, keep energy per trio and ignore each copy's own uniform speed, all exactly."
- "A path system with labels fixed at the start keeps energy, linear motion and carrying, and equals (3) to (8) at second order; two hands agree."
- "This family offers no new labelling. Whether another system stands behind (3) to (8) is open."
- "In a random uniform gradient held in time no listed choice has the exact fourth order (a = 0 to 2)."

## May not be said
- That no system stands behind (3) to (8) or Kaneda's theory; that their averages are impossible; that a cap is therefore needed.
- That large N is excluded; that all energy-keeping couplings force separate fluids.
- That the many-copy equations are proved, solved or possible; that system A works at walls or in steady flow.
- That the uniform gradient ranks the choices, or that no demand could ever choose.

## Not checked
The many-copy equations against draws; `full_copies.py`, `copies_four.py` and the late ages (logs read only); strong shear with given partners (not touched, as told); walls; circulation; the sources and novelty; candidates A to C beyond reading. `verify_logs.py` can't take .txt programs, so I replayed none; the checks above are my own (`sym.py`, `second.py`, `alg.py`, logs beside them). A first version of `second.py` had two indices swapped in the quadratic part; mended before the numbers above. No closed file was opened, nothing was refused, the repository is unchanged. The lab book entry of this commit repeats the first two of the three wide conclusions (lines 1112 and 1117).
