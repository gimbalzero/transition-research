# Trial of the hooks in a real cloud session (2026-12-23)

Leopold. App: 2.1.357 (Claude Code). Code tried: commit 45151c7. All three hooks load and work.

| Hook | Made to fire: what I saw | Stayed quiet: what I saw |
|---|---|---|
| `session_start.py` | Before my first action: `SessionStart:startup hook success: Python packages installed: scipy==1.18.1, sympy==1.14.0, matplotlib==3.11.2.`, the line naming roster and hooks guide, and the whole map. The roster is named, not printed | Resume not tried |
| `closed_files.py`, Read | `b1d/distance.md`: `PreToolUse:Read hook error: Closed file: ... (group "scores"). Why: ... don't work around this.` | `map.md`: no message. Grep with content for "hook" over `reports/turbmom_ops`: matches, no message |
| `closed_files.py`, Bash | `head -3` of the same file: same refusal, plus "If it was a broad search: leave the closed files out, or list file names only" | `git`, `cat`, edits, `verify_logs.py` (OK), pytest (63 passed): no message |
| `before_push.py` | Staged `data/hook_trial/x.csv`: `Not pushed: tools/check_repo.py fails in ... [FAIL] citations (1) data/hook_trial/: no README` | Violation removed: the push went through, no message |
| `.claude/hooks.off` | Created without any prompt from the app; map read and `git status` ran; file removed | Not shown: that it lifts a refusal (I opened nothing closed). Broken-hook warning: not seen |

## F. What annoys, or refuses wrongly
The first four were found by feeding `closed_files.py` made-up calls (it answers only refuse or pass), not by running them in the session.
1. **Wrong refusal:** searching for references to a closed file, `grep -rn 'reports/turbmom_ops/b1d/distance.md' tools`: the pattern is read as a path to open.
2. **Wrong refusal:** a `python3` heredoc that only mentions a closed path in a string. The same text in `cat > f <<X` or `git commit -m` passes.
3. `find reports/turbmom_ops/b1d/run3 -name '*.md'` and `wc -l reports/turbmom_ops/b1d/*.md` are refused, though they show only names and counts.
4. A content search for an ordinary word ("channel") over `reports/turbmom_ops` is refused as a whole; the file named is `vault/README.md`.
   If that README holds nothing sealed, take it off the list. `grep -rl` passes.
5. **Gap:** `git log -p -1 -- reports/turbmom_ops` passes, so a folder path with `-p` can print closed text. The guide names only the no-path case.
6. **Scores reach everybody anyway:** the map printed at session start gives score totals and which row groups are near, also to whoever builds a law.
   It also links `b1d/distance.md`, which refuses.
7. A push of a new state waits for `check_repo.py`: 34 s here (limit 150 s). Each closed-file check: 0.06 to 0.2 s, not noticeable.
8. With the switch on, nothing says the hooks are off, also not at the next session start. One printed line would stop a forgotten file going unnoticed.

## After the trial (tools lead, same day)
Points 1 to 3 are changed as proposed; 4: the vault's README is off the list, its data files stay on; 5: written in the guide; 8: the next session start says
that the hooks are off. 6: the map is the coordinator's page and theirs to decide. 7 stays. Each change has a test.
Real calls at 8adb082 (Leopold): grep for the closed path, a heredoc printing it, `wc -l` and `find` on `b1d/run3` passed; Read of `b1d/distance.md` still refused.

## A broken hook (Leopold, at 4a36882, local copy only)
**Nothing blocked.** With `def broken(:` atop `closed_files.py`, Read, `git status` and Grep ran; atop `common.py`, Read and `git status` ran. No way out was needed.
The warning **reached my context**, on every such call: `PreToolUse:Read hook additional context: WARNING: the hook closed_files did not run (it broke before it could say
why) and let this through UNCHECKED. Tell the lead of tools; .claude/hooks/README.md`. Whether the person watching sees it, I can't tell.
With `common.py` broken each Bash call warns twice, the second for `before_push`, also when nothing is pushed. Both files restored; Read of `b1d/distance.md` refused again.
New machine after the pause: the start-up message came again, the packages line only (no map on resume). A broken `session_start.py` was not tried.
