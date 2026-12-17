# Prime pairs and the excess of an odd weird number

[Preprint](packing.pdf) · [LaTeX source](main.tex) · [Verification program](check.py) · [Transcript](check.txt) · [Lean formalization](lean/)

**17 December 2026 · Proposed upper bound for [Erdős 470(i)](https://www.erdosproblems.com/470).** For every odd weird number, the proper divisors have sum less than 100.4% of the number. With $\sigma(n)$ the sum of all positive divisors, the exact bound is

$$
2 < \frac{\sigma(n)}{n} < \frac{10017500}{4998799} < 2.004.
$$

This improves the [earlier one percent bound](../abundancy/). There are no restrictions on the size, number of prime factors or exponents. The result leaves open whether any odd weird numbers exist.

## Argument and scope

The proof uses two disjoint copies of a divisor list scaled by primes $x$ and $y$. One choice of complementary sums extends an interval by exploiting a small difference $|y-x|$. A second exploits $|y-2x|$. Packing both the primes and their doubles into an interval gives a stronger test for finding a suitable pair. Other steps bound short sums of reciprocal divisors by allocating a fixed budget to smaller primes first, and control the number of small primes removed during descent.

The Lean development checks the complementary pair construction and interval extension for disjoint scaled copies and general multiplier $k$. The existence of the required prime pairs, finite searches, auxiliary estimates, and final unrestricted theorem are outside this formalization.

## Reproduction

Run from this directory with Python 3.11 or newer and curl. The command obtains an external dependency from the pinned GitHub revision of [grp06's work](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound). The driver requires the exact SHA-256 digest `6b3407af30791fb706ab4ceada01a649545a8666a2d34e19b7874463829430ff` before importing the program.

~~~sh
set -eu
work=$(mktemp -d)
curl -fsSL https://raw.githubusercontent.com/grp06/erdos-470/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/finite.py -o "$work/finite.py"
python3 -IB check.py "$work/finite.py" > "$work/actual.txt"
diff -u check.txt "$work/actual.txt"
~~~

The verifier checks all six starting products and 57,860 short-divisor patterns. It repeats the 293,670-node calculation for primes through 400, extends the prime tables in memory, and runs the 1,113,600-node calculation for at most 78 distinct primes. Of the 43,242 grouped tests in the transcript, 3,406 use the additional prime-pair rule. All numeric comparisons are exact or rounded upward by integer arithmetic for upper estimates.

The proof also depends on [finite.md](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/finite.md), [prefix.md](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/prefix.md), [cut.md](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/cut.md) and [transfer.md](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/transfer.md) at that revision. Rebuild the paper with two passes of `pdflatex -no-shell-escape -jobname=packing main.tex` or with Tectonic.

This AI-assisted manuscript is an unrefereed preprint. The written arguments and external dependencies require independent mathematical review. Priority is uncertain.
