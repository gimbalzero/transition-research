"""Claude Code and Codex must run byte-identical instructions, skills and agents (tools/check_agent_setup.py)."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_runtime_parity():
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "check_agent_setup.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
