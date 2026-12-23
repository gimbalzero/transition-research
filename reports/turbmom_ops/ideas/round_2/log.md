# Idea round 2: running log

> **The most useful line of the round, from the growers themselves:** no card has a pipe term derived from its core, and every law leans on one length of about 25 to 60 wall units that nobody derived.

**Subject:** the layer next to a smooth wall (`brief.md`). **Set-up:** six sources, four seeds each, one session without this repository per seeder, so that nobody sees the project instructions. Three on each current model: second model for insurance,
invented from nothing and the assumption breaker; first model for carpentry joints, glaciology and measurements only. Each does its second pass by itself before sending the report.
**Seeders:** Hugo (insurance and actuarial science), Yuki (carpentry joints), Signe (glaciology), Zofia (invented from nothing), Omar (assumption breaker), Dario (measurements only). The first three fields were drawn by lot (`draw.txt`).
**Fewer sources than in round one** (six for ten): the subject is narrower, and round one's sources had one common pull. Fields next to wall turbulence were left out on purpose.

**Held for the growers' packet (Clara, 2026-12-23):** a measured fact on thin cylinders without a second wall came in after the seeders had started. It goes to all growers at once, after her word that it has been checked; it may refute, it may not shape. Not given to seeders.
Closed to seeders and growers: `wall_layer_lines_draft.md`, `wall_layer_exam/`, `b1d/direction_two_walls.md`.
**Chooser:** Elif.

**Chosen six** (of 24; shared by two sources: 7 strictly, 14 loosely): lent from above (Mateo), passengers and residents (Leila), the book (Viktor), the deductible (Noemi), the layer with rest places (Kwame), the power ration (Astrid). Growers run in sessions of their own, layer 3, first model.
*Common pull,* in the chooser's words: "something above the near-wall layer, or passing through it, takes one share from all heights 5 to 40 alike". *Hardly touched:* how the turbulence spends its energy.
Seeders' sessions are archived. The kill lines for this round were written by Clara and signed by an examiner before any card existed; growers and Maya haven't read them.

**Cards.** Leila, passengers and residents, first version (f2ee815 on her branch): 9 forms and 2 variants, at least 214 one-dimensional solves in the committed script, several hundred in all. Slip: she opened the whole of `chooser.md` instead of her pick only.
**Librarian of this round:** Bea.
Kwame, rest places, first version (8f5d71e): 12 forms; 54 guarded solves per run of the script, about six runs, about 350 optimiser evaluations. Astrid, power ration, first version (bf35fd5): 7 forms; 32 guarded entries, about 80 profiles before that without the guard.

**Breach, reported by the growers.** Astrid solved her formulas for channels at Re_tau 181, 550 and 1000 (data only) without the guard and compared rises by eye with the brief's 181 and 550. Kwame evaluated his law once as a channel at 181, compared with nothing. No data file, target or friction of a row was opened, no constant set there. *Proposed to the coordinator:*
any law grown from Astrid's card carries the channel rows near 181, 550 and 1000 and their open-channel twins as calibration rows; Kwame's those near 181.
**Fault of mine (Maya):** the task page sent the growers to `chooser.md` for their pick; all three printed the whole file and saw the other picks' cores, and the whole seed files. Next time each grower gets one file with its own seed only. The packet's "data only" list should have been repeated in the prompt itself.
*Ruled by the coordinator (2026-12-23):* accepted as proposed, for good, and written on the cards themselves. Whatever Astrid's by-eye comparison suggested is named on her card; if something was chosen by it, her examiner tests at other Reynolds numbers. Counts of formula times condition go to the coordinator with the cards.
**Starter.** `starter.py` holds the only solving function for the second round: it refuses the data-only conditions and asks the row guard before and after each solve. It also prints the table of measured ratios by height, and a control law with no idea in it.

