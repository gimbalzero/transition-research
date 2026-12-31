# How the process changed, and why

For whoever wants the story, a lecture included. Oldest first. **Versions 1 to 5 were drawn afterwards, on 31 December 2026, from the dated commits named here;** each sums up some days in which rules came in one by one. From version 6 on each is drawn when it takes force. No scores here. Compare any two: `python tools/process_map.py --diff 2 5`, or `--paint 2 5` for a coloured picture.

```mermaid
timeline
  title What each version tried to fix
  10 December : 1. Judge every result
  11 December : 2. Derive first, rival lines compete
  16 December : 3. Climb a test ladder, check the judge
  21 December : 4. One dimension first, ideas grown apart from killing
  24 December : 5. One equation, nothing fitted, ten versions
  31 December : 6. Think like a theorist
```

## Version 1 (10 to 11 December 2026): judge every result
[map](maps/v1.mmd). Commits a5e93212 (judge), 0fe8ce76 (first audit), 817c2bec (rival explanations).
- **Before it.** Rules were tried on flows and written up by the session that made them.
- **New.** A judge who isn't told what we hope for: once before a run, once after.
- **What it showed.** The first audit found that a standard model passed the same tests. From then on a test counts only if standard models fail part of it.
- **What was still wrong.** Rules came first and reasons afterwards.

## Version 2 (11 to 16 December): derive first, lines compete
[map](maps/v2.mmd). Commits e4feed26 (paper first), 7e5b2839 (competing lines).
- **New.** A judged derivation before any run; exact steps, assumptions and fitted numbers kept apart; several kinds of rule side by side, each with a lead; scouts; a check of what is already published; quick sketches that never count as evidence.
- **What worked, and stayed.** Paper before computer; the split between sketch and claim; naming the assumption that broke.
- **What broke.** Every line ended benched. The lines each defended a kind of formula, not an explanation.

## Version 3 (16 to 21 December): test ladder, a check on the judge
[map](maps/v3.mmd). Commits 24a94e0f (number register, ladder, helper sessions), 7ab50591 (referee, inventor).
- **New.** Helpers with one bounded task in place of line leads; easy flows before hard ones; a register of every number in a rule; a referee for the judge's big calls; an inventor for one named blocker.
- **What worked, and stayed.** The register and the referee.
- **What broke.** One, two and three dimensions were worked on at once, on a benchmark whose targets weren't settled. A miss could be the rule, the solver or the target.

## Version 4 (21 to 24 December): one dimension first
[map](maps/v4.mmd). Commits cd27980c (one-dimensional benchmark), 951385aa (idea rounds), 27662546 (team leads), 22e296c5 (skills).
- **New.** A benchmark with checked targets, limits and solver; standard models scored first; each version scored once; ideas grown by one mind and tested by another; team leads; lessons turned into skills, and into hooks that stop known mistakes.
- **What worked, and stayed.** The benchmark: version 1 of our rule was scored on it fairly. Hooks and skills.
- **What broke.** Messages between sessions were measured by the owner at about half of our context use. And a rule with fitted numbers, however well scored, explains nothing; the owner raised the goal.

## Version 5 (24 to 31 December): one equation, nothing fitted
[map](maps/v5.mmd). Commits 4923cec4 (goal), 361b9086 (theory book), 639e0e98 (no hidden tuning), a8aaace8 (rival fixes), 350530c3 to 64c23cb8 (versions 3 to 10).
- **New.** The theory book; the test kit that catches faults early; rivals for a fix; ten versions with their own coordinators; one round of "claims first" (30 December).
- **What worked, and stays.** The theory book; the kit; no hidden tuning; judges who really do overturn things (on 31 December one struck down the coordinator's main sentence, and remembered a limit that had been overlooked).
- **What broke.** The loop closed on itself. The fault of the last test chose the next idea, known theories were the starting point, and nearly every finding went to a judge: about 266 judge reports filed since 24 December against 41 entries in the lab book since it began (counts of 31 December). Many true small findings; no equation reached the freeze.
- **Who saw it.** The owner, on 31 December: a month of finding what fails, and too little of what a strong theorist does.

## Version 6 (from 31 December): think like a theorist
[map](maps/v6.mmd). Asked for by the owner; drawn by Ada.
- **What changes.** One sharp question at a time (27). Ideas start as a physical claim of our own (8), after free invention (7); the last fault no longer chooses them (6 is gone). The main work is solving the smallest flow that holds the whole difficulty (11), then predicting a number on paper (28), then letting someone else try it in minutes (29). Judges come in for what survives (16). One repair (18), then a new claim. Larger simulations only check a number predicted beforehand (14). The process has a loop of its own for faults (30 to 32).
- **What stays.** Nothing fitted, nothing tuned; the research rules; the record; the whole road from freeze to final check.
- **First question.** How does turbulence near a wall keep itself alive, and what sets its strength?
- **The risk, said beforehand.** A rule that works in a tiny flow may fail in a full one.
- **What should get better, fixed now; we look on 7 January 2027:**

| Sign | Better means |
|---|---|
| Claims of our own written down | at least 6 |
| Runs that had a number predicted beforehand | all |
| Claims that survive the small flow and go to a judge | at least 1 |
| New judge reports against new claims and derivations | fewer |

  If twelve claims have been tried and none survives, the small flow or the way we use it (box 11) is changed first, not the thirteenth claim.
- **What came of it.** Open.
