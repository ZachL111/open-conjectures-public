# Excess at a deficient divisor

[Paper](columns.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Output](check.txt)

**15 December 2026 · Candidate theorem for [Erdős 470(i)](https://www.erdosproblems.com/470).** Suppose $m$ is odd with $\sigma(m)=2m-2d$, $4000\le d\le m/50$, and every integer from $3$ to $m-2d-3$ is a sum of distinct proper divisors of $m$. Suppose all prime factors of $t$ are at least $m-2d-4$. If $mt$ is weird then

$$
0 < \frac{\sigma(mt)}{mt}-2 < m^{3000-d}.
$$

This applies at the first failed cutoff in the families in the [companion paper](../structure/), whenever the half-deficiency there is at least 4000. There is no upper bound on primes or exponents in this statement. If the primes of $t$ are bounded by $m^{d-2800}$, the second theorem gives a full interval of divisor sums for every nondeficient $mt$. The leading exponent for that interval is best possible. The argument leaves small absolute excesses open, including 2. It has not received external review or formal verification.

## Checks

Run the following in this directory with Python 3.9 or later and pdfLaTeX.

~~~sh
python3 -IB check.py > actual.txt
diff -u check.txt actual.txt
for pass in 1 2 3
do
    pdflatex -no-shell-escape -halt-on-error -jobname=columns main.tex
done
~~~

The proof uses no exhaustive computer search. The checks test constants, reciprocal comparisons with repeated formal products, recovery of the auxiliary digits by prime residues, and the first sixteen primes in the example for the interval endpoint.

## Derivation and provenance on 15 December 2026

The [rough-number theorem](../rough/) controls an initial factor $m$ when $2m/\sigma(m)$ exceeds one by at least a fixed multiple of $1/\log P$. The [common-divisor argument](../structure/gcd/) counts the remaining primes at a failure of [Yu’s cutoff](https://doi.org/10.5281/zenodo.24701743). I wanted a bound on the excess in terms of the actual deficiency, even when that common divisor is small and the deficiency grows slowly.

The [grp06 interval argument](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound) and [its columns](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/signed/low.md) suggested using all small proper divisors in each column. A first attempt used a Cartesian product of one prime from each of several groups, as in our rough-number paper. A pointwise bound on the remaining part of the Fourier integral still cost a factor depending on the size of the initial divisor. I added a disjoint set of products omitting one prime at a time. By the Chinese remainder theorem each omission detects just one digit. A triangular distribution on the digits then gives the exact integral in equation (5). It cancels the dependence on the initial divisor in that estimate.

For the other half of the argument, the comparison product can consist of formal entries coprime to 210. Multiplicities are counted on the formal side. The prime products on the other side are still distinct. Passing from individual divisors to columns reduces the needed reciprocal tail by a factor proportional to the initial divisor. Removing a bounded number of formal entries pays for every discarded sparse band.

The endpoint example uses [Nagura’s theorem](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_article/-char/en) for an iteration starting at 315, then the prime number theorem. These examples show a limit of full interval arguments. They do not construct odd weird numbers.

I revisited [the problem index](https://aixiv.online/problems/erdos-470), [ProofAtlas](https://www.proofatlas.ai/collaboration/odd-weird-numbers/), the literature on Erdős 825 and the two cited GitHub arguments. Searches for excess bounds at a deficient divisor, near-perfect numbers, prime-power cutoffs and the Fourier construction found no version of this bound. Priority remains uncertain. The next step is to reduce the constant 3000 or replace the wide interval by a direct test for the excess at its lower end.
