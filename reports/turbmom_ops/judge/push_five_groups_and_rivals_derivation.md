JUDGE REPORT (Mildburg)  mode=DERIVATION  item="push five, groups kept whole and the crowd that could exist, with the comparison of the two rivals"  commit=acf2798da21076798e13df7870ee0b3f40f26a25

VERDICT: **SOUND WITH LIMITS.** The bold claim is too wide as written; the group form and the side fact stand.
One sentence: for finitely many copies, and a net held together by four-trio loops, the claim can be proved if two-time or stirred averages are asked for; without those words it is false (two counterexamples), and the page's own evidence was numerics up to N = 3.

Marks: [H] my algebra, [K] my own program, [R] the committed program run by me, [C] read from committed output. Page = reports/turbmom_ops/push/five/ermenburga/page.md. Programs and outputs: /tmp/claude-0/s/755704392552/scratchpad/judge_groups/ (lines.txt written before the runs; d.py and e.py added later without a line).

# PART A

| Claim | Ruling |
|---|---|
| 1. Steps 1 to 4 | SOUND WITH LIMITS (what is asked of the crowd must be said) |
| 2. Step 5, seven waves | Right as numerics to N = 3. Now proved for every finite N if two-time or stirred averages are asked [H]; open for unstirred energies alone at N >= 4 |
| 3. The bold claim | UNSOUND as written; SOUND with the conditions in finding 1 |
| 4. Group form | SOUND: a real system, energy kept trio by trio. "(1) inside groups" is overstated |
| 5. Table | SOUND as screen numbers; shows no gain over pairs |
| 6. Lone unstirred trio, 3/2 | **PROVED** for energies. Both stated failures are true; the files cited for the two-time one don't show it |

## FINDINGS

**1. [decides] Claim 3 goes beyond claims 1 and 2, and is false as written.** Two crowds with given ties, not the flow:
- *No four-trio loop.* Two trios share one wave; two copies; the second trio meets the shared wave in a frame turned by 45 degrees. Every weight through g^4 is 1, in all second averages, yet it isn't the flow: energies differ by .017 at times 4 and 6 (scatter about .002) [H, K e.py].
- *Unstirred energies only.* Pairs with a chance strength th per trio, <th^2> = 1, <th^4> = 3/2, independent between trios. Right through g^4 for one trio, and for any net without a four-trio loop [H, from finding 5]. The page names this crowd itself for one trio, and doesn't see that it contradicts the bold sentence.

