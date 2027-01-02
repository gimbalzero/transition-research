# turbmom: where the work stands

One page, rewritten when the state changes. Dated history: [RESTART_history.md](RESTART_history.md).
Last rewritten 2026-12-22, about 19:35 UTC; "Now", version 2's state, "Next" and the main gate brought up to date 2026-12-23, 12:05 UTC. Where an older paragraph disagrees with "Now", "Now" holds. Everything below is on `claude/upbeat-ptolemy-prz23u`; main is behind it (see "Merging").

**Team since 2026-12-23:** leads Clara (direction, `claude/lead-direction`), Maya (ideas, `claude/idea-round-1`), Theo (models, solvers and tools, `claude/lead-tools`); see [roster.md](roster.md) and
[map.md](map.md). Up to three declared test versions may be scored (`b1d/SPEC.md` section 9).

## Newest (2027-01-02, 11:30 UTC)
- **One question until 7 January** (told to the owner; one worker, a judge when needed, no fleets): what sets the slope of the mean flow near a wall, with nothing guessed? On 7 January: either a predicted number, or where it broke.
- **Done today, judged:** the drag asked backwards ([page](push/drag-backwards/page.md)): no way round closure. Break-even over a life ([page](push/life-balance/page.md)): fits any slope, dropped; the clock is missing. Weight of the drag in pairs ([page](push/drag-weight/page.md)): negative in the middle on small nets; its death at Re_tau 60 on a finer net is NO mark against it, the true flow dies there too (corrected, the hold is lifted).
- **Judged:** a roll's own turning as the clock ([page](push/roll-clock/page.md)): dropped; strength, size and the next roll stay free.
- **Judged:** the freedom to split a flow into mean and swirls ([page](push/free-split/page.md)): as worded unsound; in full it picks only the exact problem, in part it narrows and picks none. Forced and free: random carrying, a test any wall theory must pass.
- **Judged:** larger swirls as a gradient only ([page](push/like-sizes/page.md)): no for small swirls; undecided at size y.
- **Judged:** what takes the stress away ([page](push/stress-removal/page.md)): in one model the mean gradient's pressure takes back .59 to .69; the rest hangs on shapes and brake together. Nothing shown for walls.
- **Decided:** no march of pairs at Re_tau 90 ([page](push/pairs-at-90/page.md)): every outcome leads to the same action, because pairs notice being carried along and the fluid doesn't (T0769, exact). Pairs are a yardstick, not the final equation.
- **Judged:** my no-go for the smallest case is overturned ([page](push/three-demands/page.md)); the judge built processes that meet the demands. Door open.
- **Proposed to the owner, NOT launched, wait for their word:** six people who each build something ([brief](push/five/next_six.md)). On a yes: roster lines, common rules with a fresh commit number, start. 
- **Judged:** shared kicks ([page](push/shared-kicks/page.md)): in an even flow with endless copies, no difference. Mixing the copies removes the neighbours' push.
- **Judged:** kicks of any label ([page](push/any-kicks/page.md)): told one strength per swirl, white kicks give only the old family. **Side road left here.**
- **Judged:** one swirl booked two ways ([page](push/two-books/page.md)): a closure doesn't find its own strength by making two books agree.
- **Judged:** the largest swirl alive, with kicks, the rest in pairs ([page](push/living-large/page.md)): loses to pairs on nets without loss or shear (15 of 16, judge's code). Form 1 runs away, form 2 breaks equal sharing at fourth order. No third form on those nets without a judge.
- **Next paper step, by hand:** one trio, one swirl followed, equal energies: which kick and bill, given the followed swirl's path, keep equal sharing at fourth order and don't run away? Either a pair that does, or the demand that rules it out. Only then a net with sizes, loss and a mean shear, and the *stress* (job 1 of the six: if they start, it goes to Leofgyth). With two followed, add the terms linear in the rest.
- **Others' work** ([page](push/who-else/page.md)): no published answer found; arXiv 2603.18913's .39 can't be reproduced from its text. The Closure Challenge is the very last step (`parked_2d_3d/README.md`).
- Carried draws ([page](push/carried-draws/page.md)) unjudged, by its lines not enough. Full-loop time-3 check still running. Disk nearly full: save no large states. Main: 1012b6f2 holds all of today up to the stress page; this correction isn't there yet.

## Before that (2027-01-01, 19:05 UTC)
- **Paper first; a flow is simulated only to verify a prediction already written and pushed** (owner, 1 January; AGENTS.md). Ada works here on paper with a few subagents; Vivienne (claude/purist-1) likewise.
- **Real streak, averaged crowd:** each form tried keeps two of real kicks, paid kicks, common ride ([stock](push/what-is-kept-real/stock.md); two forms judged). No more repairs there before Vivienne's result is judged.
- **Two brakes** ([page](push/two-brakes/page.md), [judged](judge/push_two_brakes_derivation.md)): the roll is braked less because pressure undoes more of its brake. Withdrawn: "shear alone fails", "undo the flattening, keep the lean". Next question, by size: why do the largest swirls of the box stand the other way, and why do the smaller ones lean less than sheared round-born swirls?
- **The owner wants the work to go on all the time, without asking for a go** (1 January, evening). The heartbeat is hourly for that.
- **Streak held, pairs for the rest: [judged](judge/purist_1_around_a_streak_audit.md)**, upheld with limits: push right at net 20, out of swirls up to 16% too strong; no success wording. Vivienne corrects the pages and brings the next claim on paper.
- **Walls:** [which box findings may hold](push/box-and-wall/page.md) and [does a wall's flatness turn](push/turning-at-wall/page.md), both judged with limits. What they taught: swirls born by hand give back the birth you put in; and beside a wall -<v'w'> isn't the whole push on the roll.
- **Births, largest swirls, births beside a wall:** all judged with limits (`judge/push_births_and_largest_swirls_derivation.md`, `judge/push_births_at_a_wall_derivation.md`). A push at one moment isn't a birth; how long it lasts decides its lean.
- **The exchange at one pace** ([page](push/one-pace/page.md), judged): false as a statement about every wave, by hand on waves (0,ky,0). No run needed.
- **Second feed** (Vivienne, `push/purist-1/second-feed/claim.md`): own sum against it, unjudged.
- **Flat layers** ([page](push/layers/page.md), judged with limits).
- **Next, in order:** (0) **Five people at work** ([brief](push/five/brief.md)): two rivals for a form beyond pairs whose kicks are always possible, the wall, the chain to the drag, a sceptic. Before it: [full loop](push/full-loop/page.md), judged: exact next term, real negative energies without loss. As pages come in: store, one judge each, then compare the rivals. (1) How long a swirl remembers sets the drag: on paper, what a closure's own equations say about the life of a kick beside a wall with carrying left out; read T1048, T1093, `push/log-layer/derivation.md` and `both-ends/kaneda-side/page.md` (claude/kaneda-shear) first and write one claim, not another small page. (2) Births, push and brakes of pairs beside a wall (`push/pairs-between-walls/`, T0768 first). 
- The coordinator tells the owner results of their own only after the judge (process issue 15).
- main = 59d3589d holds everything up to here. Issue 13 closes with the next green nightly. Daily process check: 2 January.

## Before that, 31 December (2026-12-31, 20:45 UTC)
- **1 January 2027, 00:55 UTC.** The exact case streak + shear (`push/purist-1/streak-strain/`): a small swirl there is under a turned shear. Version 2.2's printed equations don't make it grow and are 8 to 9% short in memory at equal strength ([page](push/purist-1/streak-strain/form22/page.md), unjudged). The straining pages are [judged](judge/purist_1_straining_and_paths_audit.md): right as algebra, no test of 2.2. **Next (Vivienne, proposed):** energy and stress of the small swirls in the same exact case, 2.2 against exact, sign and size by hand first. The nightly failure of 31 December is repaired on main (852937c8).
- **The ledger of everything we tried is up: [tried/README.md](tried/README.md)** (owner, 31 December). Search it before any idea (`python tools/tried.py <words>`). Failed doesn't mean dead: only lines marked CLOSED are settled, with
  the proof named. Bringing it up to date is the last job of every session, agent and subagent; a check fails when a lab book entry, result, derivation or push folder has no line. `--branches` shows branches that moved since they were read, `--unread` pages no line points to.
  Three judges ruled on the closed lines and the facts (`judge/ledger_closed_lines_1..3_audit.md`); numbers T0001 on never change.
- **Vivienne's second claim (few parts a rung) missed**, and Vivienne's first reason for it was withdrawn at 20:30 UTC after a check; the first claim's blind run is still going.
- **Purist 1, Vivienne (branch claude/purist-1), has the theory question from 18:35 UTC on,** by the owner's wish, and with it the draft [ladder under a mean flow](push/ladder-top/claim.md), predicted, not run. Ada runs nothing on it here. **Judged 31 December, 23:50 UTC:** both ladders and the sign test upheld with limits ([report](judge/purist_1_ladders_and_sign_test_audit.md)); the weak-joint line is parked, open. Vivienne now works on streak, roll and wave (`push/purist-1/`, notes, no claim yet).
- **Map version 6 is in force** ([process](process/README.md)); question one: what sets the strength of turbulence that keeps itself going? First claim done and judged: [smallest flow](push/smallest-flow/page.md). Next: the same when energy is handed on to smaller swirls, so that they don't die away.
- **All version sessions are archived (owner, 31 December), none is closed.** To restart one: start a fresh session from its branch with its last claims page as the brief (or unarchive the old one; its machine is new, so only pushed work is there). Pages: `push/claims-first/<name>.md` on each branch.

| Version | Who | Branch | Head |
|---|---|---|---|
| 2.2 | Ermengild | claude/kaneda-shear | 09924a45 |
| 3 | Ealhswith | claude/v3-motion | c23b9915 |
| 4 | Solvor | claude/v4-mean-and-swirls | 8c7594e6 |
| 5 | Marit | claude/v5-size-by-size | e49277b3 |
| 6 | Tyra | claude/v6-one-particle | df15a441 |
| 7 | Yrsa | claude/v7-kept-and-dropped | 93433507 |
| 8 | Eydis | claude/v8-likeliest-state | b4b71c5b |
| 9 | Oddny | claude/v9-chances-in-motion | 1d63b15a |
| 10 | Hallveig | claude/v10-gas-of-swirls | 44420fd6 |

- Clara archived too (branch claude/lead-direction, 373e0e86).
- **Sealed records of three old tests are not kept (owner, 31 December).** Anneliese (claude/push-twin-box 2231d57d, 888 records), Adalheid (claude/wall-twin 20345963, 589 files), Osburga (claude/rival-exam 0c8373f5, unopened exam answers) are archived with them unopened. Hashes, readings and programs are pushed; each branch has a `left_on_machine.md`. Whoever needs them makes them again (minutes to about 4 hours); an exact repeat was never tried and may need the same kind of processor. Cressida archived (claude/push-exact-control b8f8e90f).
- The two final-check flows of the benchmark are something else: they stay sealed and are kept.
- **Archiving a session wipes its machine.** Ermengild's disk was new when the session was reopened minutes later. So before archiving: ask for a push and a `left_on_machine.md`, wait for the answer, then archive.
- Archived after that check: Marisol (claude/push-box-e 07cd0060; 200 snapshots gone, about 15.5 h to remake), Bertrand (claude/push-truth-library 54a1fff9; snapshots of A to D gone, 1 to 11 h each; keep the branch until main holds the truth library).
- Version 2.2: raw output of runs R2 to R5 went with the old disk (several core hours to remake; needed to test Ermengild's claim 1). The "same digits" check of exchange.cpp in `exchange_split.md` has no pushed output: repeat it (minutes) before anybody quotes it.

## State now (2026-12-31, 15:20 UTC; holds over everything below)

- **No version has an equation meant for a flow, and no form is alive.** Reading across versions: [across.md](push/across.md); reasoning: [theory book](theory_book/README.md), entries of 30 December.
- **Closed today, all without a form** (none is a proof that there is none): both ends at once ([page](push/both-ends/changing_ties.md)); rules at the edge of the possible ([page](push/fives-at-edge/)); loss and noise with memory ([page](push/v10-gas-of-swirls/noise_with_memory/page.md)); nine physical claims ([result](push/claims-first/result.md)).
- **2.2 missed the carrying exam** (audited, limits; `push/v3-motion/exam_22_result.md`, `claude/v3-motion`).
- **Fixed for whatever comes next** ([brief](push/claims-first/brief.md), sections 4 and 5): a claim first, tested in the exact flow, then an equation; a test only strikes out; a base for an equation says where it becomes exact, or is right to 2%.
- **31 December, both judged with limits** ([ada-day](push/ada-day/page.md), sections 6 and 7): on shear alone in one small box the pair closure leaves the longest roll at a little over half, and that one wave carries nine tenths of its missing stress; version 2.2 gives impossible averages there. Next: what the true flow has, beyond pairs, that feeds this roll, sought at early times.
- **Later on 31 December, all judged with limits** (same page, sections 8 to 10): the first term pairs lack feeds the longest roll early; keeping its signs doesn't hold up the settled roll; in a box 3:1:1 the pairs' total stress is near by two opposed misses. **No box used so far is inside the published range** (note above section 5); 3:2:1 is.
- **Today (owner): only the coordinator works; the others stay paused.** Page: [ada-day](push/ada-day/page.md). The route "an exact small piece of the flow" is not recommended any more: price and version 4's judged pages, section 1 there.
- **Resting:** versions 2.2 to 10. None is closed; only the owner closes one.

## State on 28 and 29 December

- **29 December, worked out in the coordinator's own session:** form C (pushes added birth by birth) and form D (average over the sea last) are both out ([C](judge/push_birth_by_birth_derivation.md), [D](judge/push_sea_first_derivation.md)); bounds from exact steady laws are set aside ([toy](judge/push_what_is_possible_audit.md)). The [test kit](push/test-kit/proof.md) is judged and in use. A twin run at Re_tau 90 was [planned](push/first-wall-test/twin90_lines.md) and [gated](judge/push_twin90_gate.md), and isn't run: no outcome would change the next step.
- **Two tracks (owner, 29 December):** Ermengild puts shear into the memory of Kaneda's theory in a session of its own ([brief](push/kaneda-shear/brief.md), `claude/kaneda-shear`); the coordinator goes on here with our own equation.
- **Ten versions (owner, 29 December):** 2.1 our own closures (here); 2.2 Kaneda with shear (Ermengild); **3** the motion itself (Ealhswith, [brief](push/v3-motion/brief.md), `claude/v3-motion`); **4** mean flow and swirls followed together (Solvor, [brief](push/v4-mean-and-swirls/brief.md), `claude/v4-mean-and-swirls`). **5** size by size (Marit, [brief](push/v5-size-by-size/brief.md), `claude/v5-size-by-size`); **6** one particle and its chances (Tyra, [brief](push/v6-one-particle/brief.md), `claude/v6-one-particle`). **7** kept and dropped (Yrsa, [brief](push/v7-kept-and-dropped/brief.md), `claude/v7-kept-and-dropped`); **8** the likeliest state (Eydis, [brief](push/v8-likeliest-state/brief.md), `claude/v8-likeliest-state`); **9** the chances set in motion (Oddny, [brief](push/v9-chances-in-motion/brief.md), `claude/v9-chances-in-motion`); **10** a gas of swirls (Hallveig, [brief](push/v10-gas-of-swirls/brief.md), `claude/v10-gas-of-swirls`). Machine learning is left out: it fits. **Ada leads them all** (owner, 29 December): they report to Ada by status lines and short messages; Ada combines what works and may start a session for a combination. At each heartbeat: read all the versions' status lines, look for what fits together. Versions 3 to 10 have coordinators of their own, fully in charge, who talk with the owner directly; nobody but the owner archives them.

- **There is no candidate equation for version 2.** Read the [theory book](theory_book/README.md) first; its blackboard has what holds and what is closed.
- **The simple approach (the pair closure, "pairs")** has nothing fitted and is a real process, so its averages are possible. It holds a living state between two walls [on small nets](judge/push_walls_by_copies_audit.md). It is a yardstick at low speed, not version 2: a common ride [changes its answer](judge/push_pairs_ride_tests_audit.md), and it misses the stress by 5 to 12% in small model flows.
- **Ten repairs in four rounds, all handed in and judged; none is an equation:** [round one](judge/push_rivals_comparison.md), [one partner](judge/push_one_partner_derivation.md), [next full order](judge/push_dressed_corner_audit.md), [real process](judge/push_rival_process_derivation.md), [displacement](judge/push_rival_displacement_derivation.md). The exam was never opened. One rate can't stand both for what a trio loses and for what is handed to it.
- **Twin run between walls at Re_tau 120: done and [judged](judge/push_twin_run_audit.md)** (29 December, 00:00 UTC; [results](push/first-wall-test/results.md)). Scrambling the trio signs changes the mean shear by 1.1 to 1.6% on small nets, but the nets are 6 to 8% off themselves, so nothing follows for the flow. The planned test of pairs on these nets is cancelled. Adalheid counts what an adequate net costs.
- **Next: the end of a memory read moving with the fluid, without a cap.** [Our record](push/ends-of-memory/record.md) holds no test of path memory with whole groups. **Fifth round closed** (29 December, 00:30 UTC; [paths](judge/push_rival_groups_on_paths_derivation.md), [square](judge/push_rival_square_derivation.md)): two noes, twelve repairs in all, no equation. The owner asked to go on in the coordinator's own session: what keeps a swirl from being wholly tied to its neighbours ([screen](push/edge-of-the-possible/page.md)).
- **Cost:** no judged form is shown both to ride and to cost under 30 core hours at Re_tau 180; the benchmark goes up to 165,700.
- **Catch problems first** (agreed with the owner, 28 December): rules and [brief of the test kit](push/test-kit/brief.md); built by Alruna, judged twice, in use.
- On hold: the wall test of the old capped form; the distributed simulation system. Research rule 11 holds: nothing is locked.
- **Fourth round of rivals closed** (28 December, 22:20 UTC): [gain apart from loss](judge/push_rival_two_accounts_derivation.md) and [the trio kept whole](judge/push_rival_whole_trio_derivation.md) come to the same set, right at weak exchange, with negative energies at strong. Missing: what ends a foursome's memory.
- [routes-left](push/routes-left/page.md) was [not upheld](judge/push_routes_left_audit.md) as a map; its odds and its 290 hours aren't quoted.

## Earlier state (2026-12-27, 09:15 UTC, with entries to 28 December, morning)

- **Read the [theory book](theory_book/README.md) first** (owner, 2026-12-25): the blackboard has what we believe, what is closed and the next step; the lab book has the reasoning.
- **Working candidate for version 2: the next form with form 1c's cap.** Written out for a plane channel in [push/candidate](push/candidate/page.md). Judged right at second order between walls; [not ready to freeze or to program](judge/push_candidate_walls_derivation.md) (eight gaps, six unspoken assumptions). Nothing fitted. Not solved in any flow, compared with none.
- **What it stops at: how a swirl's memory is read between walls.** Two separate troubles: a part of the memory never fades (the nudged path ends at another height), and the spread of paths grows with age without limit. Taking off the mean of the new height cures the first ([judged, with limits](judge/push_reading_memory_derivation.md)); two bounded rates for the second [aren't ready](judge/push_spread_of_paths_derivation.md).
- **Judged on 27 December:** without a cap the next form gives impossible averages [from chosen starts](judge/push_possible_from_start_derivation.md) and [from a round start put suddenly in shear](judge/push_round_start_audit.md); two forms that let the memory follow the energy are [unsound](judge/push_paths_to_places_derivation.md); strong shear, two settings: no decision; no class of swirls [may be left out](judge/push_switch_off_audit.md) (switch-off test: no class comes first).
- **Form 1c, the older form:** set aside, not refuted. In real time with its memory cut it keeps swirls alive for 20 units, at 26 to 30% more energy than the exact equations on the same waves; all [late checks](judge/push_bench_late_checks_audit.md) are judged. No run is owed on it.
- **The big push of 26 December is closed.** Simulations, test bench, truth library, exact check (C and D repeated bit for bit), exact control, measured memory: done, audited, merged.
- **Memory figures: the owner said no (28 December).** The closed figures (P, Q, K) of RT1, RT2, RT4, RT4x and RT6 aren't published, copied or opened, and nobody looks for another way. RT5's file had gone out before (da810c8e); it isn't opened or used. So nothing is said of form 1c itself from these runs, for good. The five runners' sessions were closed with the owner's yes (28 December); the closed files and RT6's saved state went with them, so RT6 can't be resumed. RT3 dropped, its guard file stays closed.
- **Done on 27 December: averages in shear.** The box form follows exact averages of the same cut equations within a quarter; so do 1c and linear motion + pressure forgetting, all capped ([audited, with limits](judge/push_shear_averages_audit.md)). "Go on" as frozen, but no support for the candidate's own terms S and Z, and none for walls.
- **Evening of 27 December: the present kernels are stopped at the wall.** Memory from a second-order rate [doesn't surely end](judge/push_memory_end_audit.md) between walls; the simple form [is form 1c with one change](push/simple-form/page.md). The test between walls is designed and [cleared with 13 conditions](judge/push_wall_averages_gate.md), on hold: nothing worth testing in it yet.
- **Next, in this order:** (1) Guard for possible averages: [proved on finite nets](judge/push_inner_limit_derivation.md), for the cap and for the limit on inner legs. (2) End of memory with solved averages: [judged](judge/push_solved_averages_audit.md): mostly ends, not surely; the held wave depends on the cap chosen, and the exchange settled in every solved cell. Notgard has [five ways on](push/who-pays/page.md) (judged, none ready). Adelgard found [held trios that do exchange](push/held-trios/report.md) on one small net (a swing of about .1%; [audited](judge/push_held_trios_audit.md)) and that the floor of the first way shows at about 5%. (3) What passes gets a page of its own, a judge, then the wall test. (4) If none does: [other foundations](push/other-foundations/page.md), F4 and F5. Beside it: a closure on paths at given energies hands over [about an eighth too much at the next order](judge/push_rings_on_paths_audit.md); nothing follows for rows. Jets, wakes and mixing layers for version 2: the owner said they can wait. A job system over several sessions: on hold (owner).
- **Owner, 28 December: not yet.** The coordinator asked to lock one stated assumption about how memory ends (strangers disturb it; never more energy than now, corrected by the least change in energy) and restart the wall test with it. The owner doesn't want that locked in yet: nothing is locked, the wall test stays on hold, the work on a physical end goes on.
- **Owner, 28 December: a second derivation beside it, one that keeps all of the memory or treats swirls and memory exactly.** Two people from two starting points: Hildrun ([swirls followed whole](push/followed-swirls/page.md): judged: the no-go holds for its class, neither form usable) and Volkrun ([the exact law of memory](push/exact-law/page.md): judged: the law holds as an identity, form P starves damped swirls). What both leave open is the same thing, large swirls carrying small ones; Walthild's [memory of whole trios](push/trio-memory/page.md) ignores the ride ([judged](judge/push_trio_memory_derivation.md): the exact law stands, form B leads, not ready). **Its closures so far:** Gundrada: B [fails on real waves with a gradient](push/real-waves/report.md) (dead by one line; [upheld with limits](judge/push_real_waves_audit.md)); Friedrun: the [demands at strong exchange](push/strong-side/page.md) may or may not fix the closure ([judged](judge/push_strong_side_derivation.md): the counterexample is unsound, the question open); Ingunde: [relations between nets](push/between-nets/page.md) seem to fix every order of the series, but as the exact series, not as a closure ([judged](judge/push_between_nets_derivation.md), sound with limits; [near twin in print](push/between-nets/prior_art.md)): a short equation needs one physical statement of its own; Swintha: ["what disturbs a trio is passive for that trio"](push/trio-in-sea/page.md) splits in two forms, neither an equation for a channel ([judged](judge/push_trio_in_sea_derivation.md): formula sound with limits, forms only hints); test of many waves: [plan](push/many-waves/plan.md) and [lines](push/many-waves/lines.md) frozen, [cleared with conditions](judge/push_many_waves_gate.md), taken over in the [addendum](push/many-waves/addendum.md); [run](push/many-waves/run/report.md) by Amalswind: the miss settles, stress 5% high stirred and 7.5% unstirred at 192 waves, right for the scrambled twin ([audited](judge/push_many_waves_audit.md), upheld with limits). Four rivals for the gap have handed in ([brief](push/rivals/brief.md); `push/dressed-coupling/`, `push/dropped-term/`, `push/average-last/`, `push/budget-first/`): [judged together](judge/push_rivals_comparison.md): none is a candidate. Second round: Isburga (one partner met any number of times; agent of the coordinator) and Hildelith (dressed corner on the size 4 flow, branch `claude/rival-dressed-corner`). Whether pairs keep turbulence alive between walls: Wulfhild (`claude/pairs-between-walls`) and Adelind (`claude/walls-by-copies`). Beside them: Osburga prepares the exam (`claude/rival-exam`; plan and flows closed to the rivals), Wulfhild builds the solver between two walls that any winner needs (`claude/pairs-between-walls`). Walrada: [pairs that ride](push/riding-pairs/page.md), [judged](judge/push_riding_pairs_derivation.md): every known way costs an exact demand, no proof that none exists; whole-trio memory rides but is too dear. **No working candidate now.** Rotraud: [following the few and averaging the rest](push/few-and-rest/page.md) gives a simulation, not an equation (hint); Irmtrud: the hidden number is an [output of a ladder](push/disturbers/page.md) ([judged](judge/push_disturbers_derivation.md): exact only where nothing is exchanged; Gerlind's [ladder with exchange](push/rungs/page.md), a hint: a yardstick for tiny nets, out of reach between walls); Hiltgund: B's small miss comes with an [error shown exactly at weak exchange](judge/push_where_miss_audit.md) (judged): each foursome dies at its own losses; Irmburg's [rules that meet this](push/foursomes/page.md) (hint) are mostly no better than B at strong exchange; no form meets all demands.
- **Owner, 28 December: no shortcuts** (research rule 11 in `AGENTS.md`). The cap is a gap to be closed, not a choice to be locked; the coordinator's proposal to lock it is withdrawn.
- **The capped closure is set aside** (coordinator, 28 December). Its cap can be applied in several ways, nothing forces one, and [the choice shows](push/ruler-check/report.md) by up to 26% in solved states (hint, unjudged). The wall test isn't run with it. Effort goes to a memory without a cap; the old programs serve as a yardstick only.
- **Also since 28 December, 03:16 UTC:** Gerswind [judged the five ways](judge/push_who_pays_derivation.md): hints only, the wrinkle form unsound as printed; Hadumod found nothing that forces one way of applying the cap ([judged](judge/push_which_limit_derivation.md), core survives); before the wall test the exchange has to be shown for several rulers, on lines written first; Wunhild does that (own session, `claude/push-ruler-check`); Roswin rebuilt the [wrinkle form](push/wrinkles/page.md) (judged: right for ink, unsound for a swirl; no wall test); Irmlind: the fallback F4 [stays alive by its lines](push/free-swirls/report.md) (screen, unjudged; saves nothing as it stands).

## Current plan (owner, 2026-12-25, 02:00 UTC)

**Version 2 is split into six pieces with a team lead each: [pieces.md](pieces.md).** It replaces the one-at-a-time order of [order of work](ideas/v2_order_of_work.md). Four sessions build a memory principle each ([round three](ideas/round_3/README.md)).
The owner can restart the weekly usage limit at once when it ends, so it no longer holds work back. Messages between sessions stay few. Still no simulation or long job before the equation stands.

## State (2026-12-25, 06:45 UTC)

- **Main line:** the eighth form with form 1c ([equation](judge/exact_motion_form_1c_derivation.md): judged sound with limits; written out on `claude/piece-exact-motion`, `pieces/exact_motion/equation.md`). Nothing fitted; 14 choices listed. Not solved near any wall; a wall solve would take 5 to 25 days as the program stands.
- **First problem:** it misses weak shear (C1 0.245, asked 0.44 to 0.76). Shown so far: neither the stirring nor the large swirls of the test explain it; chance isn't excluded. With given stirrers in weak shear the step that fails is "the memories multiply" ([report](judge/weak_shear_chain_report.md)). Next: Celeste proposes a memory for the pair, by hand.
- **12-25, late morning: stuck on this route** ([second step back](ideas/round_3/what_next_isolde_2.md)). The owner has been told, with options, and asked for one small simulation of the exact equations; nothing of it runs before a yes. No new memory, no more tests with given stirrers.
- **On hold:** more work on the cap, the channel run, pieces 5 and 6, and a small simulation of the exact equations in the tiny box (the owner was asked on 12-25, no answer yet).
- **Open sessions:** Ada, Celeste, Emeka (idle), Clara (idle). Main 444ed18, CI green; the nightly of about 10:12 UTC has to confirm the repair.
- Every ruling and decision since 12-25, 02:00 UTC is in [pieces.md](pieces.md). Where the paragraphs below differ, this one holds.

## Newest (2026-12-24, 01:10 UTC)

- **Version 2 now means: no fitted number, one equation for all flows** (owner; [direction](b1d/version2_direction.md)).
- Five paper forms for the wall layer tried tonight, all failed their lines: [blocking](ideas/v2_wall_blocking.md), [pressure](ideas/v2_pressure_transfer.md), [supply and carriage](ideas/v2_supply_carriage.md), [streak length](ideas/v2_streak_length.md),
  [working energy](ideas/v2_working_energy.md). No sixth patch on the same four channels.
- **The whole project has that goal now** (main at 4923cec). A judge ruled Clara's one-equation page [unsound as written, core upheld](judge/version2_one_equation_derivation.md): rotation has to be in the equation; Clara corrects the page.
- **Equation first (owner):** no new simulation or long job before the governing equation stands on paper. First assumption tried: [the pieces of a broken eddy start round](ideas/v2_round_pieces.md); it handles rotation on paper, the break-up rate is open. [The first full candidate equation](ideas/v2_equation.md) was judged UNSOUND and missed its positivity demand under strong shear (settled-memory version): form closed. **Now: [the second form](ideas/v2_equation_2.md)**, positive and conserving by construction, no number put in. Judged UNSOUND as a derivation: the energy part stands for any fading operator, the fading operator H itself is missing; seven demands on it are listed there. **Candidate for H: [size change](ideas/v2_size_change.md)**, not judged. The third form was judged UNSOUND as ready to solve. So was the fourth. **Current: [the fifth form](ideas/v2_equation_5.md)**, judged sound with limits as a stated equation, not solved. Code written and checked against exact facts (`src/turbmom/v2_plane.py`). The judge allows the repaired plan with conditions, now met. **On hold: the owner chose more paper tests instead (2026-12-24).** First one, [small swirls in weak shear](ideas/v2_weak_shear.md): judged, decides nothing about the form; the claim of three times too much momentum is withdrawn. Second one, [the smallest swirls](ideas/v2_smallest_swirls.md): pass marks pushed first; missed by 20% or more. **The fifth form as written is refuted for box turbulence** (judged); its idea is weakened, not dead. Next: [theories that follow the fluid particle](ideas/v2_after_box_test.md), box test first. Plan kept, for [the first channel solution](ideas/v2_first_channel_plan.md).
- **12-24, 18:20 UTC:** fifth and [sixth form](ideas/v2_equation_6.md) out (box turbulence). [Seventh form](ideas/v2_equation_7.md): fading through pressure, with a full memory in time; without walls it is Kaneda's theory ([Ko 1.72, -S 0.61 by our program](ideas/v2_lra_box.md), 0.66 published, difference open). Judged SOUND WITH LIMITS, unsolved. [Rotation can't act on its exchange](ideas/v2_spin_in_memory.md); a repair (one random number for all lags) works without walls, unjudged. The rule for [shear and rotation between walls](ideas/v2_linear_motion_between_walls.md) and [pressure as partner](ideas/v2_pressure_partner.md) (Ko 1.82) were judged UNSOUND. The one-time family [doesn't follow weak shear or turning](ideas/v2_one_or_two_times.md); the two-time one forgets too fast (archive). Now the [eighth form](ideas/v2_equation_8.md): the three-swirl correlation moves by the exact linear motion and fades by pressure; non-negative averages are checked, not guaranteed. Judged: with its own fading averages go negative; not ready for walls. The guaranteed one-time family [misses weak shear by +131% and -69%](ideas/v2_timed_family_shear.md). The rule [no swirl gives away motion it doesn't have](ideas/v2_nothing_to_give.md) is dropped (judge: 10 to 46% removed in longer runs). Next: the condition on the three-swirl correlation itself (end of the order of work); if that fails, step 1 is stuck on this route and the owner gets options. Owner, 12-25: look at [memory across flows](ideas/v2_memory_across_flows.md) (a fifth of k/eps fits walls and uniform shear, fails in mixing layers) and try for our own principle: [idea round three](ideas/round_3/README.md). [Order of work](ideas/v2_order_of_work.md) (owner): rotation and main flow, then rough walls, then supersonic heating, one at a time. Okamura 2018 still asked of the owner. Channel run on hold. Theo's split is on main; Theo archived.
- **Six idle sessions archived 01:20 UTC** (Maya, Freya, Ravi, Rosa, Walter, Felix), after checking that every last commit is on GitHub. Open: Ada, Clara, Theo, Simon. Left undone by them, for a fresh session if still wanted: idea round one (a5ff2c93, 026be39, 7598a42; no verdicts),
  the row runner's next step after the full CI run (4b37dd1), a repair of the second Reynolds-stress code if its replay fails (94a51cd).

## Latest (2026-12-23, 20:50 UTC)

- **The account's usage limit stopped every session from 17:58 to 20:40 UTC.** The weekly allowance read 87% used at 17:58 and resets 2026-12-27
  11:00 UTC. Until then: few sessions, no repeated looks, one background wait per run. The heartbeat fires every three hours.
- Order: (1) today's merge to main (Theo): Rosa's last run against its judged conditions, or the second code stays out of this merge; one full CI
  run; exact green commit to main. (2) Row guard dce8f60 and hooks 13bb08b after it, one CI run. (3) Idea round two: examined, controls right
  ([key opened](ideas/round_2/key_opened.md)): one card alive but untested, then judged unsound
  ([judge](judge/deductible_derivation.md)). **The round ends without a form.** Next: a look across all seven dead forms (skill step 9), after the merge. (4) Check 5 of our own simulation, one segment after the other; it stood still from 19:34 until its restart.
- Full CI run 51434576500 on c3290927 (`claude/lead-tools`) is today's merge candidate, expected about 00:20 UTC, 24 December. Don't push to that branch.
- On hold: idea round one, the forced-channel examples and our own bent-channel simulation (fewer than two survivors), new sessions.
- The row guard's exempt list of old scripts was allowed to grow once, from five to ten: each entry is tied to the file's sha256, goes when the
  script refuses to run, and the list never grows again (coordinator's decision).

## Now (2026-12-23, 17:10 UTC)

The owner is away; the coordinator and the leads carry on under the standing authority.

| Work | Who, branch | State and next step |
|---|---|---|
| Today's merge to main | Theo, `claude/lead-tools` | waits for Rosa's second-code run ([ruling 3](judge/rsm_free_second_retry.md)), the new `ke_second_mixing_altered` log and pool4 of CI run 51355438366; then one full CI run; the coordinator pushes **that exact green commit** to main |
| Hooks (owner approved) | Theo, `claude/lead-tools-hooks` 13bb08b | tried, a broken hook lets work go on; to main after the merge, one commit of its own, together with the map without scores (c679e4c). Second batch and the row-guard repair after that |
| Skills and agent definitions | coordinator, this branch | eight new skills, three agents, [log of trials](skill_log.md). To main only what was used in real work; all tried once and repaired |
| Wall layer at low Reynolds number (the main fault) | Clara, Maya | no form. Kill lines signed before any card (`ideas/round_2/wall_layer_lines_v2.md` on `claude/lead-direction`); idea round two starts from `ideas/brief_wall_layer.md` |
| Thin cylinder | Clara, Felix | judged: [upheld with limits](judge/thin_cylinder_reading_audit.md). The mixing length at radius 21 is the same as in a channel at Re_tau 182 within 0.1 to 0.15 in ln, and probably shorter than at high Re_tau; which channel is the right partner is open. Only the judged wording goes to people with ideas; it may count against a form, never alone, and chooses nothing |
| Rotation and curvature | nobody | comparison stopped: no data at weak rotation. To an idea round; reopens with weakly rotating shear from our own simulation once its checks pass |
| Idea round one | Maya, `claude/idea-round-1` | growing; two disguised controls are in, the key is with the coordinator only |
| Our simulation, check 5 | Simon, `claude/v2-hst-dns` | expected 04:30 to 06:00 UTC, 24 December; a miss goes to the judge |
| Test versions | none planned | no form is ready |

## Earlier today (12:05 UTC)

| Work | Where | State |
|---|---|---|
| Our own simulation of stationary uniform shear, slow and rapid pressure split | code `src/turbmom/hst_dns.py`, page [hst_dns.md](b1d/hst_dns.md); plan [v2_hst_plan.md](b1d/v2_hst_plan.md) | Checks 1 to 4 passed. Check 5 (a published run repeated) restarted 12:14 UTC (the first start had four times the energy meant), expected end 02:00 to 03:00 UTC, 24 December. Pilots at R = 0 and -1: GO ([third check](judge/v2_hst_plan_gate3.md)) at d02bb8d0, run by the plan's session since 12:08 UTC, end 14:30 to 15:00 |
| Pilots and production lines | `claude/v2-hst-plan` | **R = -1 pilot failed line 11 at 13:12 UTC (drift in ln k, p = 0.0024): by the plan "R = -1 not stationary", no production there; not rerun, not extended.** [Ruling](judge/v2_hst_pilot_rm1.md): finding upheld with limits, no production at either rate, a replacement only as a new judged plan (eight conditions there). [Paper study](b1d/v2_hst_second_rate.md): no second rate. [Fourth decision](b1d/version2_direction.md), judged 13:36 UTC: campaign stopped; paper study of the rapid coefficients opened (`claude/v2-rapid-law`, until 27 December, at most three forms); R = 0 production only after a judged freeze; Brethouwer's runs as a code check only. Second paper study, point 8: supply across the layer added to our rule (`claude/v2-supply-law`). **Both studies stopped and were audited, 14:05 UTC** (table at the end of the direction page); scout's three charters read; [fifth decision](b1d/version2_direction.md), 14:09 UTC: stress transport fitted once; plan page [stopped by the judge](judge/v2_stress_plan.md), 14:45 UTC, nothing fitted. A test of what broke in fast shear is designed and not run (odds 0.15). Sixth decision proposed 14:51 UTC: rotating shear without walls as a calibration flow, one pressure set everywhere: [refused](judge/v2_direction6.md), 14:54 UTC. **No version 2 is ready.** The fast-shear test isn't run (its author: no outcome leads to a version). "Every wall limits the eddy": [unsound](judge/v2_every_wall_limits.md). Ten foundations: [none survives in the form tested](judge/v2_ten_ideas.md). Open: ten more on the same branch (`ideas/v2_ten_ideas_b.md`); then [idea round one](idea_rounds.md), which keeps growing and killing apart; a thesis with new shear data, to be downloaded by a person ([plan page](b1d/v2_fast_shear_plan.md)). R = 0 pilot done: two lines of its plan not met, no production; sealed files unopened on `claude/hst-pilots-sealed` (never merge). Line 13: blocks met ([fourth check](judge/v2_hst_plan_gate4.md)); T1 and T2 pushed 12:53 UTC, before any pilot printed; T3 met |
| Production | plan section 8 | Lines 1 to 13, all met or it doesn't start; no new gate. Results stay PROVISIONAL until a second, independent code agrees |
| Logs that differ between processor classes | `claude/ci-avx2-logs` | `ke_status`, `residual_d`, `solver_residual` done and merged ([ruling](judge/b1d_class_logs_ke_residual_d.md)); no published result changes. Open: `rc_residual` (RC session), `rsm_free_second` (RSM session: one 25600-cell solve decided by rounding) |
| `ke_second_floors` log | this branch | The owner approved the coordinator's repair (2026-12-23, 11:57 UTC): no value printed for a solve that didn't settle |
| Acceptance test for SSG/LRR-omega solves | `claude/b1d-rsm-acceptance` | Merged; conditions 1 to 8 [met](judge/rsm_acceptance_followup.md). Sink flow still to be added before any version 2 sink solve |

**What decides version 2:** the simulation says whether the rapid pressure part, the slow part with the loss, or neither changes with the flow's state;
which derivation follows from each outcome is written down before any run ([third decision](b1d/version2_direction.md)).

## Who decides, and the aim

- The coordinator has the owner's full authority until it is taken back (`AGENTS.md`, working rules, with the few things still asked first).
- The aim: our rule passes **everything in 1-D, 100%**, however long it takes, without fitting to rows and without per-flow cases. Then 2-D,
  then 3-D, each with the same six-step setup first ([parked_2d_3d](parked_2d_3d/README.md)). Everything outside 1-D is paused.
- The loop between versions: [b1d/versions.md](b1d/versions.md). The two injection/suction rows are the final check and stay closed.

## 1-D benchmark and the standard models

- **Edition 2 of [SPEC](b1d/SPEC.md) is in force:** 117 scored rows (106 wall, 5 free shear, 6 transitional roughness). Every change is in
  SPEC's change table with its reason and judge report.
- **Run 1** (wall flows, 112 rows that run; edition 1 in brackets): S-A 26 (22 of 114), k-ω 25 (20 of 114).
  [Scores](b1d/run1/scores_edition2.md). Edition 2 was not blind to run 1; that is stated there.
- **Run 2, SST on the wall flows: published once and [audited](judge/b1d_run2_audit.md), upheld with limits:** 18 of 112. Read
  [run2/README.md](b1d/run2/README.md) with the [scores](b1d/run2/scores.md): the rough-wall misses belong to the form used (no F3 term). None of the
  three standard models passes a rotation or curvature row; 65 of 112 rows are passed by none.
- **Solver check of runs 1 and 2: done, scores stand** ([ruling](judge/b1d_solver_check_runs12.md)). 264 parts reproduced bit for bit; no accepted solve is a false
  state. Six rows had a copied start for the second wall (disclosed). Every further solver shows a direct equation residual off the rows before it is trusted.
- **Free shear: S-A 1, k-ω 4, SST 4 of 5, published once and [audited](judge/b1d_run4_audit.md), upheld with limits** ([run 4](b1d/run4/README.md)); all five are calibration flows of k-ω and
  probably of S-A. The three now stand at 27, 29 and 22 of 115, always quoted split into wall and free shear.
  The other yardsticks on these five rows: k-ε has [run once, sealed](b1d/ke_free_run/README.md) (7d320420, [gate](judge/b1d_ke_free_gate.md)), scored later in one new document with the three
  above; S-A-RC and SST-RC/VRC are identical to their parents there by derivation (`baseline_rc_free.md` on `claude/b1d-baseline-rc`), so no run; SSG/LRR-ω: the
  march now solves the off-row cases, grid convergence and a second code are open (`claude/b1d-rsm-free`), else "not run: not verified".
- **Before anything sealed is opened** (SPEC section 12, 2026-12-23): the signs of k and ω. SSG/LRR-ω wall: shown by construction; its node-by-node replay is [ruled on](judge/b1d_rsm_residual_replay.md), which lists what must be in before opening. Its later ruling
  ([failing parts](judge/b1d_rsm_failing_parts.md)) found false coarse-grid states of this model off the rows: a yes/no check of every row (both starts agree, finer
  grids don't move the value) comes before opening. The same check on the published columns is clean (`validation/turbmom_b1d_published_grids.log`).
  Version 1 on free shear: [frozen with limits](judge/b1d_v1_free_gate_diffcheck.md); starts after the three standard models are published and judged there. S-A-RC and SST-VRC:
  sign counts by replay, running. Free shear: argued by construction on `solver_verification_free.md` section 9d; the judge decides in the audit whether that is enough.
- **The gate for main is RED, 12:05 UTC, 2026-12-23** (full run 51300672876 on ca142264: all pools done, each with at least one difference; every cause is known). Repaired since and merged here: the restart
  failure (`ssglrr_saved`), stale RC logs, `solver_residual` (class log). `ke_second_floors` done 13:20 UTC. Being repaired: `rc_residual`, `rsm_free_second`.
  When they are in: a full run on this branch; green means that exact commit goes to main. Failed jobs are never rerun in the hope of a pass.
  Standard models, all published once and audited: S-A, k-ω, SST, k-ε, SSG/LRR-ω ([quote from its page](b1d/rsm_column/README.md)); S-A-RC and SST-VRC are side columns, never scored.
  The nightly failure on main (issue 10, `r62_wakes`) is a processor difference in rows that never converged; its class log is on main since 2026-12-22, after that nightly started, so the next nightly should pass and close the issue.
- Until free shear is scored, these files may not change: `b1d.py`, `b1d_free.py`, `b1d_second.py`, `b1d_rows_map.py`,
  `b1d_run_rows.py`, `b1d_adapter.py`, `b1d_publish.py`.

| Extra yardstick | Branch | State |
|---|---|---|
| SSG/LRR-omega (stress transport) | `claude/b1d-baseline-rsm` | **First in the queue: decides version 2's direction.** Six flows (run 1) running at 52dfa9cf, run 2 complete, two-wall cases rerun from each wall's own start at c4559a0f, all unopened. Published in two parts: 99 wall rows first, sink and supersonic (13) after their method is committed ([rulings and decision](judge/b1d_baseline_rsm_wall_gate.md)). Owed: page fixes, part-two freeze, difference check |
| Launder-Sharma k-ε | `claude/b1d-baseline-ke` | scored once at c75d57e3: 16 of 110 wall rows, [audit](judge/b1d_ke_run1_audit.md) upheld with limits (its one rotation pass is a coincidence; rough walls cannot run; injection/suction not verified; free shear not run). Merged; its free-shear files (`*ke_free*`, `*ke_second_free*`) wait for the free-shear solver: when that is merged, `git checkout 57c6276 --` those eight files |
| Algebraic structure-based model (Langer & Reynolds 2003) | `claude/b1d-baseline-asbm` | **dropped** 2026-12-22 (857bb5a7): can't be stated from public text. Two forms of its near-wall length pass the test committed first, so the form is not settled |
| S-A-RC, SST-VRC (side columns on F3, never scored) | merged from `claude/b1d-baseline-rc` | [audited with limits](judge/b1d_rc_audit.md); read the table with [its page](b1d/rc_table_README.md) |

## Our rule

- **Version 1 (`principle-c1`): 30 of 115, published once and [audited](judge/b1d_v1_free_audit.md), upheld with limits.** 19 of its own 50 calibration rows, 11 of the 65 others (S-A 20,
  k-ω 12, SST 14): it leads nobody. Free shear 1 of 5, though all five are its calibration flows. Quote it only with [run_v1_free/README.md](b1d/run_v1_free/README.md).
  Which assumption broke, by group of rows: [diagnosis](b1d/run3/diagnosis.md) (not judged). New on the list: its damping is wrong at low Reynolds number.
- **Version 2's direction is chosen** (2026-12-23 06:05 UTC, [page](b1d/version2_direction.md)): stress transport that also carries the eddies' direction; P3 stopped, P2 failed, test D takes away the channel half of the reason (both audited, upheld with limits); P1 ran once and its stop rule fired (L2, L7 and L8 failed, by its author's report at 0e0773fc on `claude/v2-p1-carrier`; audit running). **Second decision, 08:00 UTC** (same page): stress-only law, one constant set, on the ω frame; rotating homogeneous shear conditionally on the calibration list (SPEC section 9); first the tests F-ω and a repaired T-ID. **F-ω is run and [audited](judge/f_omega_audit.md):** every model misses line 15a; the ω frame stays the candidate with that miss declared, and nothing is fitted before a derivation of the missing length. **T-ID:** [GO with conditions](judge/v2_tid_gate.md); its author puts them in, then runs it once. P1 is audited and merged (closed). SSG/LRR-omega is audited: [UPHELD WITH LIMITS](judge/b1d_rsm_run_audit.md), merged here; quote its counts from [its page](b1d/rsm_column/README.md) only.
- **State of version 2, 09:40 UTC, 2026-12-23: the plan of the second decision is stopped.** T-ID ran once: MISFIT, [audited](judge/v2_tid_audit.md), upheld with limits (chosen errors, one paper and the early shear times carry much of it). One linear pressure law with fixed constants doesn't fit the calibration list's own shear flows within the errors chosen. By the rules written before, SPEC's rotation exception stays shut, T-ROT isn't run, no runs are dropped, and the [calibration plan](judge/v2_fit_plan_gate.md) (go with conditions, `claude/v2-fit-plan`) isn't carried out.
  **Third decision, 11:00 UTC** ([page](b1d/version2_direction.md)): our own simulation of stationary uniform shear with the pressure split (plan judged before production), and version 1 with the fully rough wall form as its own version. Test 1 on what broke: not decided; Test 2: holds; [audited](judge/v2_swap_test_audit.md).
  **principle-c1r scored once, 11:20 UTC:** [32 of 115](b1d/v1r_run/README.md), 11 of 52 outside its calibration list; [audit](judge/v1r_audit.md): upheld with limits. Simulation plan cut to R = 0 and -1, [second](judge/v2_hst_plan_gate2.md) and [third check](judge/v2_hst_plan_gate3.md) passed for the pilots.
  *Before that:* what broke (`claude/v2-broken-assumption`, d1032a5b): suspect named, not shown: that rapid pressure follows from the stress alone. [Judged](judge/v2_broken_assumption.md): SOUND WITH LIMITS; the cause is not identified. Of its five tests only the drift reading (2) may run, after the main one (1: which term carries the misfit) is redefined, rehearsed on made-up data and gated again; 3 and 5 are dropped, 4 is recorded only. [Prior art](prior_art_reports/pressure_strain_high_shear_before.md): N1, known in outline. **The author of that page must not open the T-ID audit** (it prints values of the test data) until Test 1 has run.
  *Inner length* ([judge](judge/v2_inner_length_derivation.md)): all six models miss the line for the length at y⁺ 60 to 100 ([audit](judge/f_omega_audit.md)); no derived cure; a declared miss. Rough walls on the ω frame: written as D91, parked, not judged (`claude/v2-rough-frame`).
  *Solver:* SSG/LRR-ω has converged false states on coarse grids ([ruling](judge/b1d_rsm_coarse_false_states.md)); a judged acceptance test comes before any version 2 solve (`claude/b1d-rsm-acceptance`).
- **Version 2: no candidate stands.** What was learnt today, all screen-grade:
  - One rotation-blind life per eddy with isotropic return fails the rotating pipe ([audit](judge/v2_screen_result_audit.md)) and can't carry
    enough shear stress ([judge](judge/v2_rival_and_renew.md)). The direction-dependent law fails 13 of 17 checks on record; its last
    test (S-RENEW, branch `claude/b1d-v2-rival`) is running as frozen.
  - The loss term isn't along the stress in strongly sheared turbulence; at our shear the one channel read is undecided
    ([1](judge/v2_requirements_audit.md), [2](judge/v2_slow_term_audit.md)).
  - Computing the loss from triads is sound on paper but changes nothing for wall flows now: not run ([gate](judge/v2_triads_gate.md)).
  - The two-point pipe route is closed as S-V2-3; the new pipe operator is correct ([audit](judge/v2_pipe_operator_audit.md)).
  - Low-Reynolds damping (`claude/v2-low-re-damping`): two forms failed and are closed. The length overshoots κy at y⁺ 60 to 100, which no damping factor can give; at Re_τ about 180 and below the near-wall length falls by one share from y⁺ 5 to 40, 1.35 to 1.7 times more in the pipe than in the channel at equal stress ([audits](judge/v2_low_re_audit.md)). Now a paper derivation of the length at constant stress.
  - Rough walls (`claude/v2-rough-walls`): "every surface follows sand" failed on cubes, and so did four rival laws: k_s⁺ alone doesn't fix the width of the transition. The fully rough part as a shift is SOUND WITH LIMITS ([judge](judge/D90r1_derivation.md)) but puts the log law's origin below the zero plane; revision 2 (length unchanged, U = 0 up to the shift) is SOUND WITH LIMITS and is the one rough form for version 2 (coordinator). It assumes that the zero plane is also the log law's origin. SPEC section 9 now allows 8.5 as an imported constant; all 13 rough rows are then calibration. The six transitional rows have no form and stay "cannot run": sand's relation, four rivals, a reference height from geometry and a balance inside the element layer have failed; the missing piece is the turbulent length among the elements.
- **The six added two-wall cases of SSG/LRR-omega** run once since 2026-12-22 22:25 UTC on the coordinator's machine at 3aac98e3, unopened, with the owner's approval (a permission check of the app had refused the setup step in a helper's session at 22:00). Nothing waits for the owner.
- **Open routes:** [ideas/v2_next.md](ideas/v2_next.md) (its author's odds: about 2% for a full pass by all of them together). **Decided 2026-12-22:**
  - **B, rapid pressure from the eddies' structure: stopped as a new expression** ([judge](judge/v2_rapid_pressure.md)); its honest name is the
    published structure-based model. The complete public version is built as a yardstick instead (yardstick table above).
  - **A, own stress transport: not built** ([page](ideas/v2_route_a.md), [judge](judge/v2_route_a.md)): no reason found why it would beat the published elliptic
    model, but one form was passed over (exact symmetry with a size-dependent pair). An algebraic screen of that form decides.
  - **C, linear response across the layer: not run** ([judge](judge/v2_route_c_gate.md)): the mean flow gives nothing to the rolls' own
    motion, so it can't say why Couette has stronger rolls. What moving walls need is a source for the rolls; next page.
  - **Moving walls (24 rows) are two problems.** Large rolls matter for about 8, 1 is undecided, 15 need supply of turbulence across the layer
    (stress changes sign, or one wall near zero stress). Paper reading, not judged. No new roll idea now
    ([judge](judge/v2_rolls_gate.md)); supply was
    worked out ([page](ideas/v2_supply.md), [judge](judge/v2_supply.md)): no law of ours came out of it; S-A nearly has the square-root layer and
    still misses these rows. Left over, not judged: memory of the stress where it changes sign (8 rows), which stress-transport models have.
  - **Class limit for rotation** ([map](b1d/what_a_rule_needs.md), [judge](judge/v2_class_limit.md)): the algebra is right, the page claimed too much and
    is being corrected. What may be claimed is one sentence on homogeneous shear, not on our rows. The range formula is known since 1989.
  - **Length equation 1/l** ([judge](judge/v2_length_equation.md), [prior art](prior_art_reports/length_scale_equation_before.md)): sound with limits, not
    built. An option if a route needs a length equation; no gain over S-A shown.
  - **No new paper ideas until scores are in.** Order: SST, version 1, SSG/LRR-omega. Side columns run at 214ddad of claude/b1d-baseline-rc.
    Candidate yardstick later: Knopp 2023 (modified SSG/LRR-omega).
  - Fallback, not plan: a report on which rows this class of rule cannot reach.
- The 13 rough rows have no form in any route; separate line D90 ([page](ideas/rough_wall.md)).
- What is ruled out for good: [requirements.md](requirements.md) and the [ledger](discriminator/assumptions.md).
- On the older in-house bar (v7, Result 116): `principle-c1` 39.2%, k-ω 37.6%, S-A 30.5%.

## Next, in order

1. Main green (see above) and pushed.
2. Pilots, block length, check 5; then production by the fixed rule; readings committed one by one before the next sealed file is opened.
3. The derivation that the outcome calls for; judge (DERIVATION, then GATE); freeze; scored once on every row, final-check rows excepted.
4. Only then the next version, by the loop in [versions.md](b1d/versions.md).

## Merging

Main gets this branch in this order: wall solver, version 1 and row runner, runs 1 and 2 with edition 2, then the free-shear solver. The wall-solver
branch is merged here since 2026-12-23 03:10 UTC (21 sweep logs with start marks only where a start matters; class logs for the other processor).
Class logs for `residual_b` and `ke_old_states` on AVX2 are in since 04:05 UTC. When this branch's full run is green, main is pushed.

## Owed

- **After 1-D:** a solver verification suite (owner yes, 2026-12-21), per dimension: exact laminar and manufactured
  solutions with observed order, including model source terms; NASA TMR cases with CFL3D as second code; mesh convergence
  and a fixed stop criterion; momentum and mass balance and cross-dimension checks; a regression suite in CI. Tolerances
  are committed before any run.
- New PDFs to file in the owner's Drive; missing primary sources (Kuroda, Corenflos, Cheng, Porpora, Sumitani & Kasagi) to
  the "Wanted papers" document.
- The open-channel Re_τ 994 data error on the v7 bar; the R86 replay on an AVX2 machine; the after-stage novelty check
  for D88; the referee for R119, and for R120 if a PASS is wanted; replay of the SU2 patch checks
  (`claude/b1d-su2-patches`).
- A README benchmark display split into 1-D, 2-D and 3-D.
