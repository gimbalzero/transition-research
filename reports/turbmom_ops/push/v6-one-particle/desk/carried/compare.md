# How the two rivals will be compared (Tyra for the desk, 30 December 2026)
**Gate** ([report](../../../../judge/carried_checks_gate.md)): the exam as written here can't be drawn and must not be. Its changes are in amendment 2, at the end; where that and the text differ, the amendment holds.
**Written before either has a result.** Order fixed here; changes only before the first form is handed in, by a dated amendment. The desk grows neither form and gives no hint how to mend one.

## 1. What is handed in
Two pages: claim in words, equation with every symbol, kind of form (every state, stated starts, settled), choices with what forces each, unknowns against equations, what it needs as input. Committed, then the commit is named to me. "It can't be done on pair averages, because ..." is a full entry: its step goes to the judge, and steps 2 to 5 don't apply to it.
## 2. Exact demands
[checks.md](checks.md), all six, in the order 1, 3, 5 (the brief's deadly three), 2, 4, 6. Lines done by somebody who grew neither; a second reader before any "fails" counts. One repair, only if the equations force it; both attempts are reported.
**Fails one: stops there as written.** *Can't be tried* isn't a fail; it is counted and shown.
## 3. Unforced choices
Listed side by side by the judge, not by the authors: forms, weights, clocks, order of steps, which solution counts, what "slow" means. **A border between large and small, a number from any run, or an average of two theories puts a form out** (the brief). Otherwise fewer is better, and each is named. No score is made of the count.
## 4. Cost
For n swirls and for a channel between plane walls: unknowns, their variables, operations as a power of n, all counted by one hand for both. Nothing is out for its cost alone here; over 30 core hours at Re_tau 180 is said in words.
## 5. The exam
Only for forms that are still in, after a judge has allowed it. **The exam can fail a form. It never picks one, and nearness ranks nothing.**
- **Who.** Somebody who grew neither form and isn't the desk draws the flow and runs the exact answer. The desk writes the rules below and sees no value before both forms' answers are committed.
- **Flow.** Stated kind, unknown member: exact Navier-Stokes couplings on a small set of real waves in a periodic box, no walls. One group of like-sized waves, some stirred, and one larger swirl q, **unstirred**, at four size ratios between 1 and 1/8. Losses unequal. Waves, stirring, strengths and seeds are drawn after both forms are committed, from seeds that person alone knows; the hash of the seeds is committed first. The carrying exam of version 2.2 is a different flow, and nobody here reads its values.
- **Good enough first.** The exact run's own error (draws, half the step, twice the time) is written down before any form is compared. It must be below a third of the smallest line below, else more draws or no exam.
- **What each form gets:** couplings, losses, stirring. No average from the run, unless a form is of a kind that needs a start: then the same start for both.
- **What is read, at each ratio:** energy of every swirl; energy q pays or gets; exchange of like-sized trios summed. Beside them always: *plain pairs with whole memory*, *all energies equal*, *no exchange*.

| A form fails if, beyond three standard errors of the exact run | Why this line |
|---|---|
| an average it gives isn't possible | demand 6 |
| at any ratio its largest energy miss is greater than that of plain pairs | it was made to cure pairs' fault, and does harm instead |
| from ratio 1/2 to 1/8 its miss in the exchange of like-sized trios *grows* | the claim is about a carried swirl; it must not get worse as q comes nearer to a ride |
| it gives q's payment the wrong sign at any ratio where the exact one is clear of zero | the brake |
| no settled answer is found | "none found", after 100 starts and a second hand; reported in these words, not as "none exists" |

Two numbers of mine that nothing forces: three standard errors, 100 starts. They enter no equation.
- **Both fail, or both pass:** said so. Passing isn't evidence that a form is right.
## 6. One judge
Who grew neither, and hasn't judged this page: gets both entries, the desk's tables, the cost count and the exam, in one brief, names taken off. Rules on what each may claim, and whether anything here favoured one of the two.
**A leaning I see in my own checks.** Check 2 is passed by build by a form that holds averages at a given q, and check 1 by one that follows the fluid. So "can't fail" is written beside every pass where it holds, and those passes count for nothing in the comparison.

# Amendment 1: two proofs of "it can't be done" (30 December 2026, before the desk opened either page)
**State when this was written.** `checks.md` and sections 1 to 6 were pushed as 1af6fb9 before the desk knew that either rival had handed in. Since then Ada has told the desk one thing: both answer "it can't be done on pair averages", by different arguments. **Neither page has been opened by the desk at this commit.** There may be no form, and then no exam.

## How the two proofs are read
Each on its own first, in the same table, then side by side.
1. **The claim, in one sentence,** with every "for all" and "there is" spelled out: which class of rules; what the rule is given (pair averages at one time, at two times, with memories, with histories of what is outside); which flows or nets; settled or from a start; exact or up to a stated error.
2. **Each step:** follows, follows with a condition, doesn't follow. The first wrong step is named. An example is recomputed by a program that isn't the author's.
3. **The kind of proof:** (a) *two states* that agree in everything the rule is given and differ in what it must return; (b) *a demand* no member of a class can meet; (c) *an order of an expansion* that a class misses; (d) *a count* of unknowns. (a) excludes every rule told only that much, (b) and (c) only the class named, (d) nothing by itself.
4. **For (a), are the two states allowed?** Same couplings, losses and stirring? Settled or made up? If something outside differs between them, a rule that is also told of it isn't excluded.
5. **What is excluded, what isn't.** Tried on three things: plain pairs with whole memory; a rule told pair averages *and* the law of q; the exact answer itself. **A proof that also excludes the exact answer, or a rule known to work, is wrong or says less than it claims.**
6. **Is it known?** Our record first (`push/between-nets/`, `push/riding-pairs/` N1 to N3, `judge/no_go_pair_averages_derivation.md`), then print.
7. **Side by side.** Do they say the same thing, does one contain the other, or do they exclude different classes? Is there a rule that escapes both? Said only as a description of what is left, never as a proposal.
Which proof is "better" isn't asked. One may stand and the other fall.

## Demand 2, reported in three lines (Ada)
The demand stays, since it is exact. For anything examined on it:
| Line | What is asked |
|---|---|
| 2a. One passive swirl at a time | check 2 as it stands |
| 2b. Many at once | the same with several passive swirls; the form states its claim on their *joint* law, and the exact answer uses the true one. *Reference:* two independent frozen c1, c2 on the same pair k, p act as one with V² = V1² + V2²; fully tied ones (c1 = c2) as one with (V1 + V2)². For V1 = V2 = 0.707: 0.1722 against 0.2272 (frozen, by the formula of check 2) |
| 2c. The error's power in the size ratio | not a pass or fail: the power with which the form's miss falls as q grows larger than k, by hand, with what it rests on |

# Amendment 2, after the gate (30 December 2026; both entries were in, neither is a form, so no exam is due)
- **Section 3.** "Fewer is better" is struck. Each choice is named. The count decides nothing.
- **Section 2.** The judge of section 6 rules whether a repair is forced, before it is tried. No repair after the exam. After a fail the assumption that broke is named.
- **Section 5 is suspended.** Should a form ever come: before either form is handed in, the desk commits the exam's generator (all distributions and counts, size ratio and "like-sized" defined, stirring, strength, settled or from which start, whether q is stirred), the plain-pairs program, and each line as a formula with its norm, its swirls and its ratios. The drawer adds only the seeds. Each form's program, with grids, step and rule for picking a solution, is committed before the seed hash is opened. Each form's answer is converged within 2% at two resolutions. It is stated who runs it.
- *Lines.* "Wrong sign of q's payment" is struck: with q unstirred the budget alone decides it. "Largest miss greater than plain pairs'" and "grows as q comes nearer to a ride" apply only if plain pairs' miss, and its change over the ratios, stand clear of three standard errors; otherwise: can't tell. The first is reported as "worse than plain pairs", not as a failed exact demand.
- Pass or fail is reported per form and nothing else follows.
- **Section 6.** For the Ornstein-Uhlenbeck c of check 2, a form given q passes at every b by build.
- *Choices of mine that nothing forces, complete:* three standard errors, 100 starts, four ratios, one third, plain pairs as the yardstick, the span 1/2 to 1/8, "largest".
