#!/usr/bin/env bash
# Two GPU cohorts plus independent CPU and full contact checks.
set -euo pipefail
src=$(dirname "$0")
out=$1
bin=$(mktemp -d)
mkdir -p "$out"
python3 "$src/check_contact.py" | tee "$out/enumeration.txt"
nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
    "$src/contact.cu" -o "$bin/contact"
mkdir "$bin/cpu"
OMP_NUM_THREADS=4 "$bin/contact" 3000 3002 1 "$bin/cpu" cpu
cards=(3090 4090)
for card in "${cards[@]}"; do
    gpu[$card]=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
        awk -F, -v card="$card" '$2 ~ card {print $1}')
    test -n "${gpu[$card]}"
    mkdir "$bin/$card"
    CUDA_VISIBLE_DEVICES="${gpu[$card]}" OMP_NUM_THREADS=4 \
        "$bin/contact" 3000 3002 1 "$bin/$card"
    diff -qr "$bin/cpu" "$bin/$card"
done
export OMP_NUM_THREADS=11
for cohort in development confirmation; do
    first=0
    if [[ "$cohort" = confirmation ]]; then first=128; fi
    dir="$out/$cohort"
    mkdir "$dir"
    for part in 0 1; do
        card=${cards[$part]}
        CUDA_VISIBLE_DEVICES="${gpu[$card]}" "$bin/contact" "$((first+part))" \
            "$((first+128))" 2 "$dir" >"$dir/$card.log" 2>"$dir/$card.err" &
        workers[$part]=$!
    done
    wait "${workers[0]}"
    wait "${workers[1]}"
    python3 "$src/analyze_contact.py" "$dir" "$first"
done
