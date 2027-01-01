JUDGE REPORT  mode=DERIVATION  item=push/what-is-kept-real/ rivals (ledger Ada-0101-11)  commit=0135a699  (Bertrada, 1 January 2027)
VERDICT: Ermintrude SOUND WITH LIMITS. Theophanu UNSOUND as written, core right. NO RANKING. Nothing here is ready to freeze: neither page predicts anything for a flow.
Ermintrude's rule does what it says, but exists only for swirls that don't act on each other. Theophanu's printed equations create energy as soon as two long waves are real, and keep one strength that nothing forces; her words, with one factor for all three members of each trio, do keep energy.

Marks: [H] by hand, [K] my program, [R] only read, [M] memory.

## 1. Claims against the demands
| Demand | Ermintrude: swirls given the kick | Theophanu: one drawn crowd (form C) |
|---|---|---|
| (a) energy | Holds for each drawn kick, and on average over kicks [H; K drift 1e-8]. "Copy" means all swirls sharing that kick, not one real copy | By her words: exact in each copy [H; K 1e-7, falls with the step]. **As printed: fails with two real waves** (finding 1) |
| (b) sliding | Law and rule turn together [H]. A held pattern wasn't tested (said) | Holds if the ages th don't know the place [H]. Tested by nobody |
| (c) squares | None negative [H, K] | None negative, trivially: real numbers |
| (c) number | None in the rule; the start is data | **Not met**: the strength th, with its "1", is free (owned), and it moves the answer (section 4) |
| (d) U one of many | **Not met.** Several waves have no closed form (said). With many partners and lifeless swirls it gives U' = p - integral of U, as pairs do [H]. With few it loses the steady round state that pairs keep | Shown only without trios inside the crowd, where the rule IS the true equations. With them: guessed, short memory, no run |
| (e) "given" | A third reading: given the whole push U would get without answering. Clear for one fixed push; total or pair by pair is open (owned) | None: nothing is averaged. So on the charter's own flow it is no rule "given the averaged others" |

Ermintrude's numbers I redid with my own code: truth/rule at N=1, U=0: .473/.461 (t=1), .519/.265 (t=2), .403/.282 (t=8). Round start: .897, .568, .838 where the truth stays 1. Her formula for m holds at every N [H; draws at N=3: 1.209 against 1.210, 1.140 against 1.145]. Right through t^4, first error at t^6 [H].
Theophanu's by hand: form A overdraws 16% (I get .157); form B gains <U^2> at rest; her averages have the right Markov-pair slope, if fourth moments factor.

