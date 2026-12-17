#!/usr/bin/env bash
set -euo pipefail
ROOT=$(pwd -P)
D="$ROOT/reproductions/covolume-height-paper"
SRC=${GRH_COMPACT:-$ROOT/.scratch/rh-certification/source/grh-compact}
EXPECTED=72fead102f663d5c7a407964a13dc0cf9d977207
[[ "$(git -C "$SRC" rev-parse HEAD)" == "$EXPECTED" ]] || { echo 'Wrong source revision' >&2; exit 1; }
export ELAN_HOME=${ELAN_HOME:-$HOME/.elan}
export PATH="$ELAN_HOME/toolchains/leanprover--lean4---v4.35.0/bin:/opt/lean/bin:/opt/math/bin:/usr/local/bin:/usr/bin:/bin"
LP=$(cd "$SRC" && lake env printenv LEAN_PATH)
rm -rf "$D/lean/.build"
mkdir -p "$D/lean/.build/Paper/Sections" "$D/logs"
cd "$D/lean"
export LEAN_PATH="$LP"
for n in 01 02 03; do
  lean -o ".build/Paper/Sections/Section$n.olean" "Paper/Sections/Section$n.lean" > "$D/logs/Section$n-lean.log" 2>&1
  printf 'section %s: exit 0\n' "$n"
done
export LEAN_PATH="$D/lean/.build:$LP"
lean Paper/Audit.lean > "$D/logs/lean-audit.txt" 2>&1
lean --version
