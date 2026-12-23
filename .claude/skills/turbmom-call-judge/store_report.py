"""Store the last hand-back of a subagent, word for word.

    python store_report.py OUT.md SUBAGENT.jsonl "JUDGE REPORT" "text that must stand in its first line"

It takes only what the subagent handed back, never text it merely read, refuses a report whose first line is not its
own header, and doesn't overwrite an existing file."""
import json
import sys
from pathlib import Path


def handbacks(transcript):
    found = []

    def walk(o):
        if isinstance(o, dict):
            if o.get("type") == "tool_use" and "andback" in o.get("name", ""):
                found.append(o["input"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    for line in Path(transcript).read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            walk(json.loads(line))
        except ValueError:
            pass
    return found


def main(argv):
    if len(argv) != 4:
        raise SystemExit(__doc__)
    out, transcript, prefix, needle = argv
    if Path(out).exists():
        raise SystemExit(f"refused: {out} exists; a stored report is never overwritten")
    found = handbacks(transcript)
    if not found:
        raise SystemExit("no hand-back in this transcript")
    text = max((v for v in found[-1].values() if isinstance(v, str)), key=len).strip()
    first = text.split("\n")[0]
    if not first.startswith(prefix) or needle not in first:
        raise SystemExit(f"refused, first line is: {first[:200]}")
    Path(out).write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} characters: {first}")


if __name__ == "__main__":
    main(sys.argv[1:])
