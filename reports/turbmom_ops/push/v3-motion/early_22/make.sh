# Makes the drawn files and the logs again.   bash make.sh WORK    (WORK: any empty directory; about 10 minutes on 4 cores)
P=$(cd "$(dirname "$0")" && pwd); cd "$1" || exit 1; export PYTHONPATH=$P/../split_22:$P OMP_NUM_THREADS=1
cp "$P/../split_22/exam_start.py" .; g++ -O3 -std=c++17 -march=native -fopenmp "$P/pieces.cpp" -o pieces; g++ -O3 -march=native -fopenmp "$P/../split_22/round_dump.cpp" -o round_dump
for i in 1 2 3 4; do python "$P/taylor.py" 96 .5 6${i}000 8 e$i.npz & done; wait
for i in 1 2 3 4; do python "$P/taylor.py" 96 .5 6${i}100 40 f$i.npz & done; wait
for i in 1 2 3 4; do python "$P/together.py" 96 .5 7${i}000 24 T$i.npz & done; wait
OMP_NUM_THREADS=4 python "$P/early.py" "$PWD" e?.npz f?.npz + T?.npz > early.log
OMP_NUM_THREADS=2 python "$P/legs.py" "$PWD" 96 .5 80001 30 > legs.log
