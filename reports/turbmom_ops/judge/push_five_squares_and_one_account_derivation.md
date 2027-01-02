JUDGE REPORT (Tibba)  mode=DERIVATION  item=push five, squares and one account (Edburga-0102-1)  commit=34af5b23b3b152b9e36bb831d77fc29e7abca538

VERDICT: **UNSOUND as written.** The form is sound: possible energies, an exact account, exact through g^4. The page's comparison with pairs is not (its pairs program loses energy by its time step), nor is its general sentence.

Marks: [K] my own program, [R] replay of a committed program, [C] read from committed output, [H] by hand. Programs and outputs: /tmp/claude-0/s/755704392552/scratchpad/judge_draws/. Page = reports/turbmom_ops/push/five/edburga/page.md.

## FINDINGS

**1. [decides] The pairs numbers are not converged, and the table on nets is mostly that error.**
The copied solver (my.py.txt, rule "mid", step .1) loses energy of the first waves inside its first half step. Net 2: a wave that starts at 1 stands at .787 at the first moment, and the total is .846 where 1.06 is exact (steps .033 and .02: .977, 1.008). The error falls only as the first power of the step. Pairs keep energy exactly.
I wrote a second pairs solver [K], a real-time march of second order. Its total is exact and its energies move by at most 3e-4 between steps .05 and .025. The committed solver goes toward it as its step shrinks (nets 2 and 21). Same nets, truth by my own draws, times .95, 1.95, 2.95:

| degree 3 nearer than pairs | page (times 1.05, 2.05, 2.95) | pairs converged [K] |
|---|---|---|
| time 1, all 24 | 23 | **16** (by more than two scatters: 13 for, 6 against) |
| time 1, all alive | 7 of 8 | **4 of 8** |
| time 2, all 24 | 12 | **8** (16 against) |
| time 3, all 24 | 9 | **5** (19 against) |
| times 2 and 3, all alive | 0 of 8 | 0 of 8 |

| median miss | degree 3 | pairs, page's solver [K rerun] | pairs, converged |
|---|---|---|---|
| time 1 | .011 | .143 | **.0085** |
| time 2 | .16 | .18 | **.040** |
| time 3 | .46 | .18 | **.089** |

So at time 1 the median advantage over pairs (.019 against .143) is gone. Net 2 at time 1: the page's pairs miss is .214, the converged one .0008.
The page limits its step warning to "about .04 in one wave at t 3". In net 2 the error is .21 in one wave, from the first moment on.
The degree-3 numbers themselves are right: my tensor program gives the committed ones, and halving the step changes them by 3e-6.

**2. [decides] What is left at later times comes from nets where little happens.** With pairs converged, all 5 wins at time 3 and 6 of the 8 at time 2 are "one wave" starts (six waves at .01). Nets with four empty waves: 4 of 8, 2 of 8, 0 of 8 at the three times. The page's table shows only "all" and "all alive", so a reader can't see this.

**3. [decides for the loss sentence] The loss results are misreported, against the page's own output.**
- Loss 1, "nearer at all three times in all six (about 3 times or more)": out_more.txt, net 7, has .0012 against .0010 at time 2 and .0002 against .0001 at time 3. It is farther there. My runs agree (.00117 against .00078; .00025 against .00014). So 5 of 6 at times 2 and 3.
- "About 3 times or more" fails too: net 7 at time 1 is .0016 against .0020 with pairs converged, within two scatters. The other five nets run from 2.3 to 19 times.
- Loss .3, time 2: the committed output gives 4 of 6, the page says 3 of 6. Converged: 5, 4, 2 of 6 at times 1, 2, 3.
- By time 3 under loss 1 less than 1% of the energy is left, so those rows say little.

**4. [holds] Claim 1, squares and account.** [H] x stays in the kept space, the projection is orthogonal, so E[x.P N] = E[x.N] = 0. Every second average belongs to a real random motion. [K] The total is kept to 5e-8.
Two limits:
- The motion exists but doesn't obey the fluid's equations; the part (1-P)N is thrown away.
- "One scalar" is true but earns nothing. Every equation dx/dt = f has such an action. The content is the orthogonal projection and that x lies in the space.

