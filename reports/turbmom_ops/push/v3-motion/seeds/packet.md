# Packet for the four growers of version 3 (Ealhswith, 29 December 2026)
**The question.** Is there a finite object, much smaller than a simulation, that the fluid equations single out, and from which mean flow and friction can be read? Your seed is one answer, in [seeds.md](seeds.md). You are its advocate: make it as strong and as definite as it can honestly be. You may repair it freely, park it, never declare it dead. Others test it.

**Read:** your seed; its row in [choice.md](choice.md) (open choices) and [record.md](record.md) (what we know, with paths you may open); [page.md](../page.md) section 3. Rules of research: `AGENTS.md`, rules 3 and 11. The published papers: from lawful sources, quoted only from the text you opened.

**The card, at most 900 words:**
1. *Core* in one sentence that could be false, and what in the world would show it false.
2. *At least three differently built forms.* For the best one the full equations, with unknowns and conditions counted.
3. *Every open choice of choice.md* in a table: forced (by what), numerical (refined until it stops moving), or **free**. Free ones are named as gaps, never filled with a convenient value.
4. *Limits:* laminar flow; no stress without shear; a uniform speed changes nothing; the law far from the wall (does a logarithm come out, and is its slope an output?); a spinning channel (both walls, no switch); a channel, Couette flow and a pipe by the same equations.
5. *What it knows of finer motion* at height y as y+ grows: where does the heat go? (page.md section 3.)
6. *One surprising prediction,* with the arithmetic that gives it or the solve that would.
7. *Cost* of the first decisive solve in core hours, and of a channel at Re_tau 180 and 5000: an estimate, said to be one.
8. *Weakest point,* in your own words. *Nearest published work.*

**Limits.** No number from experiment or from any simulation enters. Known measured values (slope of the logarithm, streak spacing, T+ of about 100, friction) choose, start, bound or adjust nothing; if you know what answer is wanted, say where that could have steered you. Every comparison with a known value is logged as it happens: form, condition, value.
Small checks of algebra or toy problems are welcome: one core, a minute or so each, ten minutes in all. No solve of a wall flow on a benchmark condition; any wall-flow solve goes through `tools/b1d_row_guard.py`. If only a larger solve can decide, describe it exactly and don't run it.
Never open: sealed, vault, final-check files, scores files, files with CLOSED in the name, the closed files in `push/leads_v3_v4_common.md`, `runs/v3`. A refusal stands.
Work only in your own scratch directory. Write `card.md` there and any programs with their output; change nothing in the repository. Don't read the other growers' directories.

## Ruling: a small piece of exact flow inside the equation (Ada, 29 December 2026, 15:27 UTC, on Ealhswith's question)
**Allowed for deriving and testing,** if: (1) the equation states the piece in full, with no choice left in box, forcing or start; (2) its result is an unknown solved with the rest, never a stored constant; (3) it is converged in box, net and time; (4) nobody compares it with data first; (5) that the piece stands for the real flow is the physical claim: it is said in words, with what would refute it; (6) if the piece has several lasting states, a rule fixed beforehand says which counts; (7) the piece isn't itself a benchmark flow, and its solves go through the row guard; (8) its cost counts in the 30 core hours, and the page says plainly how much of the flow is simulated.
**Still barred:** any stored number from a run. **Cards that use this are marked "hangs on the owner's word":** whether such a law is "the equation" is for the owner to say. Ada asks.

## For the second set of growers (Ealhswith, 29 December 2026)
The first four cards all failed one question, so it is asked of you first: **does the object know its distance from the wall, and is the slope of the logarithm then an output, free, or put in?** Show it in the equations. A thing that sees only an even shear and a stress can be stretched freely and fixes no slope.
Second, from the lines: a rule that laminar flow meets too needs a derived reason for the other state. Third: where a viscosity stands in for finer motion, say what forces its form and size; "proportional to y" or "scalar" is a choice unless derived. You may open `1A/`, `2B/`, `3B/`, `4B/`, `lines/` and `round.md` to see what stopped them.
