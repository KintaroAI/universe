#!/usr/bin/env bash
# Each preparation is shared across four future probabilities.
set -euo pipefail
src=$(dirname "$0")
out=$1
bin=$(mktemp -d)
mkdir -p "$out"
g++-12 -std=c++17 -O2 -Wall -Wextra "$src/check_rate.cpp" -o "$bin/check_rate"
python3 "$src/check_rate.py" "$bin/check_rate" | tee "$out/enumeration.txt"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
    "$src/switch.cu" -o "$bin/change"
mkdir "$bin/cpu"
OMP_NUM_THREADS=4 "$bin/change" 3000 3002 1 "$bin/cpu" cpu
cards=(3090 4090)
for card in "${cards[@]}"; do
    gpu[$card]=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
        awk -F, -v card="$card" '$2 ~ card {print $1}')
    test -n "${gpu[$card]}"
    mkdir "$bin/$card"
    CUDA_VISIBLE_DEVICES="${gpu[$card]}" OMP_NUM_THREADS=4 \
        "$bin/change" 3000 3002 1 "$bin/$card" gpu
    diff -qr "$bin/cpu" "$bin/$card"
done
export OMP_NUM_THREADS=9
for cohort in development confirmation; do
    first=0
    if [[ "$cohort" = confirmation ]]; then first=128; fi
    dir="$out/$cohort"
    mkdir "$dir"
    for part in 0 1; do
        card=${cards[$part]}
        CUDA_VISIBLE_DEVICES="${gpu[$card]}" "$bin/change" "$((first+part))" \
            "$((first+128))" 2 "$dir" gpu >"$dir/$card.log" 2>"$dir/$card.err" &
        workers[$part]=$!
    done
    wait "${workers[0]}"
    wait "${workers[1]}"
    python3 "$src/analyze_switch.py" "$dir" "$first"
done