## FINDINGS
1. [decides, Theophanu] **The printed rule leaks.** page.md lines 6-7: dv holds P_v N(U,U), but dU has no P_U[N(U,v)+N(v,U)]. In a trio of two real waves and one swirl the swirl is pushed and nobody pays. [H] Net with such a trio: +.03, +.14, +.38 on average at t = 1, 2, 4 of a total near 6, single copies change by up to 40. [K] Also N(U,U) in dU has no projection. Both lines are marked "exact"; her choices table ("exact couplings wherever U takes part") says otherwise. closes.py has one real wave, so it couldn't see this.
2. [decides, Theophanu] **The no-go is stated too widely**, and "either the kick's size vanishes as its payers run out, or the payers are drawn" doesn't exhaust the cases (section 2). She leaves out the needed condition that the mean force is bounded.
3. [decides, Theophanu] (c) isn't met: see E3.
4. [limits, Ermintrude] No-go right under her conditions, but "E bounded" isn't true of her own flow: its round start has no upper limit to the energy. It is repaired by looking only at copies with E below some value, if the kick is independent of E. Her conclusion "the copy's energy must be drawn TOGETHER with the kick" is wider than the proof.
5. [limits, both, and the ledger] "Energy closes only for swirls that aren't renewed" is **wrong as a statement of principle**. Fix any information I at the start. Let U be moved by E[force | I] and let each swirl obey its true equations, trios among swirls included, in that U. Then U gains U.E[force | I] and the swirls lose exactly that. [H] What is missing for living swirls is a closed form for that average. Redrawing at a fixed level does leak (right, same as Theophanu's form B).
6. [limits, Ermintrude] The rule doesn't keep equal sharing of energy, an exact steady state of this flow. She reports it; it belongs under "demands", not only in a table. It fades with many partners: N=64 stays within .015 of 1.
7. [limits, Theophanu] "One crowd, not more (shown)" is shown for form B. Her own form A has many copies and keeps energy in U plus bath exactly. What excludes it is a second demand: the bath may hold no more than the flow's crowd.
8. [limits, Theophanu] On every flow where C was compared with truth, C is the truth. Nothing tests its one physical claim ("strangers"). She says so.
9. [limits, Theophanu] More unknowns than the flow is not the problem; it has as many and costs more per step (owned). Then it isn't a closure for averages.
10. [minor] "Surprise": .56 against 1.00 is the exact trio against form A, no prediction of C (said). Ermintrude names none. Form L and the other dropped forms: read only, except A (negative in 9.0% at t=1, 5.5% at t=8: her 9% and 6%).

## 2. The no-go
**Proved [H]:** let U' = F + f and, in each copy, |U|^2/2 + e = E with e >= 0. Let F be bounded while U is bounded, and f a nonzero Gaussian whose law is independent of E. Then |integral of f| <= 2 sqrt(2E) + T max|F|. Take copies with E below any value that occurs: the left side has no bound, the right side has one. Contradiction. So the four together (Gaussian and ignoring E; energy per copy; e >= 0; bounded mean force) can't all hold.

**It does NOT exclude:**
- *Energy on average only.* No contradiction; ordinary pairs do it.
- *Kicks whose law depends on the copy*, on U alone included. Example with E fixed: U = sqrt(2E) sin(W), W a random walk: dU = -U/2 dt + sqrt(2E-U^2) dW. No swirl is drawn; the kick fades at the edge. [H, K] This matters for the parent's equation (2): its D comes from pairs around that U, so it isn't excluded merely by being Gaussian at given U.
- *Kicks that aren't Gaussian but bounded*: U = p sin t with |p| <= sqrt(2E). [H]
- *A mean force without bound at the edge*: 2E = 1, dU = -2U/(1-U^2) dt + dW stays inside forever, with a plain Gaussian kick. [H, K] It refutes Theophanu's wording, not Ermintrude's.
- *Ordinary pairs themselves.* There energy belongs to the many copies together and is exact on average; one member may gain. No clash.

**A flow that is fed and damped.** As stated (E fixed) it doesn't apply. It carries over in one case: if each copy's feed is its own S times its own uv, the feed is at most S times its energy, damping only lowers it, so E(T) <= E(0) e^(ST). At any finite T the same contradiction returns. [H] It doesn't carry over if the feed, or a renewal of swirls, comes from an average or a pool, nor to energy on average, nor (not examined) to random forcing from outside. Real kicks are neither Gaussian nor blind, so it says nothing about a real flow. It limits theories only.

**How much it bites.** Form A with N pairs as payers, overdrawn at the peak: 16% at N=1, 4.6% at 2, .5% at 4, 6e-5 at 8, 1e-15 at 32. [H, bath at its mean energy] An exact objection, a tiny one where many swirls pay.

## 3. Choices nothing forces
- **Ermintrude, owned:** what the kick is (total or each); condition set once at the start; kick as the only thing known. **Not owned:** nothing she writes forces giving up equal sharing for it; "given the whole push" is a choice of reading, with the truth itself as the other end.
- **Theophanu, owned:** th and its factor; white in time; independent, Gaussian factors; which waves are U. **Not owned:** whether th is settled or grows from zero at the start ("age" allows both, with different first slopes); that th may not depend on the copy itself (or equal sharing can break); the bath's size (finding 7).
- I found no fitted number and no sign of a choice made by a result. The pages do list nearly all.

## 4. Exam (line.txt, written first)
Net I: U; swirls x1, y1, x2, y2, z; trios (U,x1,y1; 1,-.5,-.5), (U,x2,y2; same), and wholly among swirls (x1,x2,z; 1,1,-2), (y1,y2,z; 1,-.4,-.6). Net II adds a second real wave V and trio (U,V,z; 1,-.6,-.4).
| Line | Ermintrude | Theophanu |
|---|---|---|
| E1 can it be written down from its page? | **No.** Swirls act on each other; she says "not solved". Neither pass nor fail | Yes, once I read mu as the settled loss rate at the start levels |
| E2 energy per copy | - | Net I holds. Net II: printed form **fails**, form by her words holds |
| E3 th times 1/2, 1, 2 mustn't move <U^2> | no such number | **Moves it**: .577, .631, .669 at t=2 (error .007 each), 9 errors end to end. t=1 (2 errors) and t=4 (3.9) within the line |
| E4 round start stays 1 | own flow: **fails** (.568 at N=1, .917 at N=8, both t=2) | holds: .993, 1.000, .980 (error .010) |
| E5 from a round start with unequal levels the swirls' energies begin with slope zero | nothing to apply | fails with settled th, holds if th grows from zero; page doesn't say [H] |
Printed, deciding nothing: truth on net I, U from 0: .723, .650, .601 at t = 1, 2, 4; C with factor 1: .713, .631, .648.
My first solver failed to converge at large chance factors; I replaced it, lines unchanged. At the exam's step energy per copy drifted up to 4e-3 (2e-2 with twice th), above my own 1e-6 line; with finer substeps 1e-7. The literal leak is ten thousand times larger.

## 5. The long-wave energy hole, energy asked on average
**Not a fault of principle, and more than bookkeeping: a term is missing from the swirls' equation.**
- *Not principle.* Ordinary pairs on the same trio, U one of the averaged waves, full memory: U^2+x^2+y^2 stays 2.0000 at every time printed, U^2 rising to .213, .566, .700 at t = .5, 1, 2. [K, two steps] So a Gaussian kick and a closed average account go together. With U kept real, Ermintrude's rule (lifeless swirls) and form B' close on average too.
- *A missing term.* Swirls laid on a given path of U don't know that U moves because of them. What they lose through U's answer to their own push is absent. Relabelling can't put it back: in (2) the swirls' levels themselves come out too high.
- *Size.* With N lifeless pairs, U from 0: the hole is p^2 (1 - cos t), of the order of U's own energy at every N. Each swirl's share is 1/N, so U's own motion is right at large N while the sum is not. [H]
- *Not shown by anybody:* a rule with U real and living swirls that are known by averages only and pay on average with nothing chosen. Also not shown that it can't exist.

## 6. Ranking: NO RANKING
By the charter's order, demands (a) to (c) come first. Theophanu's printed form fails (a), and by her words still fails "no number". Ermintrude's meets (a) to (c), but only where swirls have no life of their own, which is no flow; on the exam there is no rule to judge. Unforced choices and (d) don't separate them: each fails (d) in its own way. They also answer different questions: one averages swirls that don't interact, the other averages nothing. Nearness wasn't used.

WHAT MAY BE CLAIMED
- "Gaussian kicks whose law ignores the copy's energy, energy kept in each copy, no negative swirl energy and a bounded mean force can't all hold." For a sheared flow: also, over any finite time, if each copy's feed is its own.
- "Averaging swirls given the push they would have given keeps energy, squares and sliding exactly for swirls that don't act on each other. It fails to keep the round steady state with few partners; the fault fades with many."
- "One drawn crowd with one chance factor per trio, shared by all three members, keeps energy and equal sharing in every copy, provided every trio with a real long wave is kept whole."
- "On average the hole is a missing term, not a law against such a rule; ordinary pairs on the same trio close."

WHAT MAY NOT BE CLAIMED
- That kicks on a real long wave must be drawn with their payers, or that the gap in (2) can't be closed on average.
- That the no-go concerns a real flow, ordinary pairs, kicks that depend on U, or energy on average.
- That given the kick, energy closes only for swirls that aren't renewed.
- That form C as printed keeps energy; that it has no number; that its averages are pairs'; that it was tested as a closure.
- That either rule is solved for living swirls, several waves, shear or walls, or is better than the other.

NOT CHECKED: her complex tables except the round start at N=8; N=3 and N=128 tables; forms E, M, L; form B's run and B' spread (form B by hand at rest only); form D; literature and the -3/2 remark; viscosity; shear (bound by hand only); sliding by program for C; whether C's averages become pairs' with many partners; anything in a flow. Their programs were read, not run; they are .py.txt without committed logs, so tools/verify_logs.py doesn't apply. My pairs code: three waves, two steps, to t=2. I opened no closed file and committed nothing. The interim output of one of my own commands, which ran over time, was returned to me by the tool; I didn't open its file. I stopped only that command.

Programs: line.txt, exam2.py/.log (exam.py is the discarded first solver), hand.py/.log, last.py/.log in /tmp/claude-0/s/755704392552/scratchpad/judge_pays/

Ledger: Ada-0101-11, change: outcome "no decision"; judged "with limits"; why "shown: a Gaussian kick that ignores the copy's energy, energy per copy, no negative swirl energy and a bounded mean force can't all hold. Energy on average, kicks that depend on U, bounded kicks and ordinary pairs are not excluded. Given the kick, the account closes for any swirls that obey their true equations; only the closed form is missing for living ones. The drawn crowd keeps energy by its words, but its printed equations leak with two real waves (judge: +.38 of 6 at t=4), and its free strength moves the answer"; happened "No ranking: the first rule can't be written for swirls that act on each other and loses the round steady state with few partners; the second leaves one number open"; taught "On average the hole is a missing term in the swirls' equation (their loss through U's answer to their own push), not a law against such a rule; ordinary pairs on the trio close"; open "A closed form for living swirls given their kick; a rule with U real that pays on average with nothing chosen; what forces the crowd's strength and memory; several real waves; shear and walls"; proof: this report; reason_checked "in full".
