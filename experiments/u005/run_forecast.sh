#!/usr/bin/env bash
# Both observation protocols use the same graph histories.
set -euo pipefail
src=$(dirname "$0")
out=$1
bin=$(mktemp -d)
mkdir -p "$out"
g++-12 -std=c++17 -O2 -Wall -Wextra "$src/check_rate.cpp" -o "$bin/check_rate"
python3 "$src/check_rate.py" "$bin/check_rate" | tee "$out/enumeration.txt"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
    "$src/forecast.cu" -o "$bin/forecast"
mkdir "$bin/cpu"
OMP_NUM_THREADS=4 "$bin/forecast" 3000 3002 1 "$bin/cpu" cpu 3
cards=(3090 4090)
for card in "${cards[@]}"; do
    gpu[$card]=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
        awk -F, -v card="$card" '$2 ~ card {print $1}')
    test -n "${gpu[$card]}"
    mkdir "$bin/$card"
    CUDA_VISIBLE_DEVICES="${gpu[$card]}" OMP_NUM_THREADS=4 \
        "$bin/forecast" 3000 3002 1 "$bin/$card" gpu 3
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
        CUDA_VISIBLE_DEVICES="${gpu[$card]}" "$bin/forecast" "$((first+part))" \
            "$((first+128))" 2 "$dir" gpu 3 >"$dir/$card.log" 2>"$dir/$card.err" &
        workers[$part]=$!
    done
    wait "${workers[0]}"
    wait "${workers[1]}"
    python3 "$src/analyze_forecast.py" "$dir" "$first"
done
