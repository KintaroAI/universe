#!/usr/bin/env bash
# Two device workers claim independent trial IDs. Never overwrite a trial.
set -euo pipefail
exe=$1
out=$2
first=$3
[[ "$first" = 512 || "$first" = 544 ]]
mkdir "$out"

function walk_cohort() {
    local card=$1 id dir
    export CUDA_VISIBLE_DEVICES
    CUDA_VISIBLE_DEVICES=$(nvidia-smi --query-gpu=uuid,name --format=csv,noheader |
        awk -F, -v card="$card" '$2 ~ card {print $1}')
    test -n "$CUDA_VISIBLE_DEVICES"
    for ((id=first; id<first+32; ++id)); do
        dir="$out/$id"
        if mkdir "$dir" 2>/dev/null; then
            echo "$card" >"$dir/device.txt"
            "$exe" graphs "$id" "$((id+1))" 1 "$dir/balls.csv" \
                >"$dir/walks.csv" 2>"$dir/run.log"
            touch "$dir/done"
            echo "$card $id"
        fi
    done
}
walk_cohort 3090 &
a=$!
walk_cohort 4090 &
b=$!
wait "$a"
wait "$b"
for ((id=first; id<first+32; ++id)); do test -e "$out/$id/done"; done
