#!/usr/bin/env bash
# Run the integer CPU controls without retaining compiled binaries.
set -euo pipefail
cd "$(dirname "$0")/.."
base=${RUNNER_TEMP:-${TMPDIR:-/tmp}}
if [[ -z ${RUNNER_TEMP:-} ]] && mountpoint -q /data && [[ -w /data/universe/experiments ]]; then
    base=/data/universe/experiments
fi
bin=$(mktemp -d "$base/universe-controls.XXXXXXXX")
trap 'rm -rf -- "$bin"' EXIT
for name in u001/test_network u001/test_fair u001/test_balanced u001/test_ordinary \
            u001/test_distinct u002/test_face u002/test_fast_face u005/test_flux \
            u005/test_parallel_probes u002/test_perimeter u002/test_fan; do
    echo "$name"
    "${CXX:-g++}" -std=c++17 -O2 -Wall -Wextra -Werror "experiments/$name.cpp" -o "$bin/check"
    "$bin/check"
done

echo "u001/strip_clock"
"${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
    experiments/u001/strip_clock.cpp -o "$bin/check"
"$bin/check" | grep -Fx '1023 words, 17918 tickets'

# Compare the two arrow diagnostics on one excluded validation history.
for name in arrow_paths arrow_wait; do
    echo "u005/$name"
    "${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
        "experiments/u005/$name.cpp" -o "$bin/check"
    OMP_NUM_THREADS=1 "$bin/check" 3050 3051 16 > "$bin/$name.csv"
done
grep -Fxq '3050,0,16384,17843,732,3894,36,74,16300,265673744' "$bin/arrow_paths.csv"
grep -Fxq '3050,0,65536,71189,2829,15541,155,322,65157,4245369922' "$bin/arrow_paths.csv"
grep -q '^3050,65536,71189,2829,15541,36,15,21\.3626122' "$bin/arrow_wait.csv"

echo "u002/holes"
"${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
    experiments/u002/holes.cpp -o "$bin/check"
OMP_NUM_THREADS=1 "$bin/check" 3110 3118 0 > "$bin/holes.txt"
python3 experiments/u002/check_holes.py "$bin/holes.txt" |
    grep -Fx 'states changes ambiguous losses new-only 44 34 6 2 1'

echo "u005/loop_read"
"${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
    experiments/u005/loop_read.cpp -o "$bin/check"
"$bin/check" 3172 3180 test | grep -Fx 'changes positive losses 518 5511 2'

echo "u005/loop_bit"
"${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
    experiments/u005/loop_bit.cpp -o "$bin/check"
OMP_NUM_THREADS=2 "$bin/check" 3252 3254 validate > "$bin/sign.csv"
grep -Fxq '3252,256,64,97,18291,954,5950,1,1,3,0,12,6,0,0,1,2' "$bin/sign.csv"

echo "u005/strip_relay"
"${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
    experiments/u005/strip_relay.cpp -o "$bin/check"
OMP_NUM_THREADS=2 "$bin/check" 3164 3166 > "$bin/relay.csv"
grep -Fxq '3165,2,16,16,0,312,4815,2256,10278,20,256,3' "$bin/relay.csv"

echo "u005/paired_returns"
"${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
    experiments/u005/paired_returns.cpp -o "$bin/check"
OMP_NUM_THREADS=2 "$bin/check" 3396 3400 validate > "$bin/pair.csv"
grep -q '^3398,16,65,1163,62,420,5,5,2,3,1,1,2,5,4,8150,435,2719,1,1,5,0,3498,7,0,2,2,' "$bin/pair.csv"

echo "u002/part_trials"
"${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
    experiments/u002/part_trials.cpp -o "$bin/check"
OMP_NUM_THREADS=2 "$bin/check" 3594 3596 validate > "$bin/parts.csv"
grep -Fxq '3594,16384,18161,889,5995,32763,6998,9382,9382,9363,15475,9719,15146,9247,14436' "$bin/parts.csv"

echo "u002/stretch_trials"
"${CXX:-g++}" -std=c++17 -O2 -fopenmp -Wall -Wextra -Werror \
    experiments/u002/stretch_trials.cpp -o "$bin/check"
OMP_NUM_THREADS=2 "$bin/check" 3662 3666 validate > "$bin/stretch.csv"
grep -Fxq '3662,65,86,11,18,4,1,2,752,50,2,0,1,1,0,1,1,1,0,1,1,0,0,1,1,0,0,1,4572,207,1437,3,763,0,0,0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,1,4640,241,1516' "$bin/stretch.csv"

# Independent staggered bond dynamics against the compiled local field update.
echo "u004/waves"
"${CXX:-g++}" -x c++ -std=c++17 -O2 -ffp-contract=off -fopenmp -Wall -Wextra -Werror \
    experiments/u004/waves.cu -o "$bin/waves"
OMP_NUM_THREADS=2 python3 experiments/u004/check_waves.py "$bin/waves" |
    grep -F 'direct comparisons 39312'
