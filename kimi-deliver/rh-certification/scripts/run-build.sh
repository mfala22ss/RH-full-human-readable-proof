#!/bin/bash
set -euo pipefail
ROOT_DIR="$(pwd)"
SRC_DIR="$ROOT_DIR/.scratch/rh-certification/source/grh-compact"
LOG_DIR="$ROOT_DIR/work/rh-certification"
BUILD_LOG="${BUILD_LOG:-build.log}"
TOOLCHAIN="$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin"
test -d "$SRC_DIR"
test -x "$TOOLCHAIN/lake"
test "$(git -C "$ROOT_DIR/.scratch/grh-lean" rev-parse HEAD)" = "72fead102f663d5c7a407964a13dc0cf9d977207"
test "$(sha256sum "$SRC_DIR/lake-manifest.json" | cut -d' ' -f1)" = "1390a02c1729c30db51ee0b19ea7199a129ed899ac571a48956da719573590ae"
export ELAN_HOME="$HOME/.elan"
export PATH="$TOOLCHAIN:/opt/lean/bin:/opt/math/bin:/usr/local/bin:/usr/bin:/bin"
unset LEAN_PATH LEAN_SRC_PATH ELAN_TOOLCHAIN
export LEAN_ABORT_ON_PANIC=0
cd "$SRC_DIR"
printf 'Workspace: %s\n' "$PWD" > "$LOG_DIR/$BUILD_LOG"
printf 'Source HEAD: ' >> "$LOG_DIR/$BUILD_LOG"
git -C .. rev-parse HEAD >> "$LOG_DIR/$BUILD_LOG"
printf 'Lake binary: ' >> "$LOG_DIR/$BUILD_LOG"
"$TOOLCHAIN/lake" --version >> "$LOG_DIR/$BUILD_LOG"
printf 'Command: lake build (source configuration unchanged)\n' >> "$LOG_DIR/$BUILD_LOG"
/usr/bin/time -v "$TOOLCHAIN/lake" build >> "$LOG_DIR/$BUILD_LOG" 2>&1
status=$?
printf '\nExit status: %s\n' "$status" >> "$LOG_DIR/$BUILD_LOG"
exit "$status"
