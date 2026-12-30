# bash make_one.sh WORK : 60 pieces of 100 draws, four at a time; a finished piece is skipped (resumes by itself)
P=$(cd "$(dirname "$0")" && pwd); cd "$1" || exit 1; export PYTHONPATH=$P/../split_22:$P OMP_NUM_THREADS=1
seq 0 59 | xargs -P 4 -I{} sh -c '[ -e O{}.npz ] || { python "$0/one_path.py" 72 .5 $((200000 + {} * 100)) 100 tO{}.npz && mv tO{}.npz O{}.npz; }' "$P"
seq 0 7 | xargs -P 4 -I{} sh -c '[ -e G{}.npz ] || { python "$0/legs_one.py" 72 .5 $((200000 + {} * 750)) 750 tG{}.npz && mv tG{}.npz G{}.npz; }' "$P"
seq 0 3 | xargs -P 4 -I{} sh -c '[ -e B{}.npz ] || python "$0/taylor.py" 72 .5 $((60100 + {} * 1000)) 100 B{}.npz; [ -e C{}.npz ] || python "$0/taylor.py" 96 .5 $((60100 + {} * 1000)) 40 C{}.npz' "$P"
