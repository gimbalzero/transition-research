cd "$(dirname "$0")"; until ! pgrep -f "[q]ueue.sh" >/dev/null; do sleep 3; done
for a in 11 ages 12; do python -u cuts2.py $a > logs/cuts_$a.log 2>&1; echo "exit $?" >> logs/cuts_$a.log; done
