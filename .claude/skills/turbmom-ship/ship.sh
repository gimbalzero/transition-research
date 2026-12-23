#!/usr/bin/env bash
# ship.sh BRANCH "subject" [--final]   run from the checkout to push. Stages everything, checks, commits, pushes HEAD to BRANCH.
# Without --final the title gets [skip ci]. The session link for the trailer comes from TURBMOM_SESSION_URL (left out if unset).
set -u
[ $# -ge 2 ] || { echo "usage: ship.sh BRANCH \"subject\" [--final]"; exit 2; }
branch=$1; subject=$2; final=${3:-}
[ -z "$final" ] || [ "$final" = --final ] || { echo "unknown option $final"; exit 2; }
case "$branch" in main|master) echo "refused: main is pushed by the coordinator by hand"; exit 2;; esac
top=$(git rev-parse --show-toplevel) || exit 2
cd "$top" || exit 2
if [ -n "$(git diff --name-only --diff-filter=U)" ]; then echo "refused: unmerged files"; exit 1; fi
py=${TURBMOM_PYTHON:-python3}
git add -A && git status --short | head -40
out=$(mktemp)
if ! OMP_NUM_THREADS=1 "$py" tools/check_repo.py >"$out" 2>&1 </dev/null; then
  echo "NOT PUSHED: check_repo fails"; grep -v '^\[ok\]' "$out" | head -20; rm -f "$out"; exit 1
fi
rm -f "$out"
[ "$final" = --final ] || subject="$subject [skip ci]"
trailer="Co-Authored-By: Claude Code <noreply@anthropic.com>"
[ -z "${TURBMOM_SESSION_URL:-}" ] || trailer="$trailer
Claude-Session: $TURBMOM_SESSION_URL"
if git diff --cached --quiet && [ ! -e "$(git rev-parse --git-path MERGE_HEAD)" ]; then echo "nothing to commit"; else
  git commit -q -m "$subject" -m "$trailer" || exit 1
fi
for wait in 0 5 15 45; do sleep $wait; git push -q origin "HEAD:$branch" && { git log -1 --oneline | cat; exit 0; }; done
echo "NOT PUSHED: git push failed (committed locally)"; exit 1
