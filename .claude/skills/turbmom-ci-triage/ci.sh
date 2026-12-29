#!/usr/bin/env bash
# ci.sh            newest runs on main, everything still running, the open nightly issue, recent runs
# ci.sh RUN_ID     its jobs that are not green, and for each failed one the lines that say why
set -u
R=repos/gimbalzero/transition-research
row='[.id,.head_branch,.head_sha[0:7],.status,.conclusion//"-"]|@tsv'
if [ $# -eq 0 ]; then
  echo "main:"; gh api "$R/actions/runs?branch=main&per_page=3" --jq ".workflow_runs[]|$row" || exit 1
  echo "running or queued (a push to that branch cancels it, except on main):"
  for s in in_progress queued; do gh api "$R/actions/runs?status=$s&per_page=50" --jq ".workflow_runs[]|$row"; done
  echo "open nightly issue:"; gh api "$R/issues?labels=ci-nightly&state=open" --jq '.[]|[.number,.updated_at,.title]|@tsv'
  echo "recent:"; gh api "$R/actions/runs?per_page=12" --jq ".workflow_runs[]|$row"
  exit 0
fi
case "$1" in *[!0-9]*) echo "RUN_ID is a number"; exit 2;; esac
gh api "$R/actions/runs/$1" --jq "$row" 2>/dev/null | grep -P '^\d+\t' || { echo "no such run: $1"; exit 1; }
gh api "$R/actions/runs/$1/jobs?per_page=100" --jq '.jobs[]|select(.conclusion!="success" and .conclusion!="skipped")|[.id,.status,.conclusion//"-",.name]|@tsv' |
while IFS=$'\t' read -r id status concl name; do
  echo "== $name (job $id): $status $concl"
  [ "$concl" = failure ] || continue
  # DIFF lines with the first changed lines under them, the processor, failing tests with their assertion
  gh api "$R/actions/jobs/$id/logs" 2>/dev/null | sed 's/^[^ ]* //' | cut -c1-220 |
    awk '/^ENV|[Mm]odel name/ && !e++ {print; next}
         /^(FAILED|ERROR)|\[FAIL\]|^E  /  {print; next}
         /^ *DIFF |^ *FAIL /             {print; n=12; next}
         n>0 && /^ *[-+]/                {print; n--; next}' | awk '!s[$0]++' | head -40
done
gh api "$R/actions/runs/$1/artifacts" --jq '.artifacts[]|select(.name|startswith("replay-diffs"))|"fresh output: gh api '"$R"'/actions/artifacts/\(.id)/zip > \(.name).zip"'
exit 0
