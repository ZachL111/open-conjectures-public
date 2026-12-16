# An exponential bound on the excess of rough weird numbers

[Paper](rough.pdf) · [LaTeX](main.tex) · [Derivation and sources](notes.md) · [Small checks](check.py) · [Output](check.txt)

**15 December 2026 · Candidate partial result for [Erdős 470(i)](https://www.erdosproblems.com/470).** Neither existence nor nonexistence of an odd weird number is established. There is no reliance on the conjectural Part II arguments.

For every fixed $0<\eta<1$ and sufficiently large $P$, a weird number $n$ all of whose prime factors are at least $P$ must satisfy

$$
0 < \frac{\sigma(n)}n-2 < \exp(-(1-\eta)P^2).
$$

More generally let $b$ be the product of the full prime powers of $n$ on primes below $P$. If $\lambda=2b/\sigma(b)\ge1+c/\log P$ for fixed $c>0$, replace $P^2$ by $P^\lambda-P$ in this bound. This covers each fixed deficient $b$ as $P$ grows. The result permits all exponents, gives no numerical threshold on $P$, and still allows very small absolute excesses.

Theorem 3 gives a related statement about every integer in a central interval of sums when the largest prime is bounded. Lemma 4 compares **all** reciprocal tails to a fixed product of consecutive primes. Proposition 10 allows removal of primes without appreciably changing the abundancy index.

## Reproduction

With Python 3.9 or later, run the following in this directory.

~~~sh
python3 -IB check.py > actual.txt
diff -u check.txt actual.txt
pdflatex -no-shell-escape -halt-on-error -jobname=rough main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=rough main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=rough main.tex
~~~

The code tests small finite models of the comparison, prefix counting, repeated prime removal, real cutoffs and interval lifting. The mathematical proof is independent of the tests. The PDF uses Latin Modern and standard AMS packages. No external peer review or complete machine verification is claimed.
