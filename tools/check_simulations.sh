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
for name in u001/test_network u001/test_fair u001/test_balanced u001/test_ordinary u005/test_flux; do
    echo "$name"
    "${CXX:-g++}" -std=c++17 -O2 -Wall -Wextra -Werror "experiments/$name.cpp" -o "$bin/check"
    "$bin/check"
done
