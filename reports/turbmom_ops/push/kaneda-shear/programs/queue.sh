#!/usr/bin/env bash
# Runs the lines of a job file ("name  args of settle without the output") through tools/run_resumable.sh, at most 4 at once. Call again after a restart: finished runs are skipped, broken ones go on from their saved state.
# usage: queue.sh repo settle_binary jobs outdir
cd "$1" || exit 1; b=$2; jobs=$3; o=$4; mkdir -p "$o"
while :; do left=0; live=0
  while read -r name S f nu K dt J T net way every start; do [ -z "$name" ] && continue
    st=$( [ -f "$o/$name.log" ] && grep -q '^DONE exit' "$o/$name.log" && echo done ); [ "$st" = done ] && continue
    left=$((left+1)); if [ -f "$o/$name.pid" ] && kill -0 "$(cat "$o/$name.pid")" 2>/dev/null; then live=$((live+1)); continue; fi
    [ $((live+$(pgrep -xc settle4 || true))) -ge 4 ] && continue
    tools/run_resumable.sh "$o/$name" "$o/$name.log" "$o/$name.bin.ck" -- "$b" $S $f $nu $K $dt $J $T $net $way $every "$o/$name.bin" ${start:-.02}; live=$((live+1)); done < "$jobs"
  [ $left = 0 ] && break; sleep 15; done; echo ALL DONE
