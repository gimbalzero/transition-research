"""SubagentStart: tells every subagent the date, how long the project has run, and where everything tried so far is written down."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

BLIND = {"turbmom-seeder"}          # works without knowing what we tried, on purpose


def main(call):
    if call.get("agent_type") not in BLIND:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext": common.effort()}}))


if __name__ == "__main__":
    common.guarded("SubagentStart", "subagent_start", main)
