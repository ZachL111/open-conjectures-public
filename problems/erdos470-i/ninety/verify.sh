#!/bin/sh
set -eu
cd "$(dirname "$0")"
src=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-6}
compiler=${CXX:-g++}
"$compiler" -std=c++17 -O3 -mavx512f -ffp-contract=off pairs.cpp -lgmpxx -lgmp -o "$tmp/pairs"
"$compiler" -std=c++17 -O3 -fopenmp progression.cpp -lgmpxx -lgmp -o "$tmp/resolve"
python3 -IB positive.py > "$tmp/controls"
diff -u positive.txt "$tmp/controls"
cp roots.txt "$tmp/"
cd "$tmp"
./pairs 11 90 >counter
mkdir a b c
sed -n '1,84000p' boxes11 >a/boxes11
sed -n '84001,390000p' boxes11 >b/boxes11
sed -n '390001,$p' boxes11 >c/boxes11
for dir in a b c
do
    (
        cd "$dir"
        cp "$src/cert.txt" "$src/moduli.txt" .
        ../resolve 11 90 >res
        test ! -s rest11
    )
done
{
    cat controls counter
    for dir in a b c
    do
        echo "Group $dir"
        grep -v '^divisibility ' "$dir/res"
        awk '/^divisibility /' "$dir/res" | LC_ALL=C sort
    done
    python3 -IB "$src/audit.py"
} >actual.txt
cat actual.txt
diff -u "$src/verify.txt" actual.txt
