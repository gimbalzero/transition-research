#!/usr/bin/env bash
# save.sh DIR : restarts a chain that died, packs finished windows unopened, writes status.md, pushes. Prints counts only.
set -u
cd "$(dirname "$0")"; d=$1; ./launch.sh "$d" | grep -v alive
line=""; for s in A C B; do [ -d "$d/$s" ] && ls "$d/$s" | grep -q '^w_.*[0-9]\.npz$' && line="$line $s: $(python pack.py "$d/$s" "set$s.npz");"; done
bad=$(cat "$d"/chain?.log | grep -c "finite False"); cat > status.md <<S
# Status: memory under shear (Clothilde)
- **How far** ($(date -u +%H:%M) UTC):$line of A 60, C 40. **Set B stopped, trios void** (plan, amendment 1). Sets unread (\`set?.npz\` are safety copies).
- **Expected end:** set A about 16:15, C about 18:30 UTC on 26 December, result on single swirls late in the evening.
- **Odd:** windows with values that aren't finite: $bad. No averaged memory has been read.
S
TURBMOM_PYTHON=$(which python) TURBMOM_SESSION_URL=https://claude.ai/code/session_017M8mhupBst75iSqbrmfrLS ../../../../.claude/skills/turbmom-ship/ship.sh claude/push-memory-sheared "Memory under shear: safety copy, unopened" 2>&1 | tail -1
echo "$line bad $bad"