Noemi, the deductible, first version (10b58c0): 9 committed forms (13 with variants) and about 60 scratch variants on free conditions; 154 profile solves per run of the script, about three times that in all. Viktor, the book, first version (385372d): 11 forms and one control; 441 guarded solves and 42 plate evaluations, about 330 more before.
*Slip, Viktor:* one exploratory channel at 150 was solved before the guard stopped it (0.11% in bulk Reynolds number from the twin of an annulus row). Nothing printed or used.
**A question all cards now get** (Viktor's): what does a control without the idea score?

**Thin cylinder.** The judged wording (Clara, cleared by the coordinator) is in the growers' packet from the second round on. An earlier, stronger wording reached Maya only, in a message from Clara; no brief, packet, seed or card carries it. The examiner may report it beside the lines, never as the sole ground against a form.

Mateo, lent from above, first version (826ea2c): 22 forms; about 700 solves, about 70 kernel evaluations. *Slip:* the row guard stopped 7 of his solves after they had run (search points of a fit, a channel at 150 and at 161, a Couette case at 260); none used, nothing compared. The starter asks the guard before the solve with an estimated bulk velocity, which should catch most of these.
All six first cards are in.

**Second versions.** Leila, passengers and residents (5ba2730): five forms more (F10 to F14, the last a control), F8 now put forward; about 200 formula-times-condition comparisons with data over both rounds, not logged exactly. The card takes back two statements of the first version (the pipe's wall key; the shared sign with p+ damping rules)
and says the core as counted gives the pipe twice the channel's load. Open question to the librarian: the coefficient of the slope-keyed damping length.

Four more second versions (all beside the first ones). Comparisons are formula times condition, with data, both rounds together, the growers' own estimates.

| Card | Commit | Forms in all | Comparisons | Solves in the second round |
|---|---|---|---|---|
| power ration (Astrid) | 3f8c5be | see card | about 150 | see card |
| rest places (Kwame) | 3ecf370 | 17 | about 260, plus 10 inversions | about 300 (151 in the final run) |
| lent from above (Mateo) | 932929d (replaces b7614d7) | 30 | about 420, not raised for the last form | about 470, and 25 plate profiles outside the starter |
| the book (Viktor) | 4bea42a | 15 and 3 controls | about 970 (about 700 of them reconstructed) | through the starter; 22 plate evaluations outside it |
| passengers (Leila) | 5ba2730 | 14 and 2 variants | about 200 | not counted on the card |

*Astrid on the comparison by eye:* it didn't make the law, but the band y+ 10 to 40 was kept over a 1/y weight and it can't be shown that channel 181 played no part. So, under the ruling, the examiner tests the band at other Reynolds numbers.
*Slips.* Astrid printed the changes to this log (a closed page) after merging: saw counts, slips, the ruling, and notes on who wrote the lines, no line's content. Kwame: one solve near an annulus row's twin stopped by the guard, not used. Plates were evaluated outside the starter by Mateo and Viktor because it has no plate; pointwise on a free flow.
*For the examiner, two suggestions from growers:* show every law with its own chosen number moved by a factor of 1.5 (Astrid); the thought experiment E3 separates page, kernel and wall-key laws that look alike in a channel (Viktor, Leila and Kwame, each on their own).

*Mateo's late change:* after a fact from the archive the law handed in is a new form (F16, a borrowed shape, credited on the card); its width was chosen after sight, as the card says. The version is closed to changes until the examiner's reply round.

**All six second versions are in.** Noemi, the deductible (1b1eba7): about 600 comparisons over both rounds; about 250 solves per run of the script, about eight runs. Two solves stopped by the row guard after they had run, not used. *Sum for the round: about 2600 formula-times-condition comparisons with data,* an estimate, about 700 of them reconstructed.

**A breach reported by Noemi, open until the coordinator rules.** A law without geometry gives in a pipe the same profile as in the channel at the same Re_tau. Noemi ran such forms as pipes at 181, 550 and 1000 and compared them with pipe data only. So the profile of a data-only channel was computed, though no channel datum was looked at.
*The same holds for my own starter (Maya):* its control law has no geometry and is printed for the pipes at 181 to 1000, and every card's column "law minus its idea" does the same wherever that law has no pipe term. I hadn't seen this when I wrote the starter; its guard looks at the name of the condition only.
*Proposed:* written on the cards, no change of status for the channel rows, because nothing was compared with or chosen on a channel datum; from now on such a law's pipe runs count as solves of the channel twin in the register.

**Ruled by the coordinator (2026-12-23), the stricter way:** for every law, form, control or "law minus its idea" column without a pipe term that was run as a pipe at 181, 550 or 1000, the channel rows near those numbers and their open-channel twins are calibration rows. Written at the head of all twelve cards.
*Starter repaired:* a pipe solve must name its pipe term, or it is refused at the channel's data-only numbers, shown to the guard as a channel too, and counted as both (tested: control law refused at 181, 550, 1000; other numbers unchanged). Cards' scripts replay at 8b92c03.
**Seen and unseen.** The examiner splits every line, per card, into conditions this grower had looked at and not looked at, taken from scripts and transcripts. A failure counts on either, a pass only on the second; a card without an unseen condition can at best be "not killed, not tested". The signed lines stay as they are. Clara is asked whether unseen conditions exist in data we hold; a new line needs a new signature before anybody computes it.
*Already certain from the packet:* its table by height put S+ and l+ at y+ 5 to 40 for channel 109 and 150, pipe 181, 361, 550, 1000 and plates 252, 359 before every grower. For all six cards these are looked at.
**The forced case** (stress dip at y+ 70): no simulation now; only if at least two ideas survive. A search for published channels with such a force is allowed, conditions only.

**Published forced flows (Petra, librarian/05; conditions only).** Five simulations with a steady streamwise force that depends on wall distance were read as far as their conditions: pipes at a base Re_tau of 180 (He, He & Seddighi 2016; Jackson & He 2024), channels at 135 to 633 (Xu et al. 2007), 550 (Lozano-Duran & Bae 2019) and 2000 (Kwon & Jimenez 2021, large-eddy). No data files seen; tables and figures only.
Petra saw results and passed none on. *Closed to growers and to Maya* from here on; titles and abstracts give results away. They aren't on the calibration list: such a flow can test, it can't set or choose anything. One channel case at 550 lies near a row's Reynolds number; whether a forced flow counts as near a row is the coordinator's question.
They also bear on round one's round-trip test, whose forced channel had no open copy.

**Lists of what was looked at** (`cards/seen_<idea>.md`, from scripts and transcripts). Rest places is in (a2d950b). *New in it:* the first card evaluated its share formula by hand as a channel at Re_tau 1000, a data-only condition, not reported before; those rows are calibration rows for this card already, by the ruling.
**The examination waits** until the lead for direction reports the new lines signed or dropped (Clara's request). No grower computes anything on data meanwhile.
*A slip of Clara's and a possible one of mine.* A message to me on the breach (17:16 UTC) said in passing what kind of quantity the signed lines use. Two minutes later I wrote the second round's common question 5, which asks all growers for that quantity on the free flows. I didn't quote or mention the message, and the packet and all six first cards had it before (the packet asks for it; each first card compares it for the pipes),
but I can't show that the message had no part in the wording. For the split this quantity counts as looked at on every free flow for all six.

**Lists in:** the deductible (6aaaef0), lent from above (597cb73), power ration (6aefd5c). *New in them:* the deductible's edge-stress stand-in was run as a pipe without a pipe term too; both laws handed in by lent from above, and every form of the power ration, have no acting pipe term; the power ration looked at a channel-1000 energy budget as data; lent from above compared plane Couette at 93 and 150.
Out: passengers and residents, the book.
**Brief for the examiners** read and changed by the coordinator, final (`examiner_brief.md`). *Starter:* after `declare_for_examiners()` the four simulated pipes are open for every law as declared calibration flows, at their Re_tau or bulk Reynolds number, and nothing else is (tested: 182, 186, 495, Re_b 17000 and the channel at 181 and 550 still refused).
Two examiners, all eight cards each; layout and shuffling by a fresh colleague; the lists and the split are applied after the numbers are in and before the key is opened.

**Forced flows, ruled by the coordinator (2026-12-23):** allowed as a test that can refute and never sets or chooses anything. First and for now only the channel near Re_tau 550 with a smooth force over the whole height, both signs. Order: examination on the signed lines; then, for laws not killed there, a line written from the conditions alone by someone without memory of the results, signed by another; predictions committed; then a blind reading of the figures.
The lead for direction runs it. Nobody opens the papers before that. Round one's round-trip test may use such flows only after this one is done.
**Asked of all six growers,** in the same words and without naming a paper: do you remember any published finding on such flows, and did it enter the card? The answers stand on a page of their own, `memory_forced_flows.md`, closed to the examiners until their numbers are in.

**Start, by the coordinator (2026-12-23):** the examination on the signed lines W1 to W4 starts as soon as layout, control cards and answers on memory are ready; it doesn't wait for the two further lines out for signature. On W1 to W4 every flow counts as seen: they can kill, none can earn a pass. Passes come from the new lines, for survivors only.
No card's result goes to the lead for direction or to the colleague testing the new lines before those are signed or dropped.
*Starter, second repair:* every search point of a pipe at fixed bulk number now goes past the guard, the search stays within 10% of the declared Re_tau, and the declaration lifts only the check against the channel twins (tested: a search that comes within 2% of a pipe row stops).

**How a stop is read** at a given bulk number, fixed by the coordinator before any number: step 4a of the brief, word for word the same for all cards. The starter's `at_bulk` does it with two solves at the limit and a search inside them (tested with the control law at different damping: inside and beyond on both sides, pipe and channel; no search leaves the bracket). It replaces the two earlier searches at fixed bulk number.

**Layout** (2026-12-23): Selma, an editor new to the round, in a session of layer 3, puts eight cards into one layout, numbers them by lot and builds a branch without history that holds only what the examiners need (`claude/idea-round-1-exam`). Two of the eight are added by the coordinator; Maya hasn't opened them.
sha256 of the coordinator's key: `3c4a03bf05d28fde205fc180ca4d938402ee7b8fb808322bb43207a454a399f9`. The sha256 of the order follows; the order itself goes to the coordinator only.

**New lines** (lead for direction, 2026-12-23): of two, one is signed (W6) and one dropped. W6 can only kill. *Changed by the coordinator the same hour:* it is examined together with W1 to W4, and step 4a holds for it too (limit 2%); its cut copy goes to the examiners only. Closed to growers, to Maya and to the examiners: `runa/`, `wall_layer_line_w6.md`, `wall_layer_lines_new_draft.md`, `forced_channel_plan.md`. Results may go to the lead for direction once the examiners' numbers are committed.

**Two lists will not come from the growers: a fault in my request (Maya).** I had asked all six to search their own session records for what they had looked at. In Leila's session the app's safeguards stopped that, taking it for a request for internal reasoning, and Viktor's shows a stop of the same kind. I don't ask for it again in any form. For these two cards the list is drawn from what is committed: scripts, cards and log.
It will be less complete than the other four, so whatever can't be shown to be unseen counts as seen. Next time each comparison is logged by the starter as it happens; then nobody has to reconstruct anything.

**Decided by the coordinator on that fault:** nobody asks a colleague any more to go through a session's record or thoughts; we ask what was done, and read committed scripts and logs. Leila's answer on memory counts as "no answer; treated as remembering": Maya had read it in the session's record after the app had stopped it, and that isn't used.
The four lists that exist stay, with this note: they were asked for as a search of scripts *and session records*. Where a list and the scripts disagree, "seen" wins. From the next round on the starter logs every comparison as it happens.
**Leila's list** came after all, from committed scripts and files only (b402f3a); its own limit: every condition printed in the packet counts as looked at, and channel 182 to 186 as having shaped the pipe factor.
*Rights:* some channel data the examiners need belong to others with rights reserved. No number of theirs stands in any file here; they go into the examiners' prompts, and reports give percentages.

**For the reply round** (coordinator): the sessions of Leila and Viktor aren't written to again, because the app may keep stopping them. A fresh session per card, briefed only from the committed cards, scripts and the examiners' reports. No brief asks for a session's record, thoughts or context.
*For whoever draws up the list for the book:* the second card's sentence that no data-only condition was evaluated isn't to be relied on; the ruling at the head of the card overrides it (Viktor's own word).

**Layout done, first build.** sha256 of the order: `f21f4e1a0251f90a2aca65e2f2e3153f27a1c03618557242ee5331bacb4437d7` (order with the coordinator only). All eight scripts give the originals' numbers at six flows (within 2e-15). Cards 7077 to 7575 characters.
*Findings of the layout:* one law can't be coded from its card's text alone (how it continues away from the wall in each geometry stands only in its script); one card's text and script differ in an integration limit on the plate, and the card in the folder says so.
*Slip (Maya):* checking the branch for reserved numbers, a search printed one row of the signed lines (W2: flows and limit) to me.

**Examination started** (2026-12-23, 17:47 UTC) on W1 to W4 and W6, from the examiners' branch at 244d392 (one commit, no history). Two examiners, Odile and Ferris, each in a session and on a machine of their own, the same prompt but for the name, neither told of the other. Both write to branches of their own.

**Lists of what was looked at: finished and committed before any examiner's report was opened** (2026-12-23, 17:51 UTC; no report had been pushed or announced by then). Henrik, who grew nothing, worked from committed files: `cards/seen_the_book.md` (drawn up by Henrik), `seen_check.md` (the other five against scripts and cards), `seen_table.md` (one table for all six). Where list and script disagree, "seen" stands.
*Found:* several lists called channel 182 to 186 and 543 to 550 untouched, though their own first part shows pipe runs that count as the channel; the book ran eleven forms so. Seen by none of the six, as far as files show: channel 4180, and the outer profile and friction of channel 2000 and pipe 495, all at conditions of benchmark rows. About 330 first-round solves of the book aren't recorded by condition and count as seen everywhere.
**A question on reading W3** came from an examiner before computing it (a law without any solution in the limit, as distinct from a divergence); it went to the coordinator in general words.
*Answered by the coordinator, asked 17:49 and passed to both examiners in the same words at 17:52 UTC; by the examiner's word nothing had been computed for this line when it was asked:* "W3 is HELD only if a finite limit is shown (zero counts as finite). It is DEAD only if the stress diverges. If the law has no solution in the limit, neither is shown: W3 is UNDECIDED, and no kill follows. Report beside it, as a fact and not as a verdict: whether the absence of a solution is shown on paper or is only a solver that found none;
down to which wall stress a solution exists, if that is known; and whether the stress stayed bounded up to there. If only the solver failed, write 'not run: no solution found', never 'has no solution'." A law without a solution at zero wall stress has a real fault for a rule meant for all flows; the reply round and the judge of a survivor take that up, not this line.

**First examiner's report in:** Odile, d9bd5f73, 17:55 UTC (lists of what was looked at committed 17:51 UTC). Searched for the reserved numbers: none in it. It is stored here when both are in; until then its result goes to nobody.
Its dated addition on W3 (aa50981b, 17:58 UTC; original text restored above it) came after the first report and changes no verdict.
**Interrupted by the account's usage limit,** about 17:58 to 20:40 UTC. Odile's report was complete and pushed before it. Ferris was in the middle of the work with nothing pushed; woken at 20:46 UTC to go on from their own files only. The six growers' sessions are archived. No reply round and no new session before the coordinator has seen the verdicts.

**Second examiner's report in:** Ferris, 89ef1d45, 20:57 UTC. Both searched for the reserved numbers: none. Both are stored in `exam_report/`, side by side in `exam_result.md`. The lists were applied; the key was still closed when this was committed.

**Key opened by the coordinator** (21:00 UTC), after c02e38f5. Card 3 was version 1 as it stands, card 8 the driving-eddy form; both were judged as expected by both examiners, so all verdicts stand. Key and order match the logged hashes (the coordinator's check; both go to the coordinator's branch with `key_opened.md`).
*Next, by the coordinator:* the deductible goes to prior art and a fresh judge; no reply round unless the judge's points need one. The five dead forms are in `bank.md` with the assumption that broke. Odile, Ferris, Henrik and Selma are done. **Round two rests here.**

