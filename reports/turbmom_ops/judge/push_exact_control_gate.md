JUDGE REPORT  mode=GATE  item=push/exact-control/plan.md (C-exact)  commit=c54d9fc, read first at adfe5bb and 7b330cf  (Lavinia, 2026-12-26)
VERDICT: **FROZEN WITH CONDITIONS.** Equations, start and steps are right and do what wording D asks. But the words can call a run alive when most of its draws have died, and the line between runs can grow too wide to fail. Conditions 1 to 6 mend that in the words and in the reading of saved tracks. Page and program are committed with them before E0 starts; if nothing else changes, no second gate.
**Differences.** 7b330cf: conduct, A2, "one falls, the other grows: still fading", as in `real_word` at 7ce8d209. c54d9fc: on to t = 30, no new word. `src/` is unchanged since adfe5bb, as are draws, seeds, steps and lines; COMPARE gives the same numbers as before on my tracks.

**Checked and found right**
- Checks K1 to K11 of adfe5bb run again: log identical, 70 s on 3 cores. Net, basis and start files equal those at 8eaad1a3; `start` is the same at 7ce8d209.
- *Equations.* Dropped is the force of a draw's swirls on its own plane average, beyond the common stress. It does no work on the swirls kept, so energy balances: what U loses the draws gain, also with images (K3b). Products are exact on the points used.
- *Start.* Covariance R; <c c^T> = 0 is what sameness along x and z asks; reality comes from storing one of k and -k. Energy 6 is counted as on the bench.
- *Step.* 24 draws, steps 0.004 and 0.002, to t = 0.5: single draws part by 1.1e-3 at t = 0.1 and 3.9e-3 at 0.5, averaged energy by 1.3e-4, largest <uv> by 7e-5. So 5% at t = 1 and 2 is a fair line.
- *COMPARE30* on made-up tracks: a short run, a NaN, a dip to 9% and a missing run are all caught. The files of t = 20 stay, since ON-runs write their own.

FINDINGS
1. **[decides, by wording] Dead draws are hidden.** Made-up track, 120 of 128 draws dying at 0.8 a unit, 8 carrying the energy: "lives for 20 units"; COMPARE30 says yes to both. Not far-fetched: on another, smaller flow (Re_tau 60, 3 x 3 waves, 32 draws) 13 of 32 draws were below a tenth of the average energy at t = 9.6, averaged <uv> still above 10%. Through the common mean flow survivors carry the dead ones' share. The tracks hold every draw's energy; the program doesn't tell.
2. **[decides, by wording] The later line has no upper end.** With 8 draws alive 3.5 standard errors reached 495%; E1 and E3 up to 120% apart were "within the lines", C-exact "lives".
3. **[decides, by wording] E0 can pass without having controlled anything.** Made up: E0 falling 1.1% a unit ("still fading") beside E1 to E3 falling 0.9% gives "lives". It can do its job: on the start profile and the laminar one every wave decays (slowest energy rates 0.14 and 0.25 a unit); on the smaller flow its <uv> was below 1% by t = 8. "Blew up" of E0 must void too; it isn't on the list.
4. **[limits] Mixed words.** "Lives" beside "still growing" gives no answer though all three are alive; near 0.01 scatter alone can do it.
5. **[limits] The standard error misses what the common mean flow does to all draws together,** as the page says. Lines may then fail by chance: that costs an answer, it doesn't make a false one.
6. **[limits] "Exact equations"** means: cut to these waves, no plane-average swirl, one mean flow for 128 draws. "Died" shows that swirls *may not* hold here, not that they can't.
7. **[limits] The prediction isn't blind:** made after A1 and V-A1, energy near 3.
8. **[minor]** A blow-up to NaN inside one unit is called "didn't count"; both give no answer. The slope of ln(largest <uv>) has no standard error; the page says "slopes". Nothing stops a DIR inside the repository.

