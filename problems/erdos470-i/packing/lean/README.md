# Intervals from two complementary rows

This project accompanies [the preprint](../packing.pdf) and uses the definitions in [Intervals.lean](../../largest/lean/Intervals.lean). Keep both projects in their repository locations. Use Lean 4.33.1 with the pinned Mathlib revision, then run `lake exe cache get` and `lake env sh verify.sh` here.

In [Pairing.lean](Pairing.lean), `DivisorIntervals.paired` proves the following interval extension. Suppose an initial set of weights realizes an interval of width W. Take two other disjoint rows consisting of another set T scaled respectively by x and y. Select any list of z with both z and kz attainable in T. Suppose the list spans r and has gaps bounded by g. If d = |y − kx| is positive and dg ≤ W+1, the three sets together realize an interval of width W + dr.

The theorem covers k = 1, k = 2 and both signs. Disjointness, coefficient coverage and the width test are explicit hypotheses. The program prints the axiom report. The selection of prime pairs, finite computations, other interval estimates and unrestricted numerical bound are outside the formalization.
