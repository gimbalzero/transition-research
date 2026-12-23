"""Store the last hand-back of a subagent, word for word.

    python store_report.py OUT.md SUBAGENT.jsonl "JUDGE REPORT" "the item, as after item= in its first line"

It takes only what the subagent handed back, never text it merely read, refuses a report whose first line is not its
own header, and doesn't overwrite an existing file."""
import json
import re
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
    if len(prefix) < 5 or len(needle) < 3:
        raise SystemExit("refused: give the full header word and the item as the judge wrote it")
    if not Path(transcript).is_file() or not Path(out).parent.is_dir():
        raise SystemExit("refused: no such transcript, or no such folder for the report")
    if Path(out).exists():
        raise SystemExit(f"refused: {out} exists; a stored report is never overwritten")
    found = handbacks(transcript)
    if not found:
        raise SystemExit("no hand-back in this transcript")
    text = max((v for v in found[-1].values() if isinstance(v, str)), key=len).strip()
    first = text.split("\n")[0]
    whole = re.search(r"item=\s*" + re.escape(needle) + r"(\s{2,}|\s+commit=|\s*$)", first)
    if not first.startswith(prefix + " ") or not whole:
        raise SystemExit(f"refused, first line is: {first[:200]}")
    Path(out).write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} characters: {first}")


if __name__ == "__main__":
    main(sys.argv[1:])
