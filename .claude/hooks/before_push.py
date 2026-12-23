"""PreToolUse on Bash: before `git push`, tools/check_repo.py must pass in the checkout that is pushed.

The checkout is found through `cd` and `git -C` in the command.  A state that has just passed (same commit, same changes in the working tree)
is not checked twice; the mark is kept in the git directory.  LIMIT: the hook runs before the whole command line, so in
`git commit ... && git push` it checks the files as they are before that commit.
"""
import hashlib
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

LIMIT = 150          # seconds; the settings stop the hook at 180


def pushed_from(command, cwd):
    """the directories in which the command pushes"""
    for words in common.segments(common.without_heredocs(command)[0]):
        if words[0] in ("cd", "pushd"):
            cwd = common.moved(cwd, words)
        elif os.path.basename(words[0]) == "git":
            here, i = cwd, 1
            while i < len(words) and words[i].startswith("-"):
                if words[i] == "-C" and i + 1 < len(words):
                    here = os.path.normpath(os.path.join(here, os.path.expanduser(os.path.expandvars(words[i + 1]))))
                i += 2 if words[i] in ("-C", "-c", "--git-dir", "--work-tree") else 1
            if words[i:i + 1] == ["push"]:
                yield here


def git(where, *args):
    r = subprocess.run(["git", "-C", str(where), *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def state(top):
    parts = [git(top, "rev-parse", "HEAD"), git(top, "status", "--porcelain"), git(top, "diff", "HEAD")]
    return hashlib.sha256("\0".join(p or "" for p in parts).encode()).hexdigest()


def main(call):
    if call["tool_name"] != "Bash" or "push" not in call["tool_input"]["command"]:
        return
    for where in dict.fromkeys(pushed_from(call["tool_input"]["command"], call.get("cwd") or os.getcwd())):
        top = git(where, "rev-parse", "--show-toplevel")
        if not top or not (Path(top) / "tools/check_repo.py").is_file():
            continue                                            # another repository
        mark = Path(git(top, "rev-parse", "--absolute-git-dir")) / "check_repo_passed"
        now = state(top)
        if mark.exists() and mark.read_text() == now:
            continue
        try:
            r = subprocess.run([sys.executable, "tools/check_repo.py"], cwd=top, capture_output=True, text=True, timeout=LIMIT)
        except subprocess.TimeoutExpired:
            common.warn("PreToolUse", f"WARNING: tools/check_repo.py took over {LIMIT} s and was stopped; the push went on UNCHECKED. Run it by hand.")
            continue
        if r.returncode:
            said = "\n".join((r.stdout + r.stderr).strip().splitlines()[-25:])
            return common.deny(f"Not pushed: tools/check_repo.py fails in {top}. Fix this, then push again.\n{said}")
        mark.write_text(now)


if __name__ == "__main__":
    common.guarded("PreToolUse", "before_push", main)
