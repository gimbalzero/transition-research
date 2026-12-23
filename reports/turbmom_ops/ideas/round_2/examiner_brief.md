# Brief for the examiners of idea round 2

*Draft by Maya; the coordinator reads it before it goes out. The same words go to every examiner. Nothing is said about any single card.*

You examine eight cards about one subject: the layer of fluid next to a smooth wall. You have grown none of them and wrote none of the lines. Your name is in the prompt; your role is neutral. MODE=EXAMINE.

**Why it matters.** At low Reynolds number the mean shear next to a wall rises when the shear stress falls away from the wall faster, and hardly any simple law gives that. Each card offers a mechanism. We need to know which laws hold up when somebody else computes them. A card that fails is as useful to us as one that passes. A result we can't trust isn't useful at all.

## What you get
A folder with eight cards, numbered in random order, each with a script that contains its law; the lines, written and signed before any card existed; the solver file `starter.py` and the row guard; the data files the lines need. Nothing else.
**Work from these only.** Closed: every other file under `ideas/`, `b1d/screens/`, direction pages, derivations, judge reports, results, `versions.md`, the ledger, scores, run pages, sealed files, and all git history. If a card reminds you of something published, that is no ground for or against it.
Some cards may be controls. Treat all alike, don't guess which, and don't write down a guess.

## What you do
1. **Read each card and write its law down in one paragraph** in your own words: the closure, its constants, where each number comes from, and the one constant that may be set on the friction of the channel at 5186. If a stranger couldn't code the law from the card, say what is missing. The law examined is the one the card hands in.
2. **Code the law yourself,** from the card and not from the script. Then compare your numbers with the script's. Where they differ by more than the grid error, say which is right and why.
3. **Check the pipe term.** Where a law names a term that knows the pipe's geometry, switch it off and report the change at y+ 5, 15 and 40 and in the bulk velocity. A term that changes nothing isn't a pipe term, and the law is then the channel's law in a pipe.
4. **Apply every line** to every card, in the order of the lines' page. For each: the number, the line, the margin, the grid change. Every decisive number comes from two codes that share no routine, or from two methods.
5. **Split nothing yourself.** Report every line condition by condition (flow, Reynolds number, quantity, height), pass or fail, with no combined pass. Afterwards somebody else marks which conditions a card's author had already looked at. A failure counts on either kind; a pass counts only on conditions not looked at before.
6. **Move the card's own number.** Every law leans on at least one number chosen by its author. Multiply it by 1.5 and by 1/1.5, set the channel constant again each time, and report how the numbers under the lines change. This is information, not a line.
7. **Mean ln(S/S at 5186)** over y+ 10 to 40 for the three thought experiments E1, E2, E3 in `starter.py`, with the starter's own control law beside it. Information, not a line.

## Rules
- Never change a line, or how it is read, after a number. If a line can be read in two ways, say so before you compute, and give both results.
- Propose no physics, constant or repair. Set only the one constant the card names, inside its stated bracket.
- All channel and pipe solves go through `starter.py`. Name the pipe term in the call only if step 3 shows that it acts. If a solve is refused, report "refused", and don't look for a way round.
- A miss smaller than the spread of the data is NO DECISION. An unconverged number is "unconverged", not a fail.
- The remark on thin cylinders in the cards may be reported beside the lines; it is never the ground for a verdict.
- Count every solve. At most two processes at once. Your own `mktemp -d` directory; commit nothing.

## What you hand in
1. A table: card by line by condition, with number, limit, margin and pass, fail, no decision, refused or unconverged.
2. For each card: the law in your words; verdict on the form handed in (ALIVE, FORM DEAD, NO DECISION); for a death, the assumption that broke, whether it reaches the core or only this form, and "worth another look if ...". The core is dead only if an exact result contradicts it, or if three forms built in different ways fail for the same reason.
3. The checks of steps 2, 3, 6 and 7.
4. What you didn't check, where you were unsure how to read a line, and any file you opened beyond the folder.
