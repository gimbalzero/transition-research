cd "$(dirname "$0")"
( python a4_round_plane.py random 300 > a4_random.log 2>&1 ) &
( for s in 1 2 3; do python a4_round_plane.py min xi 1 $s; done > a4_min_xi_m1.log 2>&1 ) &
( for s in 1 2 3; do python a4_round_plane.py min f 1 $s; done > a4_min_f_m1.log 2>&1 ) &
( for s in 1 2; do python a4_round_plane.py min xi 2 $s; python a4_round_plane.py min f 2 $s; done > a4_min_m2.log 2>&1 ) &
wait
