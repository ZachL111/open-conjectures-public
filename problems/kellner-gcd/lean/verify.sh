#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
export LEAN_PATH="$out${LEAN_PATH:+:$LEAN_PATH}"
set -- Kellner Seed Split CRT Num Periodic Scale ScaleSeed Growth Assemble Lift Transport Family KellnerWitness
for m do
  printf 'Checking %s\n' "$m"
  lean -DwarningAsError=true -o "$out/$m.olean" "$m.lean"
done
# Show both the mathematical statement and the logical dependencies.
lean -DwarningAsError=true Statements.lean
if [ "${REPLAY:-0}" = 1 ]; then
  for m do
    leanchecker -v "$m"
  done
fi