What can be said instead is stronger than the page's numerics. **Proof [H], finite N, ties fixed or drawn:**
 a. With two-time or stirred averages the fourth power fixes every weight, those inside one trio too (rank 56 of 56 on seven waves [K]). So each trio has <tr P>/N = <tr P^2>/N = 1, hence P = 1, and its own loop is 1.
 b. Equality in Cauchy-Schwarz for that loop, taken along each of the three members, makes all M_a M_b^T and M_a^T M_b symmetric (M_a = the tie with the first member's copy held). They then commute, and the tie is N turned copies. [K: N = 2, 3, 4, 24 of 24 solutions are copies, to 1e-15.]
 c. On a loop of four different trios A = B then reads R34(k3,k4) R13(k1,k3) R14(k1',k4) = 0 for k1 not equal k1', where R are the turns between the trios' frames. So every turn is a permutation with signs.
 d. On seven waves the permutations and signs can be named away (earlier/ties.out; signs by counting over two values [H]). So the crowd is N copies of the flow.
 The same holds on any net where every two trios sharing a wave lie in a four-trio loop and those loops leave no tie free. The page's own count finds none free on three real-wave sets; the smallest 2-D set has one free.

**2. [limits] Crowds left out that the page doesn't list.**
- Endlessly many copies. "N finite or not" is right for the Cauchy-Schwarz bound, not for step 5: a limit where weights only tend to 1 isn't covered by the numerics or by my proof.
- Direct ties among four or more waves (of strength g^2), and ties whose strength depends on g.
- Straight exchange between copies of one wave, or noise and brakes put in from outside.
- Waves with several components, where two different trios share two waves. Then loops with repeated trios appear and the count in step 4 is different. Navier-Stokes is of this kind.
- Unequal copies, non-Gaussian starts and ties moved by the swirls are listed.

**3. [limits] Claim 1, step by step.**
- *One tensor for the three members.* The page says energy demands it. Energy alone doesn't: for given corners it asks only C1 Phi1 + C2 Phi2 + C3 Phi3 = 0. But nothing needs to be chosen: exactness at g^2 gives <Phi_i.Phi_i>/N = <Phi_i.Phi_j>/N = 1, because kick and brakes carry different products of energies; so the three are equal [H]. The ansatz is a consequence, for the wrong reason given. (Energy plus a second conserved square with unlike weights also gives it.)
- *Constant ties.* Right if two-time averages, or energies for every loss, are asked [H]. Lossless energies alone ask only that the integral of Phi from 0 to t has length t, which a turning tie can meet.
- *Nesting lengths, "at most 1", "1 only if A = B".* Right [H], also for drawn ties, on average and then in almost every draw. The bound needs the nestings of *different* trios, which step 4 fixes.
- *Step 4.* Confirmed by my own list, with no corners in it: 56 graphs, rank 49, all free directions inside single trios [K]. Its real content: unstirred energies leave them free, two-time or stirred averages don't.

**4. [limits] Claim 2.** Mine, exact derivatives, only the forced conditions: N = 2, 65 of 65 starts solved, all copies; N = 3, 19 of 31, all copies; N = 4 (the page's timed-out case), 1 of 10 solved, a copy [K]. One solution at N = 4 is thin. Separately, if P = 1 is given, steps b to d prove it at every finite N, so a non-copy would need P not 1. Sign ties of the matrix kind at N = 4 exist on one tetrahedron (own loop .5, 0 or -.5 in the kinds seen, never 1 for a non-copy) and not on seven waves: 23-dimensional solution space, 200 samples, all copies [K].

**5. [holds, decides claim 6] The 3/2 is a theorem.** [H, K a.py] Go back in time one exchange at a time. For each order of exchanges and each product of start energies the corners are a common factor, and losses only make the strengths functions of time. There are 18 such equations; in every one the loop count is half the nesting count. So it holds for any corners (energy-keeping or not), any losses, strengths that change in time, at all times, given independent Gaussian starts.
- Two times: it holds while at most three exchanges lie after the earlier time, and fails when all four do. <x(t)x(0)> breaks it with no loss at all. Stirred: fails.
- **[minor]** Page: "fails ... for two-time averages (fast2.out, dbg3.out)". True, but neither file shows it: dbg3.out holds equal times only, and every unstirred two-time row in fast2.out *passes*, because those starts have an empty wave. The failing rows are all stirred.

**6. [holds] Claim 4, existence and account.**
- [H] Copies that don't keep T are equally many for its three members, since a kind keeps whole trios. One drawn tensor among them keeps energy exactly. With many copies the partners are strangers, kicks are independent between copies and Gaussian, and kick, brake and their averages over *all* kinds in the pool are those printed. Energy per trio then closes after averaging over the pool: the sum is (c1+c2+c3) times one common integral. It closes for the pool, not for each kind: one kind can gain from another.
- [K c.py] I built the crowd itself, 6 and 12 copies of each kind, drawn ties. Energy drifts at most 2e-5 in any draw. Its mean energies are near the page's large-crowd numbers (finding 8). So the assumed many-copies equations are right at this accuracy.
- *Missing condition:* the fractions of the kinds holding a wave must add to 1 for every wave. Not every choice of groups allows that, unless copies that keep nothing are added.
- "Equal weighting of kinds" follows from the pool, no further choice; the fractions themselves are a choice.

**7. [limits] "(1) only for loops inside groups" is too kind.** Inside a group a loop has weight f, not 1. The loop inside a single trio too: 1/3 in the table's case. So at g^4 the form is wrong for every trio in the net. It meets (1) only when the group is the whole net (one trio alone, for instance). In the brief's terms (1) fails.
"Nothing forces the group" holds for this form and the demands used; it isn't a proof that no principle could. "No common ride" is argued by likeness to pairs, not run. "About 10^4 times pairs" isn't timed.

**8. [limits] The table.** Pairs by my own two-time solver: energy exact, step .1 against .05 changes no energy by more than 6e-4. The leak found in the other rival's copied program isn't here: the page's pairs are drawn motions of second order in the step.

| net, summed miss at time 3 | pairs, page | pairs, converged [K] | groups, page | crowd itself, 12 copies a kind [K] |
|---|---|---|---|---|
| 1 | .477 | .491 | .467 | .517 (.10) |
| 21 | .305 | .280 | .270 | .262 (.04) |
| 24 | .601 | .621 | .553 | .495 (.04) |

(Brackets: sum of seven standard errors.) Committed group and pairs programs at steps .2 and .1 [R, nets 21 and 24, 4 to 6 small batches]: differences within scatter, totals 2.90 to 3.03 where 3 is exact, each within about 2.3 standard errors. So: no sign of a step error, but not shown to 2% (scatter is 5 to 20%), and the page reports one step only.
Groups differ from pairs beyond doubt only in net 24 (one wave .90 against .85, error .01). In nets 1 and 21 the gain in the miss is inside the scatter. "Hardly different from pairs" is fair; "nearer" isn't shown. A summed miss of noisy means is also pushed upward.

**9. [limits] Earlier work not named.** The page cites none of T0988, T0960, T1011. Those lines and the stored judge report on Marit's page (push_both_ends_marit_derivation.md) already hold: exactness forces copies to part into the flow, and a seven-wave search with a tie per trio, N = 2 to 4, 17 solutions, all copies. New here: constancy in time, the equal-length step from nestings, the group form, the 3/2.

**10. [minor]** All files arrive in one commit, so "expectations written first" rests on the author's word. No fitted number. Choices: single-trio kinds with equal fractions (owned), nets 1, 21 and 24 (why these isn't said), real waves, Gaussian starts. "Not offered" paragraph: its account is right by hand; the rest not checked.

# PART B. The two rivals against the brief's list (written after Part A)

| Brief | Groups (Ermenburga), as judged here | Three draws (Edburga), as judged by Tibba |
|---|---|---|
| (2) possible, a must | holds, a real system | holds, a real random motion; Gaussian starts only |
| (3) no energy made, a must | holds, trio by trio over the pool | holds |
| (1) exact through g^4, one trio included | **fails** on every net but a group alone; loops weigh f | **holds** for energies, two-time averages, kicks, answers; not fourth averages |
| (4) common ride; turning | ride fails (argued); turning not examined | random ride fails, fixed ride kept; turning holds for Gaussian starts |
| (5) nothing unforced | **fails**: group, fractions | **fails**: degree 3, the start instant |
| (6) payable | not as it stands (judgement, untimed) | not as it stands (judgement, untimed) |
| unforced choices | 2: which group, which fractions | 2: where to stop, when the draws are made |
| known faults in use | hardly different from pairs on 3 nets | farther than converged pairs in 16 and 19 of 24 nets at times 2 and 3 without loss; equal sharing drifts |

**Order.** Both pass the musts. The next demand is (1): there the three draws come first, and the brief's order stops there. That is a ranking of two forms that both fail, not a choice of one. Nearness to the drawn truth wasn't used.

**Does either close the gap? No.** Each fails (4), (5) and, as judged, (6); groups fail (1) as well.

**Would an exam on unseen nets decide anything? No, not for this gap.** An exam may fail a form, never pick one, and both already fail written demands. Small lossless nets would repeat known results. The one thing open for the draws is a stirred, fed flow, and no answer there would mend (4) or (5).

**What the three pages show together**
- Two ways to have possible energies and a closed account together: alter the ties (groups, pairs) or restrict the motions (draws).
- With given ties, finitely many copies and a looped net, exactness through g^4 gives the flow back (two-time or stirred averages asked).
- With pairs and the loop held once each in full two-time lines, cross averages included, a finite system goes negative on some net.
- The three draws are in neither class and do meet (1), (2) and (3) together. So **(1), (2) and (3) don't exclude each other.** What they lose is (4), (5), (6).

**What they don't show**
- That all six demands can't be met together, or that they can.
- Anything about ties the swirls move, endlessly many copies in the limit, one-time averages of few waves, draws carried by the flow, or weights that depend on the net.
- Anything about a stirred, fed flow, Navier-Stokes corners for these two forms, shear or a wall.
- The three results don't add up to a no-go: the classes don't cover everything, and the pages don't say they do in one place.

# VERDICT PER CLAIM
1. Steps 1 to 4: SOUND WITH LIMITS. 2. Step 5: SOUND as numerics to N = 3, and provable with two-time or stirred averages. 3. Bold claim: UNSOUND as written. 4. Group form: SOUND, except its line on (1). 5. Table: SOUND as screen numbers, no gain shown. 6. Side fact: SOUND, now proved.
Comparison: neither closes the gap; three draws ahead on (1) only.

MAY BE SAID
- "A crowd of finitely many copies with given ties, right through g^4 in two-time averages on a net whose four-trio loops leave no tie free, is copies of the flow (real one-component waves, Gaussian start, copies alike)."
- "In such a crowd every four-trio loop weighs at most what it weighs in the flow."
- "Keeping groups whole in surroundings of strangers is a real system: energies stay possible and energy is kept. Its loops carry only the group's share, and nothing found so far says which group."
- "On three small nets it is hardly different from pairs."
- "For one unstirred trio from an independent Gaussian start, the g^4 part of each energy is exactly 3/2 of pairs', for any corners and losses. Unstirred energies of one trio are a weak test."
- "Of the two rivals, both possible and energy-exact, only the three draws are exact through g^4; neither closes the gap."

MAY NOT BE SAID
- The bold claim without its conditions; that it holds for endlessly many copies, for Navier-Stokes waves with components, or for any net.
- That energy conservation alone demands one tensor per trio.
- That the group form meets (1) inside its groups, or is nearer the truth than pairs.
- That the committed outputs show the two-time failure of the 3/2.
- That no crowd, no group or no closure can work; that the three pages together prove the goal impossible.
- That a rival won, or that either is ready for a flow.

NOT CHECKED: the literature; endlessly many copies; energies-only rigidity with P not 1 beyond the searches above; components and complex waves; the group crowd with loss, stirring, a ride or larger groups; its g^4 weights by program (by hand only); cost; replay of rigid, rank, ties and fast (read, with own programs instead); T0901 and T1003 beyond their ledger lines; the two other pages beyond their text and judge reports, whose numbers I quote and didn't redo; tools/verify_logs.py (no registered script). The end of the stored who-pays and full-loop reports was cut off in my reading.
My slips: d.py failed once on a wrong text cut and was mended before it gave numbers. Two long first prints were saved by the tool to its own output files; I didn't open them and read the worktree instead. Nothing committed.

Ledger: new line, "Groups of swirls kept whole among strangers, and whether any crowd with given ties is right through g^4" (Ermenburga). tested: paper; seven-wave nets; judge's own crowd of 6 and 12 copies a kind. outcome: failed, this form only. judged: "with limits" (Mildburg). happened: "Possible and energy-exact, but loops weigh only the group's share, nothing forces the group, and on three nets it is hardly different from pairs. A finite crowd with given ties that is exact through g^4 in two-time averages is the flow, on nets whose four-trio loops leave no tie free." why: shown (Cauchy-Schwarz; judge's proof for finite N). taught: "Say which averages are asked: unstirred energies of one trio can't tell its loop from half its nestings (proved, 3/2 of pairs)." open: "Ties the swirls move; endlessly many copies in the limit; direct ties among four waves; waves with components; a principle that names the group." Related: T0988, T0960, T1011, T0901, Edburga-0102-1, Tetta-0102-1.
