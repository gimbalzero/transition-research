---
name: turbmom-process-map
description: Read, repair or re-version the map of how we work in the turbmom project (numbered boxes, history, issue list). Use when a step of our process failed, stalled or was skipped, when you take a path that isn't on the map, for the daily process check, and before any change to how the work is organised.
---
# The process map

Page: `reports/turbmom_ops/process/README.md`. The map is a guide: leaving it is allowed, leaving it silently isn't.

**You noticed something (anyone).** Add one line to `process/issues.md`: next number, date, box, what happened, evidence (a path or commit), state `open`. One case is enough. Don't redraw the map, unless you are the lead coordinator. Helpers without write access to that file put the line in their report.

**Process check (lead coordinator, daily while work goes on, or when an alarm on the page goes off).**
1. Read the open lines and the alarms. Count, don't guess: `git log --since=<last check> --name-only` for judge reports, claims, lab book entries.
2. Seen twice, or once at high cost: choose the smallest cure, in this order: a lesson, a skill or check (`turbmom-make-skill`), a new map version.
3. Set the line's state. If a version's look-again date has come, write "What came of it" in `process/history.md`, also when it didn't help.

**A new version** (a box added, removed, moved or given another job):
1. Copy the newest `process/maps/vN.mmd` to the next number and edit that. Never edit an older one; the check refuses it.
2. A box is one line, `N12["12. Title<br/>detail"]` or with `{ }` for a decision. Keep numbers for good; a new box takes a number no version has used (`grep -ho 'N[0-9]*\[' maps/*`).
3. `history.md`: add `## Version N` with what broke, who saw it, what changes, what stays, the risk, **what should get better and the date we look**.
4. `python tools/process_map.py --write`, then `--check`, then `--diff N-1 N`: is every change you see one you meant?
5. Draw it and look at it before you show it (Chromium and Playwright are installed; `npm pack mermaid` gives `dist/mermaid.min.js`).
6. If a rule elsewhere now says something else, change it in the same commit (`orchestration.md`, "When the architecture changes"). The map never loosens a research rule: that is the owner's.
7. Merge to main, and send the owner the coloured picture (`--paint N-1 N`) with three sentences.
