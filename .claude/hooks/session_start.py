"""SessionStart: installs pinned packages that are missing (cloud sessions only), prints the date, how long the project has run, the one-page map and where the team is listed."""
import os
import re
import subprocess
import sys
from importlib.metadata import PackageNotFoundError, version

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

PINS = "requirements-turbmom.txt"
LIMIT = 170          # seconds; the settings stop the hook at 200


def missing():
    """pins of the requirements file that this Python doesn't have"""
    out = []
    for line in (common.PROJECT / PINS).read_text().splitlines():
        m = re.match(r"\s*([\w.-]+)==([^\s#;]+)", line)
        if m:
            try:
                have = version(m.group(1))
            except PackageNotFoundError:
                have = None
            if have != m.group(2):
                out.append(m.group(0).strip())
    return out


def packages():
    need = missing()
    if not need:
        return "Python packages: all pinned versions are installed."
    if os.environ.get("CLAUDE_CODE_REMOTE") != "true":
        return f"Python packages missing or not the pinned version: {', '.join(need)}. Install: python3 -m pip install -r {PINS}"
    try:
        r = subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--disable-pip-version-check", "-r", str(common.PROJECT / PINS)],
                           capture_output=True, text=True, timeout=LIMIT)
        if r.returncode == 0:
            return f"Python packages installed: {', '.join(need)}."
        why = (r.stderr.strip().splitlines() or ["no message"])[-1]
    except subprocess.TimeoutExpired:
        why = f"stopped after {LIMIT} s"
    return f"WARNING: the pinned packages could not be installed ({why}). Skill turbmom-env-setup."


def main(call):
    try:
        said = packages()
    except Exception as e:
        said = f"WARNING: the package check broke ({type(e).__name__}: {e}). Skill turbmom-env-setup."
    print(said)
    print(common.effort())
    if call.get("source") == "resume":
        return
    ops = common.PROJECT / "reports/turbmom_ops"
    print("Who is who, and whom to ask: reports/turbmom_ops/roster.md. Hooks in force, and how to turn them off: .claude/hooks/README.md.\n")
    text = (ops / "map.md").read_text()
    print(text if len(text) < 8000 else text[:8000] + "\n[cut: read reports/turbmom_ops/map.md]")


if __name__ == "__main__":
    common.guarded("SessionStart", "session_start", main)
