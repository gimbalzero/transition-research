#!/usr/bin/env bash
# ship.sh BRANCH "subject" [--final|--look]   run from the checkout to push. Stages everything, checks, commits, pushes HEAD to BRANCH.
# --look stops after staging, listing and checking. Without --final the title gets [skip ci].
# The session link for the trailer comes from TURBMOM_SESSION_URL (left out if unset).
set -u
[ $# -ge 2 ] || { echo "usage: ship.sh BRANCH \"subject\" [--final|--look]"; exit 2; }
branch=$1; subject=$2; mode=${3:-}
case "$mode" in ""|--final|--look) ;; *) echo "unknown option $mode"; exit 2;; esac
[[ "$branch" =~ ^claude/[A-Za-z0-9][A-Za-z0-9._/-]*$ ]] || { echo "refused: only claude/... branches; main is pushed by the coordinator by hand"; exit 2; }
top=$(git rev-parse --show-toplevel) || exit 2
cd "$top" || exit 2
if [ -n "$(git diff --name-only --diff-filter=U)" ]; then echo "refused: unmerged files"; exit 1; fi
py=${TURBMOM_PYTHON:-python3}
git add -A || exit 1
git status --short | head -40
n=$(git status --short | wc -l); [ "$n" -le 40 ] || echo "... and $((n - 40)) more: git status --short"
if git diff --cached -U0 | grep -qE '^\+(<{7}|>{7})( |$)'; then
  echo "NOT PUSHED: conflict markers left in:"; git diff --cached --name-only -G'^(<{7}|>{7})( |$)'; exit 1
fi
out=$(mktemp)
if ! OMP_NUM_THREADS=1 "$py" tools/check_repo.py >"$out" 2>&1 </dev/null; then
  echo "NOT PUSHED: check_repo fails (files stay staged)"; grep -v '^\[ok\]' "$out" | head -20; rm -f "$out"; exit 1
fi
rm -f "$out"
[ "$mode" != --look ] || { echo "checked and staged, nothing committed"; exit 0; }
[ "$mode" = --final ] || subject="$subject [skip ci]"
trailer="Co-Authored-By: Claude Code <noreply@anthropic.com>"
[ -z "${TURBMOM_SESSION_URL:-}" ] || trailer="$trailer
Claude-Session: $TURBMOM_SESSION_URL"
if git diff --cached --quiet && [ ! -e "$(git rev-parse --git-path MERGE_HEAD)" ]; then
  if [ "$mode" = --final ] && git log -1 --format=%B | grep -qF '[skip ci]'; then
    echo "NOT PUSHED: nothing new, and the last commit says [skip ci], so no CI run would start. See SKILL.md, \"The last push\"."; exit 1
  fi
  echo "nothing to commit"
else
  git commit -q -m "$subject" -m "$trailer" || exit 1
fi
err=$(mktemp)
for wait in 0 5 15 45; do
  sleep $wait
  if git push -q origin "HEAD:refs/heads/$branch" 2>"$err"; then rm -f "$err"; git log -1 --oneline | cat; exit 0; fi
  # a refusal is an answer: only network trouble is tried again
  if grep -qiE 'rejected|denied|forbidden|403|protected' "$err"; then break; fi
done
echo "NOT PUSHED: git push failed (committed locally)"; head -8 "$err"; rm -f "$err"; exit 1
