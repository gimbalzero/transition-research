---
name: turbmom-idea-round
description: How to run an idea round in the turbmom project - seeds from other fields, growing by an advocate, testing by an examiner, judging of survivors, each by a different agent. Use whenever new ideas for the rule are wanted, or when a session is asked to come up with, try or test several ideas.
---
# Idea round

Design and reasons: `reports/turbmom_ops/idea_rounds.md`. **Whoever makes or grows an idea never decides that it is dead.** This holds for every session, also one
that was asked for "ten ideas": it hands in cards, and an examiner tests them.

## Steps (each stage is committed before the next starts)
1. **Seed.** Any field counts, and inventing is wanted. Draw the wild fields with `shuf` from a committed list of at least 60, no redraw. One `turbmom-seeder` per source (ten, on the design page), all at once, in the background. Paste the brief below; the seeder can't read files. Split the sources between the two
   current models and record which had which, without model names in files. Send each seeder back once for a second reading of its sources: the first pass is shallow.
   A seeder inside this repository sees the project instructions; from round two, run seeders in a session started without the repository. Store reports verbatim in `ideas/round_<n>/seeds/`.
2. **Choose.** A fresh general agent gets the seeds only. It merges duplicates, reports how many seeds two sources share, and picks eight for **difference, not
   plausibility**: at least one invented, one from the draw, one place for the strangest, one for the owner's choice if there is one. The rest go to `ideas/round_<n>/bank.md`.
3. **Grow.** One `turbmom-grower` per seed, with a packet: calibration list, hard requirements, section 2 of `b1d/what_a_rule_needs.md`, and the files it may open. Give a starter script that solves only through the row guard and logs each comparison with data (form, condition) as it
   happens. A law run as a pipe names its pipe term; without one it is the channel. Each card shows its result with its own chosen number moved by a factor of 1.5 either
   way, and keeps its solver code beside it. An improved form is added beside the old one, never in its place. Send the questions they return to `turbmom-librarian`, and the answers back to the grower (same agent, continued). Then
   show every grower the other cards' cores; each may borrow one element. Store the final cards.
4. **Controls.** Whoever runs the round doesn't write them: ask the coordinator, or a fresh agent if the coordinator runs it, for two extra cards in the same form: laws whose fate on this round's lines is known, one that fails and one that holds a line others fail
   (round one: a model that works for rotating shear and one that can't feel rotation). Same length, no names. Somebody who knows nothing lays out all
   cards alike and in a drawn order; whoever runs the round isn't told which are controls. Keep
   the key out of the repository until the verdicts are in; commit its sha256 with the lines.
5. **Lines.** `turbmom-examiner` MODE=LINE. The growers answer one question: fair to the core, or only to this form? **Before writing them, settle which data
   nobody in the round will be shown**; without any, the best verdict is "not killed, not tested". Commit the lines.
6. **Examine.** A different `turbmom-examiner`, MODE=EXAMINE; better two, apart, each with its own code, from a branch without the round's history. If one gets a control wrong, its verdicts are set aside and a third one repeats the stage.
7. **One reply and one repair** per idea, then the final verdict: alive, form dead, core dead, parked.
8. **Judge.** At most three alive, each to its own fresh `turbmom-judge` (DERIVATION), after `turbmom-prior-art`. Then `orchestration.md` as usual.
9. **Look across.** One fresh agent reads all cards and verdicts: which fault recurs, which two ideas belong together? That goes to the next round's growers, not its seeders.
10. **Record.** Forms counted in `b1d/versions.md`; closed cores in the ledger with "worth another look if"; the measures of the design page; tell the owner.

Every agent of a round is introduced as a colleague (`roster.md`): name, task, field, way of thinking. Match a seeder's field to its source and a grower's to its idea; choose
characters that differ. Cards given to examiners carry no names.

Run no more agents at once than the machine's four cores carry when they compute; stages 1 and 2 don't compute.

## The neutral brief (paste it whole; add nothing about our rule, scores or failures)
> **What is wanted.** New physical pictures of how turbulent eddies carry momentum across a mean flow. In the end a picture should give one rule for the mean flow
> from geometry, fluid properties and driving forces, with a few constants that are the same for every flow.
> **Facts to think about.**
> 1. Near a flat wall the mean speed grows with the logarithm of the distance.
> 2. In a channel that spins, one side becomes calm and the other more turbulent. With enough spin the calm side stops being turbulent.
> 3. A curved wall does the same: calm on the convex side, stirred on the concave side. Large, slow rolls appear.
> 4. Between two walls that pull differently there is a place where the shear stress is zero. The fluid still mixes there.
> 5. A thin cylinder inside a wider pipe isn't a flat wall for the eddies.
> 6. In slow or small flows the common law is reached only gradually. In fast gas flows the density changes across the layer.
> 7. A round and a plane jet, and the wakes behind bodies, spread at different rates that hardly depend on viscosity.
> 8. Turbulence sheared very fast doesn't have time to adjust.
> **Rules of the game.** No switch that asks which flow it is. Few constants. The picture must make sense from a moving or turning point of view.
