# A common divisor of divisor sums and a uniqueness theorem

[Preprint](shared.pdf) · [LaTeX source](main.tex) · [Finite checks](check.py) · [Transcript](check.txt) · [Lean proofs](lean/)

**17 December 2026 · Proposed structural results for [Erdős 470(i)](https://www.erdosproblems.com/470).** Call a number $B$-rough if all its prime factors are at least $B$. Write $E(n)=\sigma(n)-2n$ and $Y=B^2$. All bounds here apply as $B$ tends to infinity.

## Shared factors

Take any fixed number of $B$-rough weird integers $n_i$ with $\log(n_i/E(n_i))\le KY$ for fixed $K$. Their divisor sums share an odd factor $D$ with $\log D\gg Y$ and with every prime factor below $B$. This factor is coprime to every $n_i$ and every $E(n_i)$. If their excesses agree, all the integers lie in one residue class modulo $D$.

For the special case $K=2$, the sum of $1/(p-1)$ over primes $p<B$ dividing the excess and congruent to one modulo three is less than three. Proposition 4 gives the stronger simultaneous valuation statement.

## Uniqueness for small signed errors

Let $\alpha$ be the infimum, over fixed $0<u<v$, of the lower limiting proportion of primes $q$ in $(ux,vx]$ with a prime factor of $q+1$ exceeding $\sqrt{x}$. Put $A=2^\alpha$. The [shifted-prime paper](../shift/) gives $\alpha\ge0.5606$.

There is an absolute $C>2A/\sqrt3$ such that all $B$-rough integers $w$ satisfying

$$
Y/2\le\log w\le CY,\qquad 0<|E(w)|\le e^B
$$

have the same ratio $\sigma(w)/w$. In particular at most one $B$-rough composite integer through $e^{CY}$ has nonzero absolute error below $B$, counting both signs together. The threshold improvement comes from prime powers present on just one side of a determinant. Their divisor sums supply an extra common factor even after all the local factors at shared primes are removed.

For some $C>2A/\sqrt3$, a single integer of size at least $\exp((A-o(1))Y)$ divides every $B$-rough weird $n$ with $\log(n/E(n))\le CY$. Corollary 5 also counts the exceptions without that last restriction. No numerical increment beyond $2A/\sqrt3$ or effective starting value of $B$ is asserted. The results allow an isolated solution and leave the existence question open.

## Prescribed prime powers

Theorem 6 applies also when $w$ is deficient, supported below $B$, and possibly varying. Let $\tau=2/I(w)$ and assume $B^\tau/B\to\infty$. For some absolute $\eta_0>0$, at most one $B$-rough composite $h$ with $\log h\le(2/\sqrt3+\eta_0)B^\tau$ satisfies $0<|E(wh)|<B$. For example, $w=315$ has $\sigma(w)=624$ and $\tau=105/104$. This extends the moving-target calculation in [Regnier’s prescribed-part argument](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/tailcover.md).

## Dependencies and verification

The argument builds on Andrew Regnier’s [determinant](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/taildet.md), [common divisor argument](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot/roughdensity.md) and [valuation estimates](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/run228.md). The preprint uses the [prefix and exponent bounds](../pressure/), [mixed-moment estimate](../shift/) and the proof of the [weighted exceptional-set estimate](../cover/). The counting proof also uses [Anavi, Pollack and Pomerance](https://math.dartmouth.edu/~carlp/sigmacongruence.pdf).

The [Lean development](lean/) checks finite determinant and exponent identities. The accompanying Python tests check rational comparisons and finite examples, including 32,640 nonzero determinants. Run from this directory with Python 3.11 or newer.

~~~sh
set -eu
python3 -IB check.py > actual.txt
diff -u check.txt actual.txt
~~~

Build the paper with two passes of `pdflatex -no-shell-escape -jobname=shared main.tex`. This AI-assisted manuscript is unrefereed. The full theorems and external dependencies still require independent mathematical review. No priority claim is made.
