#!/usr/bin/env bash
# Offline source check and fresh replay. All paths must be absolute.
set -eu
if [ "$#" != 3 ]; then
    echo "Usage: $0 /path/to/.lake/packages /path/to/lean/bin /new/build-directory" >&2
    exit 2
fi
cd "$(dirname "$0")"
deps="$1"
bin="$2"
out="$3"
test -x "$bin/lean"
test -x "$bin/leanchecker"
test -f "$deps/mathlib/.lake/build/lib/lean/Mathlib/Analysis/SpecialFunctions/Integrals/Basic.olean"
rev=$(git -C "$deps/mathlib" rev-parse HEAD)
test "$rev" = 0df444a360eaa60ab8c11dca51a86af692955474
mkdir "$out"
export LEAN_NUM_THREADS=1
export PATH="$bin:$PATH"
export LEAN_PATH="$out"
for d in "$deps"/*/.lake/build/lib/lean; do LEAN_PATH="$LEAN_PATH:$d"; done
lean --version
echo "Mathlib $rev"
for name in Nodes Objective Parseval Spectral1131 Stationary NodeQ1131 MovingProd1131 Integral1131 Equation Edges Triple Hessian Energy Barycentric NodeMoments Expansions1131 Confluent1131 Second1131 PairInput Moment MomentLink GroundState LocalBound PairScalar PairScaling PairEndpoints PairSum PairComparison FrameExists Chamber ChamberCompact Critical Minimax SecondVariation FreeNodes Fejer Endpoint Functional Symmetry1131 Minimum1131 Erdos1131; do
    echo "Building $name"
    lean -j1 -DwarningAsError=true -o "$out/$name.olean" "$name.lean"
done
echo "Replaying the environment with the Lean kernel"
leanchecker --fresh --verbose Erdos1131
echo "Replay passed"
