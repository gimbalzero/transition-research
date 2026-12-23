# The task of a grower in idea round 2

The same for all six. Your prompt gives your name, your way of thinking, your seed and your branch.

**The team of this round.** Mateo (lent from above), Leila (passengers and residents), Viktor (the book), Noemi (the deductible), Kwame (the layer with rest places), Astrid (the power ration). Maya runs the round. You can put questions to any of them through her. The idea is yours to make strong; if you think the brief is wrong, say so.

**Session.** Layer 3; parent Maya, session_017M8mhsZ4zD1GmnEFBGW95d (`send_message`). Nobody types here and no session waits for the owner. You start no sessions and no subagents. You have this machine's four cores. Python packages: `python3 -m pip install -q -r requirements-turbmom.txt`; one BLAS thread per process.

**Role.** Follow `.claude/agents/turbmom-grower.md`; you do that role's work yourself, with one change: you may commit, on your own branch only, exactly one file, `reports/turbmom_ops/ideas/round_2/cards/<idea>.md` (and, if you want, one script beside it). Commit and push at least every 30 minutes, unfinished work included, with `[skip ci]` in the title;
run `python tools/check_repo.py` before each push. Trailer: `Co-Authored-By: Claude Code <noreply@anthropic.com>`. No model names, nothing private.

**Read first:** `reports/turbmom_ops/ideas/round_2/grower_packet.md`. Open only what it names. Then the pick of yours in `chooser.md` and the seeds it was made from.

**What is wanted.** As much time as you like; there is no hurry, and thin work is sent back. Go through several rounds of building, failing and mending: when a form fails in your hands, find which assumption of the form failed and mend it inside the core. At least three forms built in different ways, each complete enough to be coded by a stranger.
Work the exact limits by script. Compare with the free data. Give one surprising prediction as a number with an uncertainty that a simulation could contradict. Say in words or signs what the forms give for two walls with unequal stress, for a wall in a turning frame and for a jet, without comparing with data.

**The card** ends with: what would kill each form and what would kill the core; every form tried, with its fate and the count; QUESTIONS FOR THE LIBRARIAN (about earlier work in the project's archive); questions to colleagues; files read; number of evaluations and solves; slips and exposures. About 15,000 to 20,000 characters.
You never write that the idea is dead or true; if you can't go on, write PARKED and what is missing. When the card is pushed, send Maya one short message with the commit. She comes back with facts from the archive and questions for a second round.
