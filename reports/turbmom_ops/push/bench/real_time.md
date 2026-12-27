# Form 1c's own motion in a channel, in real time (Emmeline, 2026-12-26; second version)
> **Judge: FROZEN WITH CONDITIONS** (Eglantine, `judge/push_bench_real_time_check.md`, on commit 7ce8d209). The conditions stand below word for word; the program is unchanged since that commit.
> **First version (ed186790): NOT FROZEN** (Eglantine, `judge/push_bench_real_time_gate.md`). Two faults of mine in the program: the cap formed the survivors from the present R instead of the R at birth, which is form 1c only in a steady state; and the first birth had double weight until the window was full.
> Both are corrected, wordings A to E of the ruling stand below, and the first version's section 2 and RTcheck number are void. **Nothing of this has been run on the channel** beyond steps timed without a result.

**No search; nothing is mixed.** What lasts or dies here does so by the equation as solved, on this net, in this box, from these starts.

## 1. What is solved
equation.md (1) to (6) between walls as in [bench.md](bench.md), **with its memory carried**: G(t, t') and R(t') for every birth time t'; T = 0 at the start, as equation.md (2) says. Step: exact linear motion, exchange by the trapezoid (predictor, corrector), fading from the present R (choice 7), the cap on every age after every step, U by the trapezoid.
*(A)* The cap takes S = G R(t') G^H with the R of its birth, and R(t). While the window isn't full the first birth has half weight. Shown on the first user before any run, at steps 0.04, 0.02, 0.01: section 2. **Not solved exactly:** motions below 1e-6 of their block's largest have no memory; births older than 1.5 are dropped (what that means for every sentence: section 4a); h is taken at the start of the step.
*(Finding 7)* From a sudden start choice 7 changes the loss of old trios at once when R changes, which exact motion doesn't do. That is in the equation. So the first units, and a death that starts there, may be this known fault.
*(Added 26 December about 09:00 UTC, after Fitzwilliam's search 5 and before anybody here has read a word of RT1 to RT5; no line changes.)* **The first units are a violent adjustment, by the start's own fault.** The strong start is made up: its largest <uv> is 1.48 times the wall stress, while a steady mean flow can carry at most 1. In real time that is no fault of method, the equation just answers it. But what happens at first is the answer to an impossible balance, not to a channel. Without any exchange (Cdead) energy falls from 6 to 1.7 and largest <uv> from 1.48 to 0.34 in the first half unit.
So: (a) nothing in the first units, a dip, a burst or a fall, is read as a trait of form 1c beyond the words of section 3; (b) a death that begins there may belong to the start as well as to choice 7's known fault; (c) RT3's start is the same state at a sixth of the energy, a quarter of the wall stress, so its beginning is milder. A1, A2 and N began from these states too.
Program: `RealTime` in `src/turbmom/v2_bench_run.py`, run by `tools/v2_bench_channel.py`, words in `real_word`. Cap solver `cap_newton.py`, certified to 1e-7 of the border: at a thousandth of it the demand was missed by up to 3e-4 on motions right at the border. Net, box, starts, printing and row guard as in [plan.md](plan.md); what "waves", "modes" and "energy" mean exactly: [definitions.md](definitions.md).

*(B)*
| Run | Start | Step | To | Window; border | Compared with RT1 |
|---|---|---|---|---|---|
| RT1 | strong, energy 6 | 0.02 | 20 | 1.5; 1e-6 | - |
| RT2 | strong | 0.01 | 8, at least 3 | 1.5; 1e-6 | at every whole t it reaches, from 1 |
| RT4 | strong | 0.02 | 5 | 3; 1e-6 | from t = 2 |
| RT5 | strong | 0.02 | 5 | 1.5; 1e-8 | from t = 1 |
| Cdead | strong, **exchange off** | 0.02 | 20 | - | the control that must die |
| RT3, last | energy 1 (A2's) | 0.02 | 10 | 1.5; 1e-6 | - |

*(Condition 1)* A RT2 that didn't count itself, for any reason, counts as short of t = 3. If RT4 or RT5 didn't count, wasn't run or ended before t = 3, every sentence on RT1 adds 'window untested' or 'border untested'. If RT1 blew up before t = 3, RT2 is compared up to that time and the blow-up line decides.
*So the words come first:* read the WORD line of each run's own log, then `RTcompare`, which sees only the csv files and knows neither a "didn't count" nor a missing run.
*(Condition 2)* At border 1e-8 the demand is certified to 1e-5 of the border, not 1e-7. No tolerance is changed after a start.

*(Extension, ruled on Cdead's word alone, before RT1 was read.)* If RT1's word at t = 20 is 'no answer', whatever its <uv> does, RT1 goes on once from its saved state to t = 30, same program, step, window, border and lines; only the end time changes, under a new run and log name. The word at t = 20 stays and is always given beside the later one. At t = 30 only these words can be given: didn't count, blew up, averages went negative, died; else 'no answer by t = 30', with the slopes over the last 10 units. 'Lives', 'came to rest', 'still fading' and 'still growing' aren't given there. No second extension; no other run of form 1c is extended. Not ended by 27 December 07:30 UTC: 'not finished', and the word at t = 20 stands.
Cdead goes on to t = 30 now, whatever RT1 does. If it isn't called 'died' by then, a 'died' of RT1 after t = 20 is read as 'no answer'.
C-exact gives and commits its word at t = 20 as planned; then E1, E2 and E3 go on to t = 30 in every case, so that nobody learns RT1's word from it. A 'died' of RT1 at or before t = 20 needs C-exact's word at t = 20 only. A 'died' after t = 20 may be used as in section 4 only if C-exact's word is 'lives', 'came to rest' or 'still growing' at t = 20 and its largest <uv> stays above 10% of the wall stress in E1, E2 and E3 from t = 10 to 30, the lines between its runs holding there too. Else: 'no answer about form 1c'.
Every sentence on times past RT2's end adds 'at step 0.02 only'; a 'died' after t = 20 also adds 'after t = 20, in an extension, with no half step beyond t = [RT2's end]' and the time at which <uv> passed 1%.

Over 5% in energy or largest <uv> in RT2, or RT2 short of t = 3: RT1 and RT3 didn't count; in RT4 or RT5: "depends on the window" or "on the border", nothing said of form 1c. Every sentence on times past RT2's end adds "at step 0.02 only". Each run has 3 GB free disk.
Times, with the right cap, on A1's net: 7 s a step with 6 ages, 12 s with 25, growing by about 0.2 s an age, so about 22 s with 75 (extrapolated). RT1 about 6 h, RT2 to t = 8 about 8 h (t = 3: about 2), RT4 2 h, RT5 1.5 h, RT3 3 h, Cdead minutes. A run that can't end by 27 December 07:30 UTC is saved and called "not finished".

**The row guard comes first (Ada's rule, 26 December 12:33 UTC, before RT1's end; for RT1, RT2, RT4x and RT6 alike).** A run whose log lacks "row guard: clear" or its WORD line has the word "no answer", whatever its csv shows. Its state is dropped and nobody carries it on. These two lines are looked for before anything else of a run is read, its csv included; the exit code isn't enough.
**RT3: row guard stopped or refused; no word; nothing of it is used.** Its guard file stays closed to everybody, since even the kind of refusal would tell something about the bulk velocity. No repeat, no other start in its place. Its log and csv stay in `run_logs/`, marked "not used", and nobody quotes them.
*What I had seen:* at 12:32 UTC, before I came to the guard line, I read RT3's log, csv and memory figures. So I am not blind to them when I read RT1. RT1's reading goes by the frozen tables of this page only.

## 2. Shown before any run, on the stirred first user only
3 x 3 waves, 12 modes, Re_tau 20, energy 60 without a past, to t = 0.4; `validation/turbmom_v2_bench_real_time.log`.
| Step; border | 0.04; 1e-6 | 0.02; 1e-6 | 0.01; 1e-6 | 0.04; 1e-8 | 0.02; 1e-8 | 0.01; 1e-8 |
|---|---|---|---|---|---|---|
| Energy at the end | 19.059 | 19.025 | 19.012 | 19.056 | 19.026 | 19.012 |
| Miss of the energy budget over the work | 4.7% | 1.2% | 0.30% | 4.7% | 1.2% | 0.30% |
| Lowest average over the largest | -1.9e-4 | -1.2e-4 | -6.1e-5 | -2.5e-5 | -1.7e-5 | -8.4e-6 |
| S against R(t), over all ages and steps, above 1 | 1.4e-8 | 2.5e-9 | 1.1e-8 | 3e-11 | 1e-10 | 9e-10 |

The demand holds within the line of 1e-6. Budget second order; energy changes by 0.034, then 0.013 per halved step. **The dips are mostly the border's:** seven times smaller at 1e-8. No map without certificate. Not shown: that real time ends in the steady state the bench finds for form 1c.

## 3. Words, first line that fits *(C)*
- **Didn't count:** a map without certificate; or the energy budget (change of all kinetic energy against work less loss) missed by over 1% of the work in any time unit, 2% in the first; also any number that isn't finite, in track or budget; or by RT2, section 1.
- **Blew up:** energy above 1e4, or lowest average below -0.1 of the largest. The run stops. No answer about form 1c, unless RT2 and RT5 do the same within 0.5 units.
- **Averages went negative:** after t = 1, below -1e-4 of the largest, or below -1e-2 of their own wave's (waves with over 1e-4 of the energy), for over 0.2 units at a stretch; tested before "died"; if the run also died, both words stand. Said of form 1c only if RT2 and RT5 both cover the stretch and are each at least 0.8 times as deep there. Else: "negative on this step and border".
- **Died:** largest <uv> below 1% of the wall stress for 5 units while the energy falls from unit to unit. Then the run stops.
- **Came to rest** (RT1): bulk velocity, energy and largest <uv> each within a band of 0.5% over the last 5 units.
- **Lives for 20 units:** largest <uv> above 10% of the wall stress throughout the last 10, and the straight-line slopes of ln(energy) and ln(largest <uv>) over the last 10 units both between -0.01 and +0.01 a unit. **Still fading / still growing:** the <uv> line met, a slope outside; the slopes are printed. *(If one falls and the other grows: "still fading".)*
- **No answer:** everything else. Runs to less than t = 20 otherwise "ran to its end", which says nothing.

## 4. What may be said *(E)*
All screen-grade, "from this start, in this box, on this net":
- died, C-exact lives: "form 1c's swirls die in real time where the exact equations on the same waves keep them". Not: it has no steady state; not whether choice 7's known fault or something else did it.
- died, C-exact dies or has no answer: "no answer about form 1c: this net and box may not hold swirls".
- lives or came to rest: "swirls last for 20 units", with C-exact's word in the same sentence. Not: steady for good, converged, right.
- still fading or growing, blew up, no answer, not finished: that word and the slope, nothing about the equation.
- negative: as in section 3. Not: at a finer net.

Nothing on friction, version 1 or any row.
**Prediction** (made after A1 and V-A1, which kept energy near 3, so not blind): RT1 lives; its energy swings for the first 5 to 10 units. RT3 dies or stays undecided at t = 10.

## 4a. The memory window (ruling 7a22947, `judge/push_bench_real_time_window.md`; added before any word of RT1 to RT5 was read)
Reason: form 1c's memory need not fade, and a cut can't show what it drops. **No word and no line changes; what they are said of does.**

*(Window, ruled before any word was read.)* Births older than the window are dropped, so RT1 to RT5 follow form 1c with its memory cut. **What may be the subject of a sentence:**
 - *Times up to RT6's end:* 'form 1c' (this start, box, net, step and border), for what RT6 itself shows, if RT6 counts. For RT1 or RT4x only if they agree with RT6 and P(1.5), or P(3), measured in RT6 is within its line.
 - *(Withdrawn as a possible subject on 27 December, Hartwig, `judge/push_bench_whole_memory_audit.md`: it needed RT4x to agree with RT6, and that line was missed, 7.2%.)* *Later, to t = 20:* 'form 1c, as far as a memory of 3 units shows, checked against full memory to t = [RT6's end]', if RT1 and RT4x have the same word and agree, RT4x agrees with RT6, P(1.5) and P(3) in RT6 and P(1.5) and Q in RT4x are within their lines.
 - *Else, or if RT6 or RT4x is missing, short of t = 5 (RT6) or of t = 20 (RT4x), or didn't count:* 'form 1c with its memory cut at 1.5 units', with the figure that missed. If RT1 and RT4x have different words: 'depends on the window', both words given, nothing said of form 1c.
 - *Times past t = 20 (RT1x), and RT3:* always 'form 1c with its memory cut at 1.5 units'; for RT3 also 'window untested from this start'.
The sentences of section 4 stand with the subject so chosen; 'form 1c's swirls die' becomes 'the swirls of [subject] die'. 'Lives' and 'came to rest' add: 'a window can make a state look steady; this is no steady state of form 1c'. 'Averages went negative' is said of the subject only if RT6 or RT4x covers the stretch too and is at least 0.8 times as deep there, besides RT2 and RT5; else 'negative with a cut memory'. No outcome allows 'memory fades', 'memory lasts' or 'a steady state exists'. All other conditions (RT2, RT5, Cdead, C-exact, step) stay as they are; the comparison of RT4 with RT1 to t = 5 stays too.

**Two more runs, both in every case, whatever anybody reads; one machine each**
| Run | Start; step; border | Window | To | Needs |
|---|---|---|---|---|
| **RT6** | energy 6; 0.02; 1e-6 | 10: **nothing is ever dropped** | 10, at least 5 | about 9 to 12 h; state 1.7 GB, 6 GB free disk, 8 GB memory |
| **RT4x** | goes on from a copy of RT4's state, whatever its word but "didn't count" or "blew up" | 3 | 20 | about 9 h; as RT4 |

**Figures,** per wave with both mirror halves together, k_x = 0 in a table apart. "Size" is the sum of the sizes of the eigenvalues, waves weighted as in the energy.
| Figure | Line | Allows |
|---|---|---|
| **P(a)**: size of the exchange from ages over a, over the size of the whole exchange, a = 1.5 and 3 (RT4x: 1.5; RT6: both) | at most 1% over all waves, at most 5% in every wave that holds 1% of the exchange | "the part dropped by a cut at a is small", at those times |
| **Q**: the same for each quarter of the window | last quarter: as P | in RT4x only: "no sign that ages over 3 matter". Never "memory fades" |
| **K**: energy of the survivors at the window's end over that of R, and the largest eigenvalue against R; in RT4x and RT6 also at ages 1.5 and 3 | K energy over 0.1 in a wave with 1% of the swirls' energy: "memory is still held there" must be said, k_x = 0 or not | nothing about for ever; not a failure by itself |
**Agreement** (`RTwindows`): energy and largest <uv> within 5% at every whole t from 2 on where largest <uv> is over 1% of the wall stress. RT1 against RT6, RT4x against RT6, RT1 against RT4x.

**How the program reads what the ruling leaves open:** the exchange from ages over a is the time integral cut at a, so the parts add up to the whole. "Quarters of the window" are quarters of the oldest age present, which in RT6 is t itself until its end; the entry names that age. The survivors' largest eigenvalue is taken on the motions above the border.
**Shown on the first user:** P and Q against the exchange with a shorter memory, K against the survivors, within 1e-12; taking the figures leaves the state as it was; RT6's way of running (nothing dropped, state saved every 5 steps) killed at t = 1.10 and resumed, output and figures bit-identical; RT4x's start check on made-up tracks. RTcheck still 19.05937850. *One change in the stepping program:* the fading is no longer worked out for ages that don't exist yet. The ages are gone through in order, so no digit changes (RTcheck and RTcheck2 have the same hashes as before); it saves RT6 hours.
**Commands:** as in section 6 with X = RT6 or RT4x (RT4x in the folder that holds RT4's state). They write `X_figures.closed` at every whole t by themselves. For RT1, RT2, RT3, RT4 and RT5, on their own machine after their end: `python tools/v2_bench_channel.py figures X ~/bench_states`; it prints only a hash. **Nobody opens or pushes a `_figures.closed` file before the words may be read.** Then `python tools/v2_bench_channel.py RTwindows FOLDER` with the csv files.
**Order:** no word of RT1 to RT5 is read before this stands committed, RT6 and RT4x have started and C-exact's word is committed. Sentences on form 1c wait for both runs.

**P, Q and K: not opened, waiting for the owner** (Ada, 26 December 12:34 UTC). A safety control refused a runner's push of RT4's figures. No runner is asked for any figures, no other way to them is sought, and any that have reached a branch stay unread. Until that is settled every sentence has the subject 'form 1c with its memory cut at 1.5 units' (RT4x: 3), and nothing is said of form 1c itself.

## 5. Why this and not following a stirred channel down
Its answer means something whatever it is; a search's silence doesn't. Following needs a Newton program for equations with a cap that has kinks, and a stirred state on this net. If RT1 lives, its last state is the better start for Newton. If it dies, following is next: it can find a state that real time leaves.

## 6. One command per run, one machine each
From the root of a clean checkout (packages of `requirements-turbmom.txt`, a C++ compiler, 3 GB free disk), X = RT1, RT2, RT4, RT5, Cdead or RT3:

    export OPENBLAS_NUM_THREADS=1; mkdir -p ~/bench_states reports/turbmom_ops/push/bench/run_logs
    python tools/v2_bench_channel.py RTcheck /tmp/rtcheck                  # first, about 15 s: must end with "energy 19.05937850"
    tools/run_resumable.sh ~/bench_states/X reports/turbmom_ops/push/bench/run_logs/X.log "$HOME/bench_states/X.state" -- python tools/v2_bench_channel.py X ~/bench_states

- **The same command again** after a stop goes on from the last step, bit-identically on the same kind of machine. State saved after every step: about 260 MB (RT2, RT4: 520), double while saving.
- **Who runs:** a machine each for RT1 (after Cdead), RT2, RT4 and RT5, on branches of their own (`claude/push-rt1` and so on). The runners interpret nothing; the words are read by me, Cdead's first. RT3 runs on the bench's machine after N, if the clock allows.
- **Every 30 minutes** copy `~/bench_states/X.csv` to `run_logs/` and push it with the log: time, energy, largest <uv>, lowest averages, nothing closed. Not `runs/`: git ignores that name.
- **Never pushed or opened:** `X.state` (it holds the mean flow; hash and size only) and `X_guard.closed`.
- **The extension:** `RT1x` in place of X, on RT1's machine and in the same state folder. It copies RT1's last state, refuses unless RT1's word is "no answer", and writes a log, csv and state of its own. `Cdead30` the same for Cdead. Tried on the first user (`RTcheck`, then `RTcheckx`, against `RTcheck2` in one go).
- **At the end,** with the csv files in one folder: `python tools/v2_bench_channel.py RTcompare FOLDER` gives the 5% lines and the depths of section 3.

## 7. Controls *(D)*
- *C-dead:* RT1 with the exchange off, before RT1's word is read. If it is called "lives" or "came to rest", those words are void.
- *C-exact:* the exact equations cut to the same waves and modes, same box, viscosity, driving; at least 32 Gaussian draws with RT1's starting R, no plane-average swirl, one common mean flow from RT1's profile, driven by the stress averaged over the draws; to t = 20, two steps; the words of section 3 on the averaged energy and <uv>. Run by somebody who hasn't seen RT1's word; that word isn't passed on before C-exact's is committed. Printed: words, number of draws, budget, energy over its start, slopes; no friction, bulk velocity or profile.
- *(Condition 3)* C-exact's program, number of draws, seeds and steps are committed before its run. Its maker states there what she had read of A1, V-A1 and A2, and until its word is committed opens neither `run_logs/` nor `status.md` of this branch, and is told nothing of RT1 to RT5.
- *(Condition 4)* Cdead runs first, on RT1's machine; its word is committed before RT1's is read.
- Neither control need come before RT1 **starts**. Both come before its word is used outside this page.
