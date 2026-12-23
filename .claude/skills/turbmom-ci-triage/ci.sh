#!/usr/bin/env bash
# ci.sh            newest run on main and on this project's recent branches
# ci.sh RUN_ID     its jobs that are not green, and for each failed one the lines that say why
set -u
R=repos/gimbalzero/transition-research/actions
if [ $# -eq 0 ]; then
  echo "main:"; gh api "$R/runs?branch=main&per_page=3" --jq '.workflow_runs[]|[.id,.head_sha[0:7],.name,.status,.conclusion//"-"]|@tsv'
  echo "recent:"; gh api "$R/runs?per_page=12" --jq '.workflow_runs[]|[.id,.head_branch,.head_sha[0:7],.status,.conclusion//"-"]|@tsv'
  exit 0
fi
case "$1" in *[!0-9]*) echo "RUN_ID is a number"; exit 2;; esac
gh api "$R/runs/$1" --jq '[.head_branch,.head_sha[0:7],.status,.conclusion//"-"]|@tsv'
gh api "$R/runs/$1/jobs?per_page=100" --jq '.jobs[]|select(.conclusion!="success" and .conclusion!="skipped")|[.id,.status,.conclusion//"-",.name]|@tsv' |
while IFS=$'\t' read -r id status concl name; do
  echo "== $name: $status $concl"
  [ "$concl" = failure ] && gh api "$R/jobs/$id/logs" 2>/dev/null | sed 's/^[^ ]* //' | grep -E '^(FAILED|ERROR)|\[FAIL\]|\bDIFF\b|FAIL ' | sort -u | head -15
done
exit 0
