"""Shared by the project's hooks.  They stop accidents, not intent, and they fail OPEN: an error in a hook lets the call through and says so."""
import json
import os
import re
import shlex
import sys
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or HERE.parents[1])


def off():
    """the one switch for all hooks: TURBMOM_HOOKS_OFF=1, or a file .claude/hooks.off in the project"""
    return os.environ.get("TURBMOM_HOOKS_OFF", "") not in ("", "0") or (PROJECT / ".claude/hooks.off").exists()


REPO_BEGAN, TURBULENCE_BEGAN = date(2026, 11, 29), date(2026, 12, 8)          # first commit; first commit of the turbulence project


def effort():
    """how long this has been going on, and where everything tried so far is written down"""
    now = datetime.now(timezone.utc)
    return (f"Now: {now:%d %B %Y, %H:%M} UTC. The repository began on {REPO_BEGAN:%d %B %Y} ({(now.date() - REPO_BEGAN).days} days ago), the turbulence work on "
            f"{TURBULENCE_BEGAN:%d %B %Y} ({(now.date() - TURBULENCE_BEGAN).days} days ago). Everything tried since, with why it failed and what is still open: "
            "reports/turbmom_ops/tried/README.md; search it before you plan: python tools/tried.py <words>. Failed there means that form, under those conditions; it doesn't close the idea. "
            "YOUR LAST JOB, whatever your task: bring that ledger up to date. If you can write, python tools/tried.py --template shows a line, --add my_line.json puts it in, --add T0274 change.json changes one; "
            "if you can't, or work outside a checkout, end your report with 'Ledger:' and the line (idea, what exactly was tested, what came out, why, shown or guessed, what stays open), "
            "or 'Ledger: nothing to add'. Whoever started you enters it.")


def deny(why):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": why}}))


def warn(event, text):
    print(json.dumps({"systemMessage": text, "hookSpecificOutput": {"hookEventName": event, "additionalContext": text}}))


def guarded(event, name, fn):
    """run a hook; whatever goes wrong inside it, the call goes on (exit status 0) with a visible warning"""
    if off():
        if event == "SessionStart":
            print("THE PROJECT'S HOOKS ARE OFF (.claude/hooks.off or TURBMOM_HOOKS_OFF): nothing guards closed files or pushes. Forgotten? See .claude/hooks/README.md")
        return
    try:
        fn(json.load(sys.stdin))
    except Exception as e:
        warn(event, f"WARNING: the hook {name} broke and let this through ({type(e).__name__}: {e}). Tell the lead of tools; .claude/hooks/README.md")


HEREDOC = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_]\w*)\1([^\n]*)\n(.*?)(?:\n[ \t]*\2[ \t]*(?=\n|$)|\Z)", re.S)
INTERPRETER = re.compile(r"\b(?:python[\d.]*|bash|sh|node|perl)\b[^\n|;&]*$")
WRAPPERS = {"sudo", "env", "time", "nohup", "nice", "command", "exec", "then", "do", "else", "if", "while", "until", "!", "{"}


def without_heredocs(command):
    """(the command with heredoc bodies taken out, the bodies that are fed to an interpreter)"""
    scripts = []

    def cut(m):
        if INTERPRETER.search(command[:m.start()].rsplit("\n", 1)[-1]):
            scripts.append(m.group(4))
        return " " + m.group(3) + "\n"
    return HEREDOC.sub(cut, command), scripts


def segments(command):
    """the simple commands of a shell line as word lists, wrappers and VAR=value taken off the front"""
    lex = shlex.shlex(command.replace("\\\n", " ").replace("\n", " ; "), posix=True, punctuation_chars="();<>|&")
    lex.whitespace_split, lex.commenters = True, ""
    out = [[]]
    try:
        words = list(lex)
    except ValueError:                       # an apostrophe in a comment, say: plain words are good enough then
        words = re.sub(r"([();<>|&]+)", r" \1 ", command.replace("\n", " ; ")).split()
    for word in words:
        if word and set(word) <= set("();|&"):
            out.append([])
        else:
            out[-1].append(word)
    for words in filter(None, out):
        while words:
            if words[0] in WRAPPERS or re.match(r"[A-Za-z_]\w*=", words[0]):
                words = words[1:]
            elif words[0] == "timeout" and len(words) > 2:
                words = words[1:]
                while words and (words[0].startswith("-") or re.fullmatch(r"[\d.]+[smhd]?", words[0])):
                    words = words[1:]
            else:
                break
        if words:
            yield words


def moved(cwd, words):
    """the directory after `cd` or `pushd`"""
    to = next((w for w in words[1:] if not w.startswith("-")), "~")
    return os.path.normpath(os.path.join(cwd, os.path.expanduser(os.path.expandvars(to))))
