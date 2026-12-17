#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export LEAN_PATH="$tmp:$LEAN_PATH"
for m in Denominator Reciprocal Endpoint Sharp; do
    lean -DwarningAsError=true -o "$tmp/$m.olean" "$m.lean"
    if test "${REPLAY:-0}" = 1; then leanchecker -v "$m" >&2; fi
done
