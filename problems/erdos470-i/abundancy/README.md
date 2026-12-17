# A one percent bound for the excess of an odd weird number

[Paper](abundancy.pdf) · [LaTeX](main.tex) · [Verification driver](check.py) · [Expected output](check.txt)

**17 December 2026 · Candidate theorem for [Erdős 470(i)](https://www.erdosproblems.com/470).** If an odd weird number exists, the sum of its proper divisors is less than 101% of the number. The exact proposed bound is

$$
2 < \frac{\sigma(n)}n < \frac{369656}{183923} < 2.01 .
$$

This reduces the previous bound of 2.05 in [grp06's argument](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound). For an odd weird number with no weird proper divisor the bound improves to $2+2/401<2.005$. The question of existence is still open. In particular, the bound allows an excess of two.

## How the proof works

At the initial divisors 315 and 1155, pair two primes and make complementary sums on the two copies of the divisor list. The difference between the primes determines how much the interval of attainable sums grows. If no pair fits, spacing forces the reciprocal sum of the remaining primes below what abundance at the target index would require. This argument, combined with the finite tests of grp06, gives an index at most 2.009 on up to 78 distinct primes. A second calculation gives at most 2.001 when all primes are at most 400.

The proof then adapts the unrestricted argument of grp06. A cutoff with small reciprocal tail must exceed 18,400. When at most three prime bases lie above 2,775 in the first range, removing their powers temporarily permits a version of the divisor cube argument with two large primes. The remaining cost in the index is bounded by summing over decreasing cutoffs.

## Reproduction

Use Python 3.11 or newer and an unmodified copy of the external [finite.py](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/finite.py) from the indicated commit. The driver reads this dependency from the path in its first argument. It verifies SHA-256 `6b3407af30791fb706ab4ceada01a649545a8666a2d34e19b7874463829430ff` before import. To reproduce from this directory on a machine with curl and pdfLaTeX, run

~~~sh
work=$(mktemp -d)
curl -fsSL https://raw.githubusercontent.com/grp06/erdos-470/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/finite.py -o "$work/finite.py"
python3 -IB check.py "$work/finite.py" > "$work/actual.txt"
diff -u check.txt "$work/actual.txt"
for pass in 1 2 3
do
    pdflatex -no-shell-escape -halt-on-error -jobname=abundancy -output-directory="$work" main.tex
done
~~~

The driver checks the two divisor lists, the fourteen pairing inequalities, the two short-cutoff tables, the constants and both finite searches. In the count of 27,101 grouped tests, 1,600 are the extra paired cases. During the second search it extends the prime and cumulative product tables through 25,000 and applies an additional stopping rule in memory. The pinned external file is unchanged.

The proof also uses [finite.md](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/finite.md), [prefix.md](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/prefix.md), [cut.md](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/cut.md) and [transfer.md](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/transfer.md) at that revision. The computation checks finite claims. The written arguments, including the external dependencies, still require independent mathematical review. No formal verification or priority claim is made.
