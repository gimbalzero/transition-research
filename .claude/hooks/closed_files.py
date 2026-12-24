"""PreToolUse on Read, Grep, Glob, Bash: refuses to open a closed file unless this session is cleared for its group.

The list is closed_files.json.  Clearance is .claude/clearance.local.json (never committed), written by whoever starts the session:
    {"groups": ["scores"], "by": "Ada", "why": "audit of run 3"}
LIMITS.  It prevents accidents, not intent.  A Bash command is matched only by the paths written in it: a script that opens a closed file
itself is not seen (so replays, tests and CI work), nor is a path put together in a variable.  A broad search is refused only when a closed
file would really show up in its output.  The clearance holds for the session and all its subagents.
"""
import fnmatch
import glob
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

LIST = common.HERE / "closed_files.json"
CLEARANCE = common.PROJECT / ".claude/clearance.local.json"
# these name a path without showing what is in it
SILENT = {"ls", "echo", "printf", "test", "[", "[[", "stat", "du", "sha256sum", "md5sum", "mkdir", "rm", "rmdir", "mv", "touch", "chmod", "cd", "pushd", "tree", "wc"}
GIT_SILENT = {"add", "rm", "mv", "commit", "status", "checkout", "restore", "reset", "merge", "fetch", "push", "pull", "ls-files", "ls-tree", "rev-parse",
              "check-ignore", "worktree", "branch", "stash", "clean"}
OPENS = re.compile(r"\b(?:open|\w*read\w*|\w*load\w*|Path|genfromtxt|glob|cat|head|tail|less|sed|awk|grep|rg)\b")
GIT_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree"}


def load():
    data = json.loads(LIST.read_text())
    cleared = json.loads(CLEARANCE.read_text())["groups"] if CLEARANCE.exists() else []
    unknown = set(cleared) - set(data["groups"])
    if unknown:
        raise ValueError(f"clearance.local.json names unknown groups {sorted(unknown)}")
    shut = [(name, g["reason"], [_pattern(p) for p in g["paths"]], g["paths"]) for name, g in data["groups"].items() if name not in cleared]
    return shut, data["ask"]


def _pattern(p):
    """matches the path in any checkout: from a directory boundary; a directory closes all below it"""
    body = re.escape(p.rstrip("/")).replace(r"\*", "[^/]*").replace(r"\[0\-9\]", "[0-9]")
    return re.compile(r"(?:^|/)" + body + ("/" if p.endswith("/") else "$"))


def closed(path, shut):
    """(group, reason) when the path is closed; the name as written and where it leads to are both looked at"""
    for p in {os.path.normpath(path), os.path.realpath(path)}:
        folder = p + "/" if not os.path.isfile(p) else p          # a rule for a directory doesn't close a file with such a name
        for name, reason, patterns, _ in shut:
            if any(r.search(p) or r.search(folder) for r in patterns):
                return name, reason
    return None


def refuse(path, hit, ask, more=""):
    root = str(common.PROJECT) + os.sep
    common.deny(f"Closed file: {path[len(root):] if path.startswith(root) else path} (group \"{hit[0]}\"). Why: {hit[1]}. "
                f"If your task needs it, ask {ask} for clearance; don't work around this.{more} (.claude/hooks/README.md)")


def below(folder, shut):
    """closed files under a folder of any checkout"""
    top = Path(folder)
    root = next((p for p in (top, *top.parents) if (p / ".git").exists()), None)
    for name, reason, _, paths in shut if root else ():
        for p in paths:
            for hit in glob.iglob(str(root / p)):
                files = [os.path.join(d, f) for d, _, fs in os.walk(hit) for f in fs] if os.path.isdir(hit) else [hit]
                for f in files:
                    if Path(f).is_relative_to(top):
                        yield f, (name, reason)


def shown_by_search(folder, pattern, shut, ignore_case=False, keep=None, fixed=False):
    """the first closed file whose text a search of the folder (or of a list of files) would print"""
    try:
        rx = re.compile(re.escape(pattern) if fixed else pattern, re.I if ignore_case else 0)
    except re.error:
        rx = re.compile(re.escape(pattern), re.I if ignore_case else 0)
    files = below(folder, shut) if isinstance(folder, str) else ((f, closed(f, shut)) for f in folder)
    for f, hit in files:
        if not hit or not os.path.isfile(f):
            continue
        if keep and not keep(f) or os.path.getsize(f) > 5_000_000:
            continue
        if rx.search(Path(f).read_text(errors="replace")):
            return f, hit
    return None


NARROW = " If it was a broad search: leave the closed files out, or list file names only."


def by_glob(patterns, folder):
    """does a file pass the search's globs?  (!x leaves out)"""
    def keep(f):
        rel, base, use = os.path.relpath(f, folder), os.path.basename(f), [g for g in patterns if not g.startswith("!")]
        fits = lambda g: fnmatch.fnmatch(rel, g.lstrip("/")) or fnmatch.fnmatch(base, g) or fnmatch.fnmatch(rel, g.replace("**/", ""))
        return (not use or any(map(fits, use))) and not any(fits(g[1:]) for g in patterns if g.startswith("!"))
    return keep


def braces(text):
    m = re.search(r"\{([^{}]*,[^{}]*)\}", text)
    return [text] if not m else [x for part in m.group(1).split(",") for x in braces(text[:m.start()] + part + text[m.end():])]