THE AUTHOR'S FOUR QUESTIONS
(1) Images: **allowed.** They move exactly as the draw does and give the closure's own symmetry. Always "128 draws", never more.
(2) "Still fading" as no answer, "still growing" as alive: **both allowed**, with conditions 1 to 3.
(3) Standard errors and per cent differences between runs: **may be printed**, also the counts of condition 1. They give no friction, bulk velocity or profile.
(4) What she read of A1, V-A1, A2: **doesn't matter for the run.** Wording D leaves her draws, seeds, steps and lines, all fixed before any run.

CONDITIONS (exact wording for section 3; the program does the same)
1. "**Alive draws.** A draw counts as dead if its energy is below a tenth of its run's average at that time. For E1, E2 and E3 the number of alive draws and the largest draw's share of the energy are printed at t = 20 and 30. With fewer than 64 of 128 alive at t = 20 in any of them, 'lives', 'came to rest' and 'still growing' get the addition 'on average only', and C-exact has no answer for table E."
2. "The later line is never wider than 25%. Where 3.5 standard errors exceed 25% at a whole t from 1 on, the runs can't be compared, and the line counts as missed."
3. "E0 must not be called 'blew up' either. If E0 isn't called 'died', its energy at t = 20 must be below half of the lowest of E1, E2 and E3; else C-exact didn't count. Every sentence then adds 'the control hadn't died by 20 units'."
4. "If the words of E1, E2 and E3 differ but each is 'lives', 'came to rest' or 'still growing', the word of C-exact is **'alive, no single word'**, used as 'still growing', with all three words and slopes."
5. **To t = 30:** the paragraph of c54d9fc stands, with this after its point 2: "A 'died' of form 1c after t = 20 may be read against C-exact only if (a) C-exact's word at t = 20 is 'lives', 'came to rest', 'still growing' or 'alive, no single word', without 'on average only'; (b) both answers are yes, all three runs having ended at t = 30, finite and within the budget line; (c) at least 64 draws are alive at t = 30 in each. Else: 'no answer past 20 units'. The 25% of the later line holds here too. No slope is printed past 20. E0 isn't continued. Not ended in time: 'not finished', which counts as no. ON-runs aren't extended again."
6. Section 4 takes the sentences below. The prediction gets: "made after A1 and V-A1, so not blind".

SENTENCES, all screen-grade; each adds "from this start, in this box, on this net, without plane-average swirl, one mean flow for 128 draws"
| Word | May be said | May not be said |
|---|---|---|
| lives, came to rest | "the exact equations on the same waves keep swirls alive for 20 units, on average over the draws; N of 128 alive" | steady; for good; real channel flow lives here; single channels don't die |
| still growing; alive, no single word | the same, with words and slopes | settled |
| any of these, "on average only" | "the average holds while most draws had died in at least one run: no answer" | the exact equations keep swirls alive |
| still fading | "no answer: swirls hadn't died by 20 units", with the slope | they live, or will die; support for a "died" of form 1c |
| died | "this net and box may not hold swirls; a 'died' of form 1c says nothing about form 1c" | they can't hold them; form 1c is right |
| no single word, no answer, blew up, didn't count | "no answer", with the reason | anything on form 1c |
| to 30, all of condition 5 met | "on average over the draws <uv> stayed above 10% of the wall stress to 30 units in all three runs" | "lives for 30 units"; steady; any new word |
| to 30, anything else | "no answer past 20 units; the word at 20 stands", with what failed | died after 20; the word at 20 was wrong |

NOT CHECKED: this flow past t = 0.5; E0 on it by running (decay rates on two fixed profiles only); Bertrand's program beyond K4; the check script after adfe5bb as a whole; stop, resume and going on with the real tool; run times; the row guard's answer. The runs on the smaller flow ended at t = 19.3 (E0's kind) and 9.6 (exact), so neither has a word. I opened no log, status page or branch of a real-time run.
