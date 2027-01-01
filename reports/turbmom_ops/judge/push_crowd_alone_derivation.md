JUDGE REPORT  mode=DERIVATION  item="The crowd alone", routes 1, 2, 3  commit=f17d8f48
Judge: Brunhilde. [O] my own program or hand algebra. [R] only read. [M] from memory, unchecked.

**VERDICT: SOUND WITH LIMITS, all three. Nothing is ready to freeze: no route ends in a prediction.**
Every weight-carrying number I recomputed came out as printed. The faults are in what the pages conclude from them.

| Main claim | Ruling |
|---|---|
| R1: plain pairs diverge; K_o 1.7222; .777; 1 / 1.47 / 2.47; 1.57 and 1.25; g0 = .548 | **upheld** as results of this closure |
| R1: .777 as "the momentum spectrum" at small sizes; "this is Kaneda's" | **not upheld as worded** |
| R1: "no totals" | **upheld for the weak-shear expansion only** |
| R2: A = x/45, B = x^2/315, round tube B < 0, x not forced | **upheld**, exact inside the form |
| R2: "directions depend only on S/kappa" | **upheld only for stirring without memory** |
| R3: P1, P5, units argument, copies | **upheld** |
| R3: P3, P4 (loss and strength free) | **upheld on finite nets with fixed waves; not shown for plain shear itself** |
| R3: the twin parts from the real flow at order t^2 | **upheld** |
| R3: "so a theory built only on those properties can't be right for the real fluid" (the brief's wording) | **doesn't follow** |

## FINDINGS, most serious first
1. **DECIDES (R3). The freedom proof doesn't cover the charter's flow.** In plain shear the waves drift. P3 and P4 are for a fixed finite net. The page says so under P4 and in "open", but "Plain words" says flatly "the strength of the swirls is completely free".
   - The rank 4n-2 is a computation on a few nets, not a theorem. I confirm 50 (13 pairs), and 86 on two lopsided nets of 22 pairs [O]; 246 of 248 only read [R].
   - The rare-event construction is right by hand [O], if the wanted pair averages are strictly positive.
2. **DECIDES (R3). What the twin does and doesn't show.**
   - Recomputed by Wick's rule, without their cubature: .9968 to 1.3189 and -1.7838 to -3.0417 [O]. Energy and helicity hold to rounding; the rank stays 50 with the factor in [O].
   - It follows that no *derivation* using only the shared properties can give the real second-order change from a given start, because it would give the twin the same number. Such a theory could still be right for the real fluid by luck, or state only a bound.
   - For the *settled* A, B, C nothing follows. The page says "not shown" and "likely"; keep that.
   - DIA-type closures aren't hit: they carry the real couplings of like-sized trios.
3. **LIMITS (R3). "m smooth, m -> 1" is too weak for the carrying it claims.** [O]
   - A uniform stream and an endless uniform gradient are kept.
   - A large swirl of finite size 1/p leaves an error of (m-1) k u_p. If m-1 falls only like p/k, that is as big as its strain, p u_p. Then "a large swirl stretches a small one like a mean gradient" fails at leading order.
   - A smooth symmetric factor can behave so. m-1 must fall faster than p/k. The page doesn't state this condition.
   - *What separates the twin from the real term:* only the relative strength of like-sized trios, m = 1 for every shape. "Product at one point" is the same statement in space. Loss of Kelvin's law I only read.
4. **DECIDES (R1). .777 is not what small swirls settle to, by the page's own section 5.** Plain words 2 and 5 clash. The unforced part k^(-5/3-.548) outlasts k^(-7/3), so .777 is the coefficient of the forced part alone.
   - I get g0 = .5482, and no other real root between -.5 and 1 [O]. Complex roots weren't searched.
   - **T1041 already holds this**, for 1c *and for Kaneda at full strength*, d = .118 by three programs (lab book, 12-26). 2/3 - .5482 = .1185. It's a confirmation, not a new result.
   - T1041 also says the sign of d turns with the memory law. So "not even the small sizes are clean" is a statement about closures of this kind, not about fluid.
5. **LIMITS (R1). The number hangs on choices nothing forces.** [O]

   | variant | N |
   |---|---|
   | as printed | .7768 |
   | no memory source | .907 |
   | partners' lopsidedness left out of the answer | 1.434 |
   | both left out | 1.752 |

   The page owns these choices. "Nothing fitted" is true; "nothing chosen" isn't. Our record also holds another coefficient for the long-wave fading, 6/15 against 8/15 (Vivienne-0101-2), for a different followed variable.
6. **LIMITS (R1). It doesn't match the published calculation of the theory it names.** See "Held against numbers".
7. **LIMITS (R1). "No totals" is an argument about the expansion.** The size counts are right (.23 x0, 60%, 37%) [O]. It doesn't show that the closure can't give A, B, C at strong shear; the page lists that as open. B rests on size counting only; order 2 wasn't computed.
8. **LIMITS (R2). Memoryless stirring is the whole result.**
   - By hand: the stirring is 4 kappa + 2 kappa J^2 on the turning group. So *every* second harmonic fades at 12 kappa, and A = (4/15)x/12 [O].
   - With tau = c/q, S tau = 2c^2 x/15: about 2 at x = 16, c = 1 [O]. The strong-shear half of the table needs c well below 1. The page says c near 1 fails, but not that this hits its own table.
   - Route 1 finds *two* fading rates inside the second harmonic. That speaks against the core in R2's section 8 (one rate), though the settings differ.
9. **LIMITS (R2). C is never written down.** The page gives sigma, not C = loss x l/u0^3. And sigma and c aren't the only gaps: by its section 5, the direction dependence of the drain leaves even the slope and B(A) open.
10. **MINOR.** R1 has no committed output, only scripts. R2 names a ledger_line.json that isn't there, and calls F3 "F4" in its files. R3's region.py comment still says 4/15 (2/5 is right [O]). No `.log` exists, so verify_logs doesn't apply. R1's K_o was set beside a remembered published value; it's no target, and disclosed.

## RECOMPUTED, READ, REMEMBERED
- **R1 [O]**, own program, other grids, finite-strain differences: K_o 1.72219; x, y = -2.278, .906; N .7768; rounding 2.471, passing 1.471; rates 1.566, 1.249 (eigen 2.187, 1.290); zero passing at the static slope. By hand: the divergence p_low^(-2/3) for a -5/3 spectrum, the shear feed, the memory terms in |k|. *I used the same closure statement, so this checks the solving, not the closure.* Only read: that the kernel is exact at short age, the tensor-form check.
- **R2 [O]**, exact rational integrals over all orientations: 1/45 (both forms), 1/315, -1/1890. **F3's slope is exactly 7/390**, which the page only guessed. Own solver at x = .5 to 16 (waves) and 2, 8, 32 (tube): tables agree to 3 or 4 digits. Also q/S = 15/(2cx). Only read: F3 beyond weak shear, F2 above x = 16, the Betchov part.
- **R3 [O]**: P1 by hand; P1 and P6 by my own linear program (.779, .609, .491, .308); P5, units argument, copies, C = (3/2) A S l/u0 by hand.

## THE SIGN OF B, AND THE UNITS ARGUMENT
- A rigid round tube gives B = -x^2/1890; exact waves give +x^2/315. Dropping the tube is justified by the equations (a strained tube doesn't stay round), not by the result.
- x isn't forced: the direction equation is linear in energy, and the energy equation brings a new unknown.
- In plain shear a factor c on swirl-on-swirl is exactly a change of velocity units: A, B unchanged, C times c. So c still proves that budgets, dimensions and energy can't give C. Only carrying excludes c other than 1. Known since T0607.

## CHOICES NOTHING FORCES
- **R1, owned:** pair-level closure; followed variable; answer times one-time; where shear enters the memory; later ages of the direct term. **Not owned:** an endless -5/3 round state as the base; quoting the forced part alone.
- **R2, owned:** no memory; uniform gradient; one size; self-action dropped; even drain; sigma; c; one tau. **Not owned:** shear ignored during a stirring time; a stretched swirl stays in the crowd at its old size.
- **R3, owned:** length l; settled mirror-symmetric state; finite net; round loss and Q = 0 (comparison only); the twin's shape and factor. **Not owned:** how fast m goes to 1.

I saw no choice made because of a result.

## IS THE CHARTER'S END REACHED?
| | A | B | C |
|---|---|---|---|
| R1 | can't, at first order in weak shear | size counting only | can't, same argument |
| R2 | curve only; "x not forced" proved inside the form | curve only | not treated |
| R3 | free up to P1's bound, finite fixed nets | free, same | free, same |

**No numbers from anyone. No proof of "can't" for plain shear in general.** Each "can't" holds for its own way only.

## HELD AGAINST NUMBERS
- **R1, nearly like with like** (small sizes, weak shear). In the published two-number form [M for the form] R1 gives -.119 and **+.095**. prior_art.md [R] has .009 from the published theory and -.40 from its simulation for the second number. So R1 has the wrong sign against the simulation, and isn't the published theory's value either. Stress: .777 against about .60 in that simulation [M]; the published theory is "nearly twice" too large [R]. **The shape of the lopsidedness fails; why R1 and the published theory differ is unknown.**
- **R2, not like with like.** Our box (3:2:1, viscosity .04, net 20, streak and roll present but not counted) has A = .247, B = .04 to .05 [R]. At that A, F2 gives B = .20 and F3 about .25: four to six times too much. Plain shear in tunnels, still growing: A about .3, B about .15 to .2 [M]; F2 gives .25 there. A bad sign, not a formal failure.
- **R3** offers only bounds; all these values lie inside them.

## DO THE THREE AGREE ON ONE THING?
**Only as a way of speaking.**
- R1's closure *has* a memory and a loss rate (1/K_o) and still gives no totals: it stops at strong shear at the large end.
- R2 lacks loss and memory, but also the drain's direction and like-sized partners.
- R3 needs the whole exchange term, wave by wave. Its "equivalently, how long three swirls remember" is marked "not proved".

**Strongest joint sentence:** "None of three separate routes gives A, B or C; each stops where swirls of like size act on each other, and energy, symmetry and one-time pair budgets, as far as tested, don't supply that action."
**Must not be said:** that one thing, or two numbers, are missing; that memory and loss rate would close the problem; that three routes prove it; that A, B, C can't be had on paper.

## RANKING by the charter's order
**Route 3, then 1, then 2.**
1. *Exact demands:* R3 has no model to break them. R1 keeps energy trio by trio but hasn't shown non-negative energies. R2 keeps positive energies, but energy among swirls only on average.
2. *Unforced choices:* R3 fewest in its proofs, R1 five owned, R2 eight owned.
3. *End:* R3's "can't" is the widest, though not for drifting waves.
4. *Numbers* changed nothing in this order.

This ranks the arguments. It doesn't say which physical picture is right, and R3 offers no equation.

WHAT THE RESULT MAY CLAIM
1. "In the path-following pair closure as written, the part of the small-size momentum spectrum forced by weak shear is .777 S eps^(1/3) k^(-7/3). An unforced part fades more slowly, as T1041 had found."
2. "In that closure lopsidedness at the energy's slope goes round at 1.57 or 1.25 times the energy loss rate, by shape."
3. "For single waves stirred by round, memoryless, uniform gradients in weak shear, A = x/45 and B = x^2/315 exactly; a rigid round tube gives the opposite sign of B. S/kappa stays open."
4. "On the finite nets tested, without drifting waves, one-time pair budgets and positivity leave A (up to its bound), B and C free."
5. "An altered fluid with the same energy, helicity, symmetry and linear shear laws changes its stress differently at second order in time. Whether its settled state differs is open."

WHAT IT MAY NOT CLAIM
- .777 as a constant of real or settled turbulence, or as Kaneda's published result.
- Any A, B or C; F2 or F3 as a law for B against A.
- "Proved that A, B, C can't be had", for plain shear or for closures in general.
- "A theory built only on symmetries is wrong for the real fluid."
- "What is missing is one thing."

NOT CHECKED: whether the closure's kernel is exact at short age; complex slow roots; F3 at strong shear; the 62-pair rank; any paper (prior_art.md taken as it stands); T1041's own sources (not in this checkout; I read the lab book entry and the ledger line); novelty. The routes' own scripts weren't rerun.

OPENED beyond the worktree: nothing but my own folder. My programs: /tmp/claude-0/s/755704392552/scratchpad/judge_crowd/ r1.py, r1b.py, r2.py, r2b.py, f3.py, r3.py, last.py. No flow was simulated.

Ledger: for Ada-0101-8 (judged: "with limits"; outcome "no decision" stands), change these fields:
- why: "shown, each on its own route: weak shear leaves the large end open though that closure has its own memory and loss rate; memoryless one-size stirring leaves shear over stirring open; one-time pair budgets leave all three free on finite nets without drifting waves."
- happened: "Recomputed by the judge. Forced small-size stress .777, but an unforced part outlasts it (T1041 again) and the lopsided shape has the wrong sign against a published simulation. Waves: A = x/45, B = x^2/315; a round tube gives B the other sign. An altered fluid with the same symmetries parts from the real one at second order in time."
- taught: "A forced coefficient isn't a settled one while an unforced part fades more slowly. Symmetry, energy and pair budgets alone don't supply how like-sized swirls act on each other."
- open: "Strong shear at the large end; order two; drifting waves in the freedom proof; whether the altered fluid settles differently; why .777 differs from the published theory; complex slow roots."
