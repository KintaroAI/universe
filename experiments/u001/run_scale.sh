#!/usr/bin/env bash
# Pass a new output directory. Requires CUDA, both cards and host compiler g++-12.
set -euo pipefail
src=$(dirname "$0")
out=$1
bin=$(mktemp -d)
for name in test_measure scale; do
    nvcc -std=c++17 -O3 -arch=sm_86 -ccbin g++-12 -Xcompiler=-fopenmp,-Wall,-Wextra \
        "$src/$name.cu" -o "$bin/$name"
done
mkdir "$bin/cpu"
OMP_NUM_THREADS=4 "$bin/scale" 3072 3073 1 16 "$bin/cpu" cpu
for card in 3090 4090; do
    gpu[$card]=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
        awk -F, -v card="$card" '$2 ~ card {print $1}')
    export CUDA_VISIBLE_DEVICES="${gpu[$card]}"
    test -n "$CUDA_VISIBLE_DEVICES"
    "$bin/test_measure"
    mkdir "$bin/$card"
    OMP_NUM_THREADS=4 "$bin/scale" 3072 3073 1 16 "$bin/$card"
    diff -qr "$bin/cpu" "$bin/$card"
done
export OMP_NUM_THREADS=10
cards=(3090 4090)
for cohort in development confirmation; do
    first=128
    if [[ "$cohort" = confirmation ]]; then first=160; fi
    dir="$out/$cohort"
    mkdir -p "$dir"
    for part in 0 1; do
        card=${cards[$part]}
        CUDA_VISIBLE_DEVICES="${gpu[$card]}" "$bin/scale" "$((first+part))" \
            "$((first+32))" 2 20 "$dir" >"$dir/$card.log" &
        workers[$part]=$!
    done
    wait "${workers[0]}"
    wait "${workers[1]}"
    python3 "$src/analyze_scale.py" "$dir" "$first"
done
