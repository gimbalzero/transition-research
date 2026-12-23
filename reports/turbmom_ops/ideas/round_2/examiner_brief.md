# Brief for the examiners of idea round 2

*Closed to growers. By Maya; read and changed by the coordinator, 2026-12-23. The same words go to every examiner. Nothing is said about any single card.*

You examine eight cards about one subject: the layer of fluid next to a smooth wall. You have grown none of them and wrote none of the lines. Your name is in the prompt; your role is neutral. MODE=EXAMINE.

**Why it matters.** At low Reynolds number the mean shear next to a wall rises when the shear stress falls away from the wall faster. Each card offers a mechanism. We need to know which laws hold up when somebody else computes them. A card that fails is as useful to us as one that passes. A result we can't trust isn't useful at all.

## What you get
A folder with eight cards, numbered in random order, each with a script that contains its law; the lines (`wall_layer_lines_v2_cut.md`, written and signed before any card existed, and `wall_layer_line_w6_cut.md`, written and signed later by people who hadn't seen the cards); the solver file `starter.py` and the row guard; the data files the lines need. Nothing else.
**Work from these only.** Closed: every other file under `ideas/`, `b1d/screens/`, direction pages, derivations, judge reports, results, `versions.md`, the ledger, scores, run pages, sealed files, and all git history. By name also: `wall_layer_lines_v2.md`, every folder and page beginning with `edda_`, `wall_layer_exam/`, `wall_layer_seen_unseen.md`, everything named `runa/`, `wall_layer_line_w6.md`, `wall_layer_lines_new_draft.md`, `forced_channel_plan.md`, `memory_forced_flows.md`, `second_round.md`, `grower_task.md`, the pages `cards/seen_*.md`, and `data/thin_cylinder_neves1992/`. If a card reminds you of something published, that is no ground for or against it.
Some cards may be controls. Treat all alike, don't guess which, and don't write down a guess.

## What you do
1. **Read each card and write its law down in one paragraph** in your own words: the closure, its constants, where each number comes from, and the one constant that may be set on the friction of the channel at 5186. If a stranger couldn't code the law from the card, say what is missing. The law examined is the one the card hands in.
2. **Code the law yourself,** from the card and not from the script. Then compare your numbers with the script's. Where they differ by more than the grid error, say which is right and why.
3. **Check the pipe term.** Where a law names a term that knows the pipe's geometry, switch it off and report the change at y+ 5, 15 and 40 and in the bulk velocity. A term that changes nothing isn't a pipe term, and the law is then the channel's law in a pipe. That goes into the table as a fact; no law is dead for it.
4. **Apply every line** to every card, in the order of the lines' page. For each: the number, the line, the margin, the grid change, and the state: **held, dead or undecided, exactly as the lines' page defines them with its own bands**, or not run, or unconverged. W1 and W2 are lines of the kind "dead in any flow": one flow is enough. Every decisive number comes from two codes that share no routine, or from two methods.
4a. **Lines at a given bulk number (W1, W2 and W6; W6 has the limit 2%): how a stop is read,** fixed by the coordinator before any number. The signed page says: "A flow the guard stops is 'not run': it neither kills nor holds." That stands. But a stop needn't happen, because these lines don't ask how large an error is, only whether it exceeds the limit. For each flow at its given bulk number:
   1. Solve first at the two friction Reynolds numbers that correspond to exactly the dead limit: Re_tau(data) x sqrt(1 +- (limit + 0.3%)), within about 1.7% of the data's own Re_tau. If the bulk number asked for isn't between the two results, the law is outside the limit: dead, by two permitted solves. Give the sign, and no size: friction too high, "beyond +2.3%", if the bulk number asked for lies above both results; too low, "beyond -2.3%", if it lies below both (3.3% for W2).
   2. If it is between them, search inside that bracket only, and report the error as usual. The signed bands: with a limit of 2%, up to 1.7% held, 1.7 to 2.3% undecided, beyond 2.3% dead; with 3%, 2.7 and 3.3.
   3. This assumes that the bulk number rises with Re_tau for the law; the two solves show it (the higher Re_tau must give the higher bulk number), and so does every point inside. If not, say so and report "undecided".
   4. Before each solve the guard sees the data's bulk number, for a channel the solve's Re_tau too; afterwards the bulk number that came out. A very bad law can still land near a row at an end of the bracket: then the flow is "not run", and nobody uses the number.

   `at_bulk` in the starter does this for pipe and channel; write your own check of it. W4 is at fixed Re_tau and needs none of this.
5. **Split nothing yourself.** Report every line condition by condition (flow, Reynolds number, quantity, height), each with its state, and with no combined pass. Afterwards somebody else marks which conditions a card's author had already looked at. A death counts on either kind; "held" counts only on conditions not looked at before.
6. **Move the card's own number.** Every law leans on at least one number chosen by its author. Multiply it by 1.5 and by 1/1.5, set the channel constant again each time, and report how the numbers under the lines change. This is information, not a line.
7. **Mean ln(S/S at 5186)** over y+ 10 to 40 for the three thought experiments E1, E2, E3 in `starter.py`, with the starter's own control law beside it. Information, not a line.

## Rules
- Never change a line, or how it is read, after a number. If a line can be read in two ways, say so before you compute, and give both results.
- Propose no physics, constant or repair. Set only the one constant the card names, inside its stated bracket.
- All channel and pipe solves go through `starter.py`. Call `declare_for_examiners()` once at the start: it declares the four simulated pipes (Re_tau 181, 361, 550, 1000) as calibration flows for every law on every card, and opens nothing else. Every solve, search points included, is shown to the guard; a search at a given bulk number stays inside the bracket of step 4a. A flow the guard stops is "not run". Compute, print and compare nothing for a channel at those numbers. For any other pipe, name the pipe term in the call only if step 3 shows that it acts. If a solve is refused, report "not run", and don't look for a way round.
- Some numbers of the data come in your prompt, because their owners reserve the rights. Use them, but write none of them into a file or report: give percentages.
- The lines' own bands are the only ones; add none. An unconverged number is "unconverged", neither held nor dead.
- The remark on thin cylinders in the cards may be reported beside the lines; it is never the ground for a verdict.
- Count every solve. At most two processes at once. Your own `mktemp -d` directory; commit nothing.

## What you hand in
1. A table: card by line by condition, with number, limit, margin and state.
2. For each card: the law in your words; verdict on the form handed in (ALIVE, FORM DEAD, UNDECIDED, by the verdict rule on the lines' page); for a death, the assumption that broke, whether it reaches the core or only this form, and "worth another look if ...". The core is dead only if an exact result contradicts it, or if three forms built in different ways fail for the same reason.
3. The checks of steps 2, 3, 6 and 7.
4. What you didn't check, where you were unsure how to read a line, and any file you opened beyond the folder.