def search_words(words):
    """grep, rg or git grep: (pattern, folders, globs, ignore case, fixed, prints text of files not named one by one)"""
    git = words[0] == "git"
    args = words[words.index("grep") + 1:] if git else words[1:]
    pattern, places, globs, flags, i = None, [], [], "", 0
    takes = {"-m", "-A", "-B", "-C", "-t", "-T", "-j", "--type", "--max-count"}
    while i < len(args):
        a = args[i]
        if a in ("-e", "--regexp") and i + 1 < len(args):
            pattern, i = args[i + 1], i + 1
        elif a in ("-g", "--glob") and i + 1 < len(args):
            globs, i = globs + braces(args[i + 1]), i + 1
        elif re.match(r"--(glob|include|exclude|exclude-dir)=", a):
            key, value = a.split("=", 1)
            globs += [("!" if "exclude" in key else "") + v + ("/*" if key == "--exclude-dir" else "") for v in braces(value)]
        elif a in takes:
            i += 1
        elif a.startswith("--"):
            flags += {"--recursive": "r", "--files-with-matches": "l", "--count": "c", "--quiet": "q", "--ignore-case": "i", "--fixed-strings": "F"}.get(a, "")
        elif a.startswith("-") and len(a) > 1:
            flags += a[1:]
        elif pattern is None:
            pattern = a
        else:
            places.append(a)
        i += 1
    deep = git or words[0] == "rg" or "r" in flags or "R" in flags
    prints = (deep or any(c in p for p in places for c in "*?[")) and not set(flags) & set("lcqL")
    return pattern, places or ["."], globs, "i" in flags, "F" in flags or words[0] == "fgrep", prints


def bash(command, cwd, shut):
    """(path, hit) of the first closed file the command would open"""
    text, scripts = common.without_heredocs(command)
    for body in scripts:
        for line in filter(OPENS.search, body.splitlines()):              # a line that only mentions a path is no reading of it
            for word in re.findall(r"[\w./*-]*/[\w./*-]+", line):
                hit = closed(os.path.join(cwd, word), shut)
                if hit:
                    return word, hit
    for words in common.segments(text):
        tool = os.path.basename(words[0])
        if tool in ("cd", "pushd"):
            cwd = common.moved(cwd, words)
            continue
        here, redirect = cwd, False
        if tool == "git":
            i = 1
            while i < len(words) and words[i].startswith("-"):
                if words[i] == "-C" and i + 1 < len(words):
                    here = os.path.join(here, words[i + 1])
                i += 2 if words[i] in GIT_WITH_VALUE else 1
            verb = words[i] if i < len(words) else ""
            if verb in GIT_SILENT or verb in ("diff", "log", "show") and {"--stat", "--name-only", "--name-status", "--oneline"} & set(words) and "-p" not in words:
                continue
            words = ["git"] + words[i:]
        elif tool in SILENT or tool == "find" and not any(w.startswith(("-exec", "-ok")) for w in words):
            continue
        search = tool in ("grep", "egrep", "fgrep", "rg") or tool == "git" and words[1:2] == ["grep"]
        sought = search_words(words)[0] if search else None
        for w in words[1:]:
            if search and w == sought:                        # what is searched for, not where
                sought = None
                continue
            if set(w) <= set("<>&"):
                redirect = ">" in w
                continue
            if redirect:                                      # written to, not read
                redirect = False
                continue
            for part in {w, w.split("=", 1)[-1], w.split(":", 1)[-1]}:             # --file=PATH, REV:PATH
                if not part or part.startswith("-") or len(part) > 1000 or "\n" in part:
                    continue
                full = os.path.join(here, os.path.expanduser(os.path.expandvars(part)))
                if search and any(c in part for c in "*?["):              # grep word *.md: looked at below
                    continue
                for f in ([full] + glob.glob(full) if any(c in part for c in "*?[") else [full]):
                    hit = closed(f, shut)
                    if hit:
                        return f, hit
        if search:
            pattern, places, globs, nocase, fixed, prints = search_words(words)
            for place in places if prints and pattern is not None else ():
                folder = os.path.normpath(os.path.join(here, place))
                many = any(c in place for c in "*?[")
                if many or os.path.isdir(folder):
                    found = shown_by_search(sorted(glob.glob(folder)) if many else folder, pattern, shut, nocase,
                                            None if many else by_glob(globs, folder), fixed)
                    if found:
                        return found
    return None


def main(call):
    shut, ask = load()
    tool, given, cwd = call["tool_name"], call["tool_input"], call.get("cwd") or os.getcwd()
    at = lambda p: os.path.normpath(os.path.join(cwd, os.path.expanduser(p)))
    if tool == "Read":
        path = at(given["file_path"])
        hit = closed(path, shut)
        if hit:
            refuse(path, hit, ask)
    elif tool in ("Grep", "Glob"):
        folder = at(given.get("path") or ".")
        glob_ = given.get("glob") if tool == "Grep" else given["pattern"]
        fixed = re.split(r"[*?\[{]", glob_)[0] if glob_ and not glob_.startswith("!") else ""
        for path in (folder, os.path.normpath(os.path.join(folder, fixed)), os.path.normpath(os.path.join(folder, glob_ or "."))):
            hit = closed(path, shut)
            if hit:
                return refuse(path, hit, ask)
        if tool == "Grep" and given.get("output_mode") == "content" and os.path.isdir(folder):
            globs = [g for part in re.split(r"\s+|,(?![^{]*\})", glob_ or "") if part for g in braces(part)]
            found = shown_by_search(folder, given["pattern"], shut, bool(given.get("-i")), by_glob(globs, folder))
            if found:
                refuse(*found, ask, NARROW)
    elif tool == "Bash":
        found = bash(given["command"], cwd, shut)
        if found:
            refuse(os.path.normpath(found[0]), found[1], ask, NARROW)


if __name__ == "__main__":
    common.guarded("PreToolUse", "closed_files", main)
