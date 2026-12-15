#!/usr/bin/env bash
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
cd "$ROOT"
export LEAN_PATH="$ROOT/work/phase2/w2/build:$ROOT/work/phase2/w2/platform-imports:$ROOT/drafts:$ROOT/prove2me_workspace:${LEAN_PATH:-}"
mkdir -p work/phase2/w2/build/Definitions
status=0
{
  printf 'Command root: %s\n' "$ROOT"
  printf 'Default Lean: '
  lean --version
  printf 'Lake: '
  lake --version
  printf 'Local GRH port: Lean 4.33.1, Mathlib 0df444a360eaa60ab8c11dca51a86af692955474\n'
  printf 'Compact source (not replayed): Lean 4.35.0, Mathlib 56a005855ea17e0b0958f73ec801ae140b0a1679\n'
} > drafts/logs/environment.log 2>&1
for name in GRHLeanT000 GRHLeanT001 GRHLeanT003 GRHLeanT004 GRHLeanT005 GRHLeanT006 GRHLeanT007; do
  src="work/phase2/w2/platform-imports/Def_${name}.lean"
  out="work/phase2/w2/build/Definitions/Def_${name}.olean"
  log="drafts/logs/preamble-${name}.log"
  printf 'RUN lake env lean -o %s %s\n' "$out" "$src" > "$log"
  start=$(date +%s)
  if timeout 300 lake env lean -DautoImplicit=false -o "$out" "$src" >> "$log" 2>&1; then
    code=0
  else
    code=$?
  fi
  printf 'EXIT %s; elapsed %ss\n' "$code" "$(( $(date +%s) - start ))" >> "$log"
  if [ "$code" -ne 0 ]; then status=1; break; fi
done
if [ "$status" -eq 0 ]; then
  for name in re_logDerivMean_one primeError_eq_sum Data.remainder_eq; do
    src="drafts/${name}.lean"
    out="work/phase2/w2/build/${name}.olean"
    log="drafts/logs/${name}.log"
    printf 'RUN lake env lean -o %s %s\n' "$out" "$src" > "$log"
    start=$(date +%s)
    if timeout 300 lake env lean -DautoImplicit=false -o "$out" "$src" >> "$log" 2>&1; then
      code=0
    else
      code=$?
    fi
    printf 'EXIT %s; elapsed %ss\n' "$code" "$(( $(date +%s) - start ))" >> "$log"
    if [ "$code" -ne 0 ]; then status=1; fi
  done
fi
printf 'OVERALL EXIT %s\n' "$status"
exit "$status"
