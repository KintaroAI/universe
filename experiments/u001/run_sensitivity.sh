#!/usr/bin/env bash
# Run one cohort using the executable built from scale.cu.
set -euo pipefail
exe=$1
out=$2
first=$3
test "$first" = 192 || test "$first" = 224
export OMP_NUM_THREADS=10
cards=(3090 4090)
for card in "${cards[@]}"; do
    gpu[$card]=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
        awk -F, -v card="$card" '$2 ~ card {print $1}')
    test -n "${gpu[$card]}"
done
for arm in control parent periodic inheritance; do
    args=()
    if [[ "$arm" != control ]]; then args=("$arm"); fi
    dir="$out/$arm"
    mkdir -p "$dir"
    for part in 0 1; do
        card=${cards[$part]}
        CUDA_VISIBLE_DEVICES="${gpu[$card]}" "$exe" "$((first+part))" \
            "$((first+32))" 2 20 "$dir" "${args[@]}" >"$dir/$card.log" &
        workers[$part]=$!
    done
    wait "${workers[0]}"
    wait "${workers[1]}"
    echo "Completed $arm"
done
