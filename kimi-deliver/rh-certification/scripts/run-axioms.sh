#!/bin/bash
set -euo pipefail
ROOT_DIR="$(pwd)"
SRC_DIR="$ROOT_DIR/.scratch/rh-certification/source/grh-compact"
TOOLCHAIN="$HOME/.elan/toolchains/leanprover--lean4---v4.35.0/bin"
LOG_DIR="$ROOT_DIR/work/rh-certification"
test -d "$SRC_DIR"
test -f "$SRC_DIR/.lake/build/lib/lean/Main.olean"
test -f "$SRC_DIR/.lake/build/lib/lean/New/Main.olean"
test -x "$TOOLCHAIN/lake"
export ELAN_HOME="$HOME/.elan"
export PATH="$TOOLCHAIN:/opt/lean/bin:/opt/math/bin:/usr/local/bin:/usr/bin:/bin"
export LEAN_ABORT_ON_PANIC=0
export TMPDIR="$ROOT_DIR/.scratch/rh-certification/tmp"
mkdir -p "$TMPDIR" "$LOG_DIR"
unset LEAN_PATH LEAN_SRC_PATH ELAN_TOOLCHAIN
cd "$SRC_DIR"
"$TOOLCHAIN/lake" env lean "$ROOT_DIR/work/rh-certification/AuxiliaryAxioms.lean" > "$LOG_DIR/global-axioms.log" 2>&1
