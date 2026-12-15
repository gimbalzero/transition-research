#!/usr/bin/env bash
# Idempotent launcher for long runs that checkpoint (owner decision 2026-12-15: runs resume from their own checkpoint).
#
#   tools/run_resumable.sh NAME LOG CKPT_GLOB -- command args...
#
# Call it as often as you like (after a container restart, from a watch loop, from a scheduled check-in):
#   - the run is alive (pid file NAME.pid, process running)  -> prints "alive", does nothing;
#   - the log holds "DONE exit <code>" (written when the command ends by itself, success or error)
#                                                           -> prints "finished exit <code>", does nothing
#                                                              (an error is not retried: read the log);
#   - a checkpoint matching CKPT_GLOB exists                -> relaunches with CKPT=1 RESUME=1, appending to LOG
#                                                              (the solver prints its own "resumed from ..." line);
#   - otherwise                                             -> fresh start with CKPT=1, LOG truncated, first line =
#                                                              provenance (commit SHA, command, env).
# Every (re)launch appends a "# launch" line with time, SHA and mode to LOG.runs (kept next to the log).
# The command runs under setsid/nohup, so it survives the calling shell; a container restart still kills it, which is
# what the next call repairs.  Threads are pinned to 1 (project rule).  Exit status: 0 always; read the printed word.
set -u
[ "$#" -ge 5 ] || { echo "usage: $0 NAME LOG CKPT_GLOB -- command args..." >&2; exit 2; }
NAME=$1; LOG=$2; shift 2; CKS=()   # CKPT_GLOB may arrive quoted (one word) or already expanded by the shell (many)
while [ "$#" -gt 0 ] && [ "$1" != "--" ]; do CKS+=("$1"); shift; done
[ "$#" -ge 2 ] && [ "${#CKS[@]}" -ge 1 ] || { echo "usage: $0 NAME LOG CKPT_GLOB -- command args..." >&2; exit 2; }
shift
PID="$NAME.pid"; RUNS="$LOG.runs"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CKPT=1
SHA=$(git rev-parse --short HEAD 2>/dev/null || echo unknown)
alive() { local st; st=$(ps -o stat= -p "$1" 2>/dev/null | tr -d ' '); [ -n "$st" ] && [ "${st#Z}" = "$st" ]; }   # zombies count as dead
if [ -f "$PID" ] && alive "$(cat "$PID")"; then echo "alive"; exit 0; fi
if [ -f "$LOG" ] && grep -q '^DONE exit' "$LOG"; then echo "finished $(grep '^DONE exit' "$LOG" | tail -1 | cut -c6-)"; exit 0; fi
HAVE=0; for c in "${CKS[@]}"; do compgen -G "$c" >/dev/null && HAVE=1; done
if [ "$HAVE" = 1 ]; then
  MODE=resume; export RESUME=1
else
  MODE=fresh; unset RESUME
  ENVS=$(env | grep -E '^(N|NT|NPSI|NR|AAM|SHEAR|SHEARW|G7FORM|LFORM|ALT|TMAX|NSTEP|NWORK|STATE|N0|XMIN|XMAX|OUT|MEMFORM|TMAX5|NSTEP5|LIFTUP|WEIGHT|NTAU|TAU_LO|ANGLES|CKPTDIR|GAM|OMP_NUM_THREADS)=' | sort | tr '\n' ' ')
  echo "commit $SHA; cmd: $*; env: $ENVS" > "$LOG"
fi
echo "# launch $(date -u +%FT%TZ) commit $SHA mode $MODE: $*" >> "$RUNS"
setsid nohup bash -c '"$@"; echo "DONE exit $?"' run "$@" >> "$LOG" 2>&1 < /dev/null &
echo $! > "$PID"
echo "$MODE (pid $!)"