**5. [holds, and further than the page checked] Claim 2, exact through g^4.** The page tested equal-time energies only. By exact series [K] (one trio, three paths, net 1 with all alive), every order of <x(t)x(t')> is exact through g^4; degree 2 misses at g^4. One trio by quadrature [K], error as a power of time:

| average | degree 2 | degree 3 |
|---|---|---|
| energies, two times | 4 | 6 |
| kicks <N N> with their g^2 | 4 | 6 |
| answer to a fixed small push | 6 | 8 |
| third average | 3 | 5 |
| **fourth averages** | 2 to 4 | **4** |

So "exact through g^4" holds for energies, two-time averages, kicks and answers, but **not for fourth averages**, which are wrong at g^4. General rule [H]: degree K is exact through g^(2K-2) in second averages. It needs a Gaussian start of independent or jointly Gaussian waves.

**6. [limits] "The smallest such set" is false.** It is the lowest *degree*, not the smallest set. [H, K] Without loss, keep per wave only: its start; the products of starts of its partners, one per trio; its second-order term. Projecting on that is also exact through g^4, with account and squares: 5 functions a wave in net 1 against 120, error 1e-15 through g^4. This is a counterexample to the word, nothing more. It also shows that "degree" is a choice the exactness doesn't force.

**7. [decides for claim 5] The sentence is an example, not a law, and half of it is false.**
- "Restricting the list of pictures gives the account but not the squares": pairs are a restricted list of pictures and have both. The page's own table and its words on copies say so.
- Restricting the motions isn't enough. Motions cut off as a power series in time are real random motions, and lose the account. What gives the account is the orthogonal projection, with x itself among the allowed directions.
- "When" can't be read as "only when". Pairs and tied copies get both by altering the couplings, not the set of motions. Other classes aren't examined: moving draws, draws carried along by the flow, sets not made of polynomials. The page says itself that its reading isn't a proof about pictures.

**8. [limits] The ride.**
- The failure is real, but the page's figures are for the *answer*, or for an extra draw that isn't counted. For the form as stated (the wave's start is itself a draw, degree 3 in all), <x(t)x(0)> = 2/3 + 1/3 cos(1.732 tau): **.35 at tau 2, .82 at tau 3** (truth .135, .011), not .08 and -.48. Two projections agree [H, K].
- A ride with a fixed speed is kept exactly [H, K]. Only a random ride fails.
- It spoils energies too [K]: one complex trio on a random ride of speed 1 has .93/.62/.35 at time 1 where the truth, which can't feel the ride, has .75/.68/.48.

**9. [decides for "dead"] The stirred, fed flow isn't reached by any test here.** The page lists it as not computed, yet says the form "would survive only ... where loss outruns exchange" and that one net no nearer than pairs would end that. I ran a first look [K]: one trio, loss 1, white stirring, draws = the stirring's own history in slices of .2, from rest to time 4, nine cases. Miss over total stirred energy at time 4:

| stirring (strength 1, 4, 16) | degree 3 | pairs |
|---|---|---|
| unequal | .004, .041, .047 | .005, .015, .025 |
| one wave stirred hard | .005, .016, .119 | .003, .018, .129 |
| equal (truth stays put) | .003, .012, .040 | .003, .004, .003 |

It stays bounded, and is sometimes as near as pairs, sometimes farther. That is neither a pass nor a death. One trio, coarse slices, step not halved.

**10. [limits] Long times without loss.** Shown to fail by time 2 to 3 on these nets. Degree 7 still misses by .56 in one net, and raising the degree isn't steady there (net 18: .439, .453, .560 for degree 3, 5, 7). One trio at time 2: degree 2 misses .0001, degree 3 .33, pairs .15. Fair as "this form".

**11. [limits] Prior art is known better than the page says, and it bears on "dead".** I read the abstracts (OpenAlex), not the papers.
- Orszag & Bissonnette 1967 already had these findings: possible averages follow at once; a model of three modes isn't followed; equal energies don't stay; large scales acting on small are treated wrongly. Hence "unsuitable".
- Canavan 1970: white noise *carried by the fluid*; its projected equations conserve energy, **keep equal energies and are unchanged by a random ride**, but don't relax irreversibly. The page reports only the energy and the relaxation. This is a form of the same idea that passes two of the tests said to kill it, so the ride kills draws fixed at the start, not the idea.
- Crow & Canavan 1970: two terms can't carry a cascade.

**12. [limits] Demands marked "holds" too widely.** (2) asks for "every possible start"; only Gaussian starts are covered. Turning of the axes holds [H] for every Gaussian start, not only a round one, because a linear change of the draws keeps the degree.

**13. [limits] Cost.** States per wave as n^2 is right for an even flow without walls [H]. Three things are missing: work per wave and step goes as n^3 (one free draw summed over); at a wall, without the sum rule, states go as n^3; fed, each gets three ages. "Not payable" is a judgement, not timed.

**14. [limits] Order of work can't be shown.** lines.md and every output arrive in the same commit 34af5b23, so "written first" rests on the author's word. The loss runs aren't in the lines, and why nets 1, 4, 7, 6, 21, 24 were picked isn't said. I found no sign of a choice made because of a result. Degree 3 and the start instant are owned up to as unforced.

**15. [minor]** No committed output holds the t^4, t^6, t^10 run or the halving run; [R] small.py gives 3.98, 5.99, 9.96 and the halving is as described. Times called 1 and 2 are 1.05 and 2.05. Drawn truth: scatter up to .023 in a summed miss, enough.

**16. [outside my item, for the coordinator]** The "mid" solver is copied from the stored loop audit (judge/push_full_loop_audit.md, second time rule). Its first-half-step energy loss may touch every number there that rests on that rule, and the page's "pairs + loop" column. I didn't re-run the loop.

## VERDICT PER CLAIM
1. Squares and account: **SOUND.** "One scalar" is true of any equation.
2. Exact through g^4, one trio included: **SOUND** for second averages, kicks and answers from a Gaussian start; **false for fourth averages**. Degree 2 isn't exact: sound. "Smallest set": **false**.
3. Nearer than pairs: **UNSOUND.** With pairs converged 16, 8 and 5 of 24, medians about equal at time 1 and worse later; the loss row is misreported.
4. Failures: **SOUND WITH LIMITS** for this form (random ride, long lossless times, unforced degree and start). Not payable: a judgement. "Dead" doesn't reach a fed flow, moving or carried draws, or the idea.
5. The sentence: **UNSOUND** as a general statement; one example shown.
6. Not new: **SOUND**, and understated.

## MAY BE SAID
- "Projecting the equations on polynomials of degree three in Gaussian starting draws gives averages of a real random motion and keeps energy exactly."
- "It is exact through the fourth power of the exchange for energies, two-time averages, kicks and answers."
- "On 24 small nets without loss it is nearer than converged pairs in 16 at time 1, 8 at time 2, 5 at time 3, and in none of the 8 all-alive nets from time 2 on."
- "It fails under a random ride and over long times without loss. It is the Wiener-Hermite expansion, whose failures were published in 1967."

## MAY NOT BE SAID
- That it is nearer than pairs in 23 of 24 nets, or about seven times nearer at time 1.
- That with loss 1 it is nearer in all six nets at all times.
- That it is the smallest set exact through g^4, or exact through g^4 in all averages.
- That squares and account come together when, or only when, the motions are restricted; or that lists of pictures can't have both.
- That it, or the idea, is dead in a stirred, fed flow, or that every such expansion fails under a ride.
- Anything about a real flow.

## NOT CHECKED
The papers themselves; pairs + loop converged; more than seven waves; real corners; non-Gaussian starts; the stirred case with finer slices or steps, or on a net; timing; degrees 5 and 7 by my own program beyond the replay on one trio; tools/verify_logs.py (no registered script). Tetta's page only to its second step; I didn't rule on it. My slips: one job ran past the tool's limit and was ended, and overlapped for a while with my next one; two runs were cut by my own time limits and their missing rows (net 24) run again. I opened no task-output file, closed file or score. Nothing committed.

Ledger: change Edburga-0102-1. judged: "with limits" (Tibba). outcome: failed, this form only. happened: "Exact through g^4 for energies, two-time averages, kicks and answers, not for fourth averages. Nearer than converged pairs in 16, 8, 5 of 24 nets at times 1, 2, 3 (the first count, 23, 12, 9, came from a pairs program that lost energy by its step); none of 8 all-alive nets from time 2 on. With loss 1 nearer in 5 of 6 at times 2 and 3." why: "shown, two hands: draws fixed at the start can't follow a random ride or long times without loss." taught: "An orthogonal projection on a space of random motions gives possible energies and the account together; that is one way, not the only one (pairs have both). Check a comparison model's own energy before counting wins against it." open: "Fed, stirred flow (first look on one trio: bounded, about as near as pairs or somewhat farther); draws carried by the flow (Canavan 1970: abstract says energy, equal energies and random ride are kept, relaxation isn't); moving draws; whether the loop audit's second time rule has the same energy loss." proof: this report. reason_checked: in full.
