#!/usr/bin/env bash
# Use an empty cohort directory. Each process claims whole IDs, including all arms.
set -euo pipefail
exe=$1 out=$2 first=$3 count=$4 power=$5
[[ "$out" != /data/* ]] || mountpoint -q /data
mkdir "$out"
function run_device() {
    local card=$1
    export CUDA_VISIBLE_DEVICES
    CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
        awk -F, -v card="$card" '$2 ~ card {print $1}')
    test -n "$CUDA_VISIBLE_DEVICES"
    OMP_NUM_THREADS=${OMP_NUM_THREADS:-10} "$exe" "$first" "$((first+count))" "$power" \
        "$out" gpu >"$out/$card.log"
}
run_device 3090 &
a=$!
run_device 4090 &
b=$!
wait "$a"
wait "$b"
for ((i=first; i<first+count; ++i)); do test -d "$out/$i/done"; done
for card in 3090 4090; do
    awk 'NR==1 {name=$0} END {print name, NR-1, "IDs"}' "$out/$card.log"
done
diff <(seq "$first" "$((first+count-1))") \
    <(awk 'FNR>1 {print $1}' "$out"/{3090,4090}.log | sort -n)
