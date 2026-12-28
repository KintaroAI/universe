#!/usr/bin/env bash
# Linux x86-64. Install only inside the user's cache. No shell profile edits.
set -euo pipefail
cd "$(dirname "$0")/.."
export ELAN_HOME="$HOME/.cache/universe/elan"
if [[ ! -x "$ELAN_HOME/bin/elan" ]]; then
    [[ $(uname -sm) == "Linux x86_64" ]] || {
        echo "Use an existing Elan installation on this platform." >&2
        exit 1
    }
    work=$(mktemp -d)
    trap 'rm -rf -- "$work"' EXIT
    archive="$work/elan.tar.gz"
    curl --retry 2 -fsSL \
        https://github.com/leanprover/elan/releases/download/v4.5.0/elan-x86_64-unknown-linux-gnu.tar.gz \
        -o "$archive"
    echo "797beeb1244d07a6887942f85b32b5c03339c5a69adbb24ffa6ca747eb6bd5e4  $archive" |
        sha256sum --check
    tar -xzf "$archive" -C "$work"
    "$work/elan-init" -y --no-modify-path --default-toolchain none
fi
"$ELAN_HOME/bin/elan" toolchain install "$(cat lean-toolchain)"
"$ELAN_HOME/bin/lean" --version
