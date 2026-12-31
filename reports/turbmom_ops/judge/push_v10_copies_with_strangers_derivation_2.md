JUDGE REPORT  mode=DERIVATION  item="v10 copies with strangers, step 5"  commit=f1e6c0d075a8e35aee171aaffb637593c08491c8
(Gudlaug, second reading. Page: reports/turbmom_ops/push/v10-gas-of-swirls/both_ends/page.md)

VERDICT: UNSOUND (step 5 and section 4 as written; I did not refute step 5's conclusion)
Step 5 asserts and uses a product rule for all triples of waves, but its own assumption gives it only where the four trios are coupled, and incompressibility uncouples many of them.

FINDINGS (most serious first)

1. [decides] "w = 1 says (a.b).c = a.(b.c) for all k, p, q" does not follow (step 5, the displayed line). Two waves in one line have no coupling (u_p.p' = 0), and wave 0 is absent. A ring containing such a trio has no loop, so E6 says nothing about it. This includes k+p in line with q, e.g. k=(1,0,0), p=(0,1,0), q=(1,1,0): generic-looking waves. My run (NS cut to the four trios, settled, third order): flipping the factor of an in-line trio changes no average of the three other trios; with all four trios coupled the loop is non-zero (3D: generic, k twice, (k,x,-k); 2D: four cases). The assumption says "rings with a loop"; the proof drops the restriction. E3 gives no S = 1 for an uncoupled trio either.
Consequences in the sub-steps: (1) "L_a L_b^H take each V_p into itself ... made diagonal together. Every L_a keeps chi" is used on every V_p. For p = +-k the path goes through wave 0, and for p in line with k there is no trio, so the maps and their eigenvalues are undefined or zero there, while S = 1 gives them trace one elsewhere. The parts "named by chi" are therefore not defined alike on all waves as written. (3) picks a in V_k and b in parts without saying which part of V_k. (4) c(k,p) is undefined for in-line pairs, yet the cocycle and s are used on all pairs. The project's own judged sign theorem treats exactly these in-line trios separately (push/no-go/perdita/reply.md, step 4); step 5 cites it and does not.

2. [limits, decides the headline] E6 ring by ring is assumed, not derived, in a box. Step 2's ground ("losses, energies, couplings can be chosen at will") is false here: couplings are fixed by the wave vectors. E6 bounds the sum of (w-1) x loop over rings, and loops have both signs. Separating rings through arbitrary energies may work; the page does not argue it. "In short" says the whole first correction asks it and that in a box "none do": that is shown (at most) for E6 imposed on every ring separately.

3. [limits] Unstated or unowned in step 5: all waves means the infinite lattice (a cut box, as any computation has, is not covered, and the page does not say whether a large cut is); finitely many copies n; factors independent of state, losses, energies and strength; "the same for all components" (in "Assumed", missing from the choices table, section 6, and from "In short"). Section 3 declares the factors real numbers while step 5 speaks of phases |c| = 1.

4. [limits] "Such a c is s(k+p)/(s(k) s(p)) ... (for signs that is the judged theorem of push/no-go)". Phases are not covered by that citation: the no-go reply lists phases as open. The fact itself is standard for a full lattice; on the punctured one it needs the in-line treatment of finding 1. My check: one phase per coupled trio, reality imposed, rings with all four trios coupled, exact rank and small-prime torsion on cubes |k_i| <= 2,3,4 (2D) and <= 1,2 (3D): no phase survives that is not a renaming. So for commuting factors the conclusion holds on those cuts.

5. [decides section 4] "wherever r > 0 the ride of section 3 does harm again, so E1 isn't met either". Section 3's harm is derived (a) for frozen factors and (b) only "if the ride is itself a swirl of the copies". A swap rate is neither frozen nor computed anywhere, and the condition is dropped. The first reading's MAY NOT list includes "E1 fails for every such process, whatever carries the ride". "A rate that starts later passes E6" holds only for a rate that vanishes, or is of high enough order, at weak exchange. That nothing found fixes a rate stands. Not shown: that no later rate meets E1.

6. [minor] Lab entry: "w = 1 on all three ways ... makes the product of waves commute and associate". w = 1 gives no commuting; one factor per trio does (the page's own step 5). "What broke: that a partner from the crowd is as good as one from the flow" carries no class limit, against the first reading's MAY NOT list. Section 1 "It fails E6 in the class of section 3" and section 7 "the flow itself" are unqualified although small nets in that class pass E6 (step 4).

7. [minor] "Three ways ... each pair of ways is a ring" is right. When one wave comes twice, the (k.k) way does not exist; the other two still form a ring with a loop.

8. Held up. a.b = b.a for coupled trios with unequal waves follows from one factor per trio (for two copies of one wave it is moot: no trio). Where all the maps exist: the Gram argument in sub-step 2 (each L_a a multiple of one unitary), and the dimension-one argument in sub-step 3 for a in the matching part, are right. Check 3 is stronger than stated: I added all conjugations of the three slots to every order (16 choices per trio); two rings are never at 1 together. crossing.py and waves.py reproduce their logs exactly.

FIRST READING'S POINTS
Corrected rightly: headline narrowed to "on small nets some strangers survive"; both counterexamples now stated; ride condition in section 3; independence of losses and energies in step 2; the joins over each leg in step 4; changing factors labelled a sketch. Not carried through: section 4 (finding 5), lab entry (finding 6).
Its two counterexamples are not full boxes, so step 5 does not apply to them. In a box the other joins of the same waves add trios and rings; that excludes the analogues only if step 5's conclusion is established (finding 1). The page's claim that quaternions fail already on three waves does check (finding 8).

WELL KNOWN (from memory, not looked up): simultaneous diagonalisation of commuting normal maps; a commutative associative product graded by a lattice with one-dimensional parts is a symmetric 2-cocycle, trivial on free abelian groups; random couplings and the crossed diagram are Kraichnan's ground. No novelty claimed by the page.

WHAT THE RESULT MAY CLAIM
- "Where the four trios of a ring are all coupled, ring weight one says the two ways of joining those three waves give the same product."
- "For copies with one phase per coupled trio, on the cubic cuts I tested, ring weight one on every such ring leaves only a renaming of the waves." (my check, screen-grade)
- "That copies with matrix factors are n separate flows in a full box is argued in outline, not proved as written; I found no counterexample."
- "Three waves with quaternion factors cannot have two joins at weight one."
- "No way to fix a swap rate was found; none was taken."
- "No equation came out of this attempt."

WHAT IT MAY NOT CLAIM
- That step 5 is proved, or that in a box no strangers pass E6.
- That the whole first correction (E6), as a sum, asks ring weight one in a box.
- Anything about cut boxes with matrix factors, factors by component, factors depending on state, losses or strength, or walls or shear.
- That a later swap rate fails E1.

NOT CHECKED
A repaired proof on the punctured lattice (not attempted); matrix factors on any cut (my search from random starts, n=2, never reached all rings at 1, not even the separate flows, so it says nothing); whether different rings' loops can cancel at given energies; steps 1 to 4 again beyond what step 5 uses; the first reading's counterexample programs; prior work. The phrase "brief's E1 to E7" was read from the branch named in the task. No closed file or branch opened; worktree unchanged; my scratch directory removed. Machine time within the limit (under 30 minutes, one process at a time).

Programs (mine, removed with the scratch directory): loop = settled moment hierarchy of the four-trio truncated NS in helical (3D) or vorticity (2D) variables, loop taken as half the change on flipping one trio's sign; coh = one phase per coupled trio with theta(-t) = -theta(t), rows theta(k,p)+theta(k+p,q)-theta(p,q)-theta(k,p+q), compared with sigma(k)+sigma(p)+sigma(q), sigma odd, by rank modulo 1000003 and modulo 2..13; quat = waves.py's products over all 16 choices per trio, set intersections.
