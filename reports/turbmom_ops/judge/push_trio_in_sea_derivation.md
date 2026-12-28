JUDGE REPORT  mode=DERIVATION  item=`push/trio-in-sea/`  commit=3b1d3156  (Rikarda, 28 December 2026)

# VERDICT: (1) to (5) SOUND WITH LIMITS. N, T, K are HINTS, not ready to freeze. UNSOUND as worded: "the answer needs no new choice", the reason given for N's runaway, "energy kept in every copy"
[H] by hand, [K] own program, [R] their program rerun from a copy, [L] read in their logs.

## Rulings
**(a) Formula: SOUND WITH LIMITS.** Integrating by parts over the Gaussian start gives 1/6, 1/2, S (three legs, 2A(R,R) each) and D = LR + RL^H + Q; white forcing drops out of (2) to (4) [H]. Settled state, no draws, stirred flow itself [K]:

| net, c | T from (1) | settled T |
|---|---|---|
| 13, .25 | .0367 -.0147 -.0161 -.1071 | .0367 -.0147 -.0161 -.1070 |
| 13, 1 | .0417 -.0320 -.0038 -.1496 | .0414 -.0321 -.0037 -.1497 |

Nets 11, 12, 14, 15 at c = 1 agree within .4 to 3%, limited by my cut in moments.
- [limits] Needed, not all said: finite net; u with zero mean; L (so U) held fixed; one settled state that every start reaches (unstirred flow may have several, or die out); integral after average.
- [limits] As printed, (1) is for real coordinates; complex waves need conjugates.
- [limits] Averages of nudges are finite at each age, but draws scatter without bound: at c = 3, net 11, mine are useless from age 1.5. (1) is unchecked at c = 3.

**(b) "No new choice, as large as the push": UNSOUND as worded.**
- Size: right on these nets. **[decides] But the answer alone makes T worse.** Miss in the flow itself, c = 1, nets 11, 12, 14, 15: threads 27, 27, 15, 23%; with the answer 37, 32, 35, 37%. Only the D part brings it home [K]. N's logs agree (c = .25: 3 to 4% becomes 6 to 12%). The page has no such column; its slip says "7%".
- **[decides] Choices enter.** (1) holds for *any* start, with other S and D; Gaussian with the settled R is a choice, not "forced by (1)". N adds three more: Gaussian sea, steady sea, C = G R.

**(c) Form N: HINT, SOUND WITH LIMITS; the reason for its failure NOT SHOWN.**
- *Right to c³ of T:* yes [H]. Energy: yes, through one T per trio; pair balance is put in, not found.
- [limits] (6) gives <u(a)u(0)> only. (2) to (5) need all pairs of ages, so N also assumes a *steady* sea. That clashes with D, which exists because strangers' R moves at once. C = G R was already ruled wrong for pairs (`push_trio_memory_derivation.md`).
- **[limits] An unowned clip.** `sea()` sets negative strengths of the sea to zero: 7% on net 11, .3% on net 12, at c = 3 (`n6_3.log`), not on the page. An impossible sea, or a last age too short: not known.
- *Runaway: a property of N, not of sampling or program,* as far as an exponential sea stands in for (6). The whole X_ijk, without draws, grows at c = 3 on **all five** nets, up to age 4 (net 11) or 8 [K]. `grow` shows only threads, on one net; on nets 13 and 14 threads don't grow, the answer does.
- [limits] Net 11 at c = 1 is not "none": in that sea nudges die out and N misses by about 7 to 9% [K]. Nets 12 to 15 repeat the page: 2.4, 2.4, 2.4, 4.6%.
- **[decides] "A passive swirl never pays" is only plausible.** In the flow itself, where every swirl pays, the mean threads grow too, sooner than in N's sea (net 11, c = 3, age 1: .5 to .6, by moments and draws; N's sea .05) [K]. There the nudges' answer must cancel them. Why that fails in N isn't shown. Page and theory book give the reason as fact.

