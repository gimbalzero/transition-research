"""The project's hooks (.claude/hooks): refuse, allow, and let everything through when they break."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCORES = "reports/turbmom_ops/b1d/run3/scores.md"


@pytest.fixture
def project(tmp_path):
    """a small checkout with the hooks, one closed file with made-up content, and one open file"""
    top = tmp_path / "work"
    shutil.copytree(ROOT / ".claude/hooks", top / ".claude/hooks", ignore=shutil.ignore_patterns("__pycache__"))
    for name, text in ((SCORES, "made-up score 12\n"), ("data/channel_injection_suction/x.dat", "1 2\n"), ("reports/open.md", "made-up text\n"),
                       ("reports/turbmom_ops/map.md", "THE MAP\n"), ("requirements-turbmom.txt", ""), (".gitignore", ".claude/\n__pycache__/\n"),
                       ("tools/check_repo.py", "import sys, pathlib\nopen('ran', 'a').write('x')\nsys.exit('broken rule' if pathlib.Path('bad').exists() else 0)\n")):
        (top / name).parent.mkdir(parents=True, exist_ok=True)
        (top / name).write_text(text)
    (top / ".gitignore").write_text(".claude/\nran\n")
    git = ["git", "-C", str(top), "-c", "user.name=t", "-c", "user.email=t@example.org", "-c", "commit.gpgsign=false"]
    subprocess.run(["git", "init", "-q", str(top)], check=True)
    subprocess.run([*git, "add", "-A"], check=True)
    subprocess.run([*git, "commit", "-qm", "start"], check=True)
    return top


def call(project, hook, payload, **env):
    """run the command of settings.json as the app does; (decision or None, reason or warning)"""
    settings = json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]
    line = next(h["command"] for part in settings.values() for m in part for h in m["hooks"] if f"/{hook}.py" in h["command"])
    env = {k: v for k, v in os.environ.items() if k not in ("TURBMOM_HOOKS_OFF", "CLAUDE_CODE_REMOTE")} | {"CLAUDE_PROJECT_DIR": str(project)} | env
    env["PATH"] = f"{Path(sys.executable).parent}:{env['PATH']}"
    text = payload if isinstance(payload, str) else json.dumps(payload)
    r = subprocess.run(["sh", "-c", line], input=text, capture_output=True, text=True, env=env, cwd=project)
    assert r.returncode == 0, r                           # 2 would block the call
    if hook == "session_start":
        return r.stdout
    out = json.loads(r.stdout) if r.stdout.strip() else {}
    special = out.get("hookSpecificOutput", {})
    return special.get("permissionDecision"), special.get("permissionDecisionReason") or out.get("systemMessage", "")


def tool(project, name, hook="closed_files", cwd=None, **given):
    return call(project, hook, {"tool_name": name, "tool_input": given, "cwd": str(cwd or project)})


def sh(project, command, **more):
    return tool(project, "Bash", command=command, **more)


# ---------------------------------------------------------------- closed files

def test_read_is_refused_with_file_reason_and_whom_to_ask(project):
    verdict, why = tool(project, "Read", file_path=str(project / SCORES))
    assert verdict == "deny" and SCORES in why and "steer" in why and "roster.md" in why
    assert tool(project, "Read", file_path=str(project / "reports/open.md")) == (None, "")


def test_a_link_and_another_checkout_are_seen_through(project, tmp_path):
    (project / "link").symlink_to(project / SCORES)
    assert tool(project, "Read", file_path=str(project / "link"))[0] == "deny"
    assert tool(project, "Read", file_path=str(tmp_path / "other" / SCORES))[0] == "deny"


@pytest.mark.parametrize("command", [
    f"cat {SCORES}", f"head -5 ./{SCORES} | wc", "cd reports/turbmom_ops/b1d/run3 && cat scores.md", "cat reports/turbmom_ops/b1d/run3/*.md",
    "cat reports/turbmom_ops/b1d/run?/scores.md", f"git show HEAD:{SCORES}", f"git diff HEAD~1 -- {SCORES}", f"timeout 5 sed -n 1,3p {SCORES}",
    f"python - <<'E'\nprint(open('{SCORES}').read())\nE", "grep -rn score reports", "cd reports; rg score", "grep score reports/turbmom_ops/b1d/run3/*.md", "git grep score",
    "cat data/channel_injection_suction/x.dat", f"cat < {SCORES}", f"cat {SCORES}  # don't", f"grep score {SCORES}", "find reports/turbmom_ops/b1d/run3 -name '*.md' -exec cat {} +", f"git cat-file -p HEAD:{SCORES}", f"python tools/any.py --file={SCORES}"])
def test_commands_that_open_a_closed_file_are_refused(project, command):
    assert sh(project, command)[0] == "deny"


@pytest.mark.parametrize("command", [
    "python tools/verify_logs.py validation/turbmom_x.py", "python -m pytest -q tests/test_vault.py", f"git add {SCORES}", f"ls -l {SCORES}",
    f"git log --stat -- {SCORES}", "git diff --stat", f"grep -rn '{SCORES}' tools reports/open.md", f"grep -rne {SCORES} tools", "wc -l reports/turbmom_ops/b1d/run3/*.md",
    "find reports/turbmom_ops/b1d/run3 -name '*.md'", f"python3 - <<'E'\ntext = 'see {SCORES}'\nE", f"git commit -m 'scores in {SCORES}'", f"git commit -F - <<'E'\nsee {SCORES}\nE",
    f"cat > note.md <<'E'\nsee {SCORES}\nE", "grep -rl score reports", "grep other reports/turbmom_ops/b1d/run3/*.md", "grep -rn nowhere-to-be-found reports", "grep -rn 'made-up text' reports",
    "grep -rn --exclude=scores.md score reports", "rg -g '!**/run3/**' score reports", f"echo x > {SCORES}", "ls  # don't"])
def test_other_commands_pass(project, command):
    verdict, said = sh(project, command)
    assert verdict is None and not said


def test_grep_and_glob(project):
    assert tool(project, "Grep", pattern="score", path=str(project / "reports/turbmom_ops/b1d/run3"))[0] == "deny"
    assert tool(project, "Grep", pattern="score", output_mode="content")[0] == "deny"
    assert tool(project, "Grep", pattern="score", output_mode="content", glob="!**/run3/**")[0] is None
    assert tool(project, "Grep", pattern="score", output_mode="content", glob="*.py")[0] is None
    assert tool(project, "Grep", pattern="score")[0] is None                                  # names of files only
    assert tool(project, "Grep", pattern="made-up text", output_mode="content")[0] is None
    assert tool(project, "Glob", pattern="reports/turbmom_ops/b1d/run3/*")[0] == "deny"
    assert tool(project, "Glob", pattern="**/*.md")[0] is None


def test_a_rule_for_a_directory_does_not_close_a_file_of_that_name(project):
    (project / "reports/turbmom_ops/b1d/hst_run5_notes.md").write_text("made up\n")
    assert sh(project, "cat reports/turbmom_ops/b1d/hst_run5_notes.md") == (None, "")


def test_clearance_opens_its_group_only(project):
    (project / ".claude/clearance.local.json").write_text('{"groups": ["scores"], "by": "a test"}')
    assert sh(project, f"cat {SCORES}")[0] is None
    assert sh(project, "cat data/channel_injection_suction/x.dat")[0] == "deny"


def test_the_list_closes_what_it_should_in_this_repository():
    sys.path.insert(0, str(ROOT / ".claude/hooks"))
    import closed_files as C
    data = json.loads(C.LIST.read_text())
    shut = [(n, g["reason"], [C._pattern(p) for p in g["paths"]], g["paths"]) for n, g in data["groups"].items()]
    files = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
    group = {f: (C.closed(str(ROOT / f), shut) or (None,))[0] for f in files}
    for g in data["groups"].values():
        for p in g["paths"]:
            assert p == "SEALED/" or any(C._pattern(p).search(f) for f in files), f"{p} closes nothing"
    b1d = "reports/turbmom_ops/b1d/"
    assert group[b1d + "distance.md"] == group[b1d + "run3/diagnosis.md"] == group[b1d + "v1r_run/README.md"] == group[b1d + "ke_run1/README.md"] == "scores"
    assert group["reports/turbmom_ops/vault/heldout1.commit.json"] == "sealed"
    assert group["reports/turbmom_ops/vault/README.md"] is group[b1d + "SPEC.md"] is group["tools/b1d_score.py"] is group["tests/test_vault.py"] is group["reports/turbmom_ops/map.md"] is None


# ---------------------------------------------------------------- before a push

def ran(project):
    return len((project / "ran").read_text()) if (project / "ran").exists() else 0


def test_push_runs_the_check_once_per_state(project, tmp_path):
    push = lambda command, cwd=None: tool(project, "Bash", hook="before_push", command=command, cwd=cwd)
    assert push("git status")[0] is None and push("echo git push")[0] is None and ran(project) == 0
    assert push("git push -q origin x 2>&1 | tail -2") == (None, "") and ran(project) == 1
    assert push(f"cd {project} && git push", cwd=tmp_path)[0] is None and ran(project) == 1            # the same state
    (project / "bad").write_text("")
    for command in (f"cd {project}; git push", f"git -C {project} push", "GIT_TRACE=0 timeout 60 git -c a.b=c push"):
        verdict, why = push(command, cwd=project if "timeout" in command else tmp_path)
        assert verdict == "deny" and "broken rule" in why
    (project / "bad").unlink()
    assert push("git push")[0] is None


def test_push_of_another_repository_is_left_alone(project, tmp_path):
    subprocess.run(["git", "init", "-q", str(tmp_path / "else")], check=True)
    assert tool(project, "Bash", hook="before_push", command="git push", cwd=tmp_path / "else") == (None, "")


# ---------------------------------------------------------------- session start

def test_session_start_prints_the_map_and_never_fails(project):
    said = call(project, "session_start", {"source": "startup"})
    assert "THE MAP" in said and "roster.md" in said and "29 November 2026" in said and "tools/tried.py" in said
    assert "THE MAP" not in call(project, "session_start", {"source": "resume"})
    (project / "requirements-turbmom.txt").write_text("numpy==0.0.1\n")
    assert "numpy==0.0.1" in call(project, "session_start", {"source": "startup"})                    # not in the cloud: told, not installed
    (project / "requirements-turbmom.txt").unlink()
    said = call(project, "session_start", {"source": "startup"})
    assert "WARNING" in said and "THE MAP" in said


def test_a_subagent_is_told_date_and_ledger_but_the_seeder_is_not(project):
    line = next(h["command"] for m in json.loads((ROOT / ".claude/settings.json").read_text())["hooks"]["SubagentStart"] for h in m["hooks"])
    said = [subprocess.run(["sh", "-c", line], input=json.dumps({"agent_type": a}), capture_output=True, text=True, env=os.environ | {"CLAUDE_PROJECT_DIR": str(project)}).stdout
            for a in ("general-purpose", "turbmom-seeder")]
    assert "tried/README.md" in json.loads(said[0])["hookSpecificOutput"]["additionalContext"] and said[1] == ""


# ---------------------------------------------------------------- broken hooks let everything through

@pytest.mark.parametrize("hook", ["closed_files", "before_push"])
def test_broken_input_passes_with_a_warning(project, hook):
    for payload in ("not json", {"tool_name": "Bash"}):
        verdict, said = call(project, hook, payload)
        assert verdict is None and "WARNING" in said


@pytest.mark.parametrize("hook, broken", [("closed_files", "closed_files"), ("closed_files", "common"), ("before_push", "before_push"), ("session_start", "session_start")])
def test_a_hook_that_cannot_even_start_passes_with_a_warning(project, hook, broken):
    (project / f".claude/hooks/{broken}.py").write_text("def broken(:\n")
    out = call(project, hook, {"tool_name": "Bash", "tool_input": {"command": "git push"}, "source": "startup"})
    assert "UNCHECKED" in (out if hook == "session_start" else out[1]) and (hook == "session_start" or out[0] is None)


def test_a_broken_list_or_clearance_passes_with_a_warning(project):
    (project / ".claude/clearance.local.json").write_text('{"groups": ["no such group"]}')
    assert "unknown groups" in sh(project, f"cat {SCORES}")[1]
    (project / ".claude/hooks/closed_files.json").write_text("{")
    verdict, said = sh(project, f"cat {SCORES}")
    assert verdict is None and "WARNING" in said


def test_a_checkout_without_the_hooks_and_the_switch(project):
    assert call(project, "closed_files", {"tool_name": "Read", "tool_input": {"file_path": SCORES}}, TURBMOM_HOOKS_OFF="1") == (None, "")
    (project / ".claude/hooks.off").touch()
    assert "HOOKS ARE OFF" in call(project, "session_start", {"source": "startup"})
    assert sh(project, f"cat {SCORES}") == (None, "")
    shutil.rmtree(project / ".claude/hooks")
    assert sh(project, f"cat {SCORES}") == (None, "")