**(d) T and K: SOUND WITH LIMITS.**
- Real processes: yes for finite n. **[decides] "Energy kept in every copy" is wrong:** each *tied trio* and the sum over all copies keep it; copy a hands energy to copies b, b' [H].
- "No short closed ring": right for almost every copy as n goes to infinity, not all [H].
- **[limits] What a "trio" is, is a choice not owned.** On waves the programs give one matching to a whole *wave* triad with all its couplings. (7) reads as one per trio.
- Many weak trios give pairs: the argument is sound (trios small one by one, copies to infinity first). Made-up case with three kinds of swirl, 1, 2, 4, 16 trios each at equal total strength: energy handed over .270, .284, .294, .303 against .306 for pairs with own C and G [K].
- Loss of the slow ride and of rings of four: right [H].
- **[limits] Commuting matchings.** Reruns [R]. But every neighbouring wave is counted as rider, small ones too. With only waves *larger* than the trio as riders, the smallest 3-D set keeps 8 free loops; the 2-D sets keep none [K].

**(e) Tables: numbers fit the logs, with limits.**
- **[decides for any claim of gain] T is no better than what we have.** Made-up nets, mean miss T against B: 5.4 and 5.6% (c = 1), 10.1 and 9.6% (c = 3). S6 and U1: pairs +2 and +4%, T within 3%. T beats pairs clearly only on small nets and S2.
- [limits] T's net rows are one matching, 512 copies, no error given. Net 12 at c = 1, own energies: 2.8, 3.5, 5.8% (4.4% with 2048) against a printed 3.7 [K]. Entries are good to 1 to 2 points.
- [limits] "Within 3%" is stress; single waves' energies are off by up to 7%.
- [limits] S2 and S6 also differ in stirring (.02, .002). S3, six trios with S2's stirring and viscosity, is in the program but not on the page. I ran it: T -2.0, -1.9% [R], which supports the page. Pairs have +.3% there (committed).
- *Fair:* T against B and pairs. *Not fair:* K on S2.
- *Chosen after results:* D in N, and K. Both owned.

**(f) Cost: arithmetic SOUND as counts.** 8e9 a step, 280 core hours a copy, Re^6: I get the same [H]. [limits] Left out: the number of copies in T and of draws in N.

**(g) Choices.** *Owned:* the matchings, K, which solution, D. *Not owned:* Gaussian start as a choice; steady sea; the clip; "trio" = wave triad; every wave a rider. T's own matching is "forced by the statement", which is the assumption: no equation forces it.

## May be said
- "On a finite net with L held fixed and a start that is forgotten, the settled exchange is exactly the sum over later ages of what the first push on trios and on pairs does, from a Gaussian start with the settled averages. Two hands agree, also in the settled state up to c = 1."
- "The nudges' effect on each other is comparable in size with the threads. Without the push on pairs it makes the exchange worse."
- "Form N is right at the first correction in weak exchange, misses by about 2 to 5% at c = 1 on four of five made-up nets, and finds no answer at c = 3, by draws and, in a simplified sea, without draws."
- "Form T is a real process that keeps energy trio by trio. On three small wave sets with six wave trios its stress is within about 3%; pairs do as well (+2, +.3, about +4%). It is about as good as B on made-up nets, loses the slow ride, and tends to the pair closure when trios are many and weak."

## May not be said
- That the sea's answer needs no choice, or that the answer alone mends the threads.
- That N fails *because* a passive sea never pays.
- That T improves on pairs or B in general, or that anything here speaks for a channel.

## Not checked
(1) at c = 3 or with a gradient; N in its own sea without draws; N's closed loop; K on waves (logs only); `n_loop`, `t_n6`, S2, S6, U1 not rerun; the slaved case; papers, novelty; timing. `verify_logs.py` can't take .txt programs, so I ran copies. `t_check`, `cover` replay. No closed file opened, nothing refused, repository unchanged. Slip: for a few minutes three processes of mine ran, not two.
Programs are beside this file (`rep/`: copies of theirs, `cover_big.py` changed).
