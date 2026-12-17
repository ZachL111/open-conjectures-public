# Descent for primitive weird numbers of large excess

[Preprint](descent.pdf) · [LaTeX](main.tex) · [Reproduce the checks](verify.sh) · [Transcript](check.txt)

An abundant integer is weird when no subset of its distinct proper divisors sums to the integer. It is primitive weird if all its proper divisors are deficient. Write $E=\sigma(n)-2n$, $h=\log(2n/E)$, and $Z(n)=\sqrt{\log n\log\log n}$.

## What the descent gives

For each fixed $C$, a sufficiently large primitive weird $n$ with $h\le C Z(n)$ has a deficient divisor $u$ to which the [three-prime theorem](../ternary/) applies. This gives a new primitive weird integer of the same parity whose logarithm is comparable to $h$. The construction preserves the exact exponents at any prescribed finite set of primes, once $n$ is large enough.

The descent has a restriction. The resulting smaller integer can have a much smaller relative excess, so the hypothesis for another step can fail.

## Equivalent existence questions

The following statements are equivalent, also with any fixed finite list of prescribed prime exponents. Setting the exponent at 2 to zero specializes all three to odd numbers.

1. There are arbitrarily large primitive weird integers with $h=O(Z(n))$.
2. For arbitrarily large $X$, the count of primitive weird integers up to $X$ is at least $X\exp(-C Z(X))$ for some fixed $C$.
3. There are arbitrarily large deficient integers $u=vb$, with $b>1$, such that $2u-\sigma(u)=O(v)$ and every prime factor of $b$ is at least $c v\log u/\log\log u$ for some fixed $c>0$.

The third condition forces $v$ to tend to infinity with bounded positive deficiency. The converse construction adjoins a growing number of primes. It uses the estimate for three reciprocal primes to select the final three. No suitable unbounded sequence of odd bases is known here.

## A consequence for small deficiency

Every sufficiently large primitive weird $n$ has $h>\sqrt 2\,Z(n)$. If $h\le2 Z(n)$ then $n$ has a divisor $v$ with $\sigma(v)=2v-1$ and $v\gg\log\log n$. For odd $n$ this divisor is square. Hence $h>2 Z(n)$ for sufficiently large odd squarefree primitive weird numbers.

## Reproduction

Run `sh verify.sh` with Python 3.9 or later. [check.py](check.py) tests the stopping, omission and divisor-ratio arguments. [steps.py](steps.py) tests the witness for a gap in the list of divisors, interval expansion by exchanges, and the arithmetic conditions on added primes. The examples with four or more new primes use formal parameters. The proof is independent of the examples.

This AI-assisted preprint has had internal checks. External peer review and any claim of priority remain outstanding. [Erdős 470(i)](https://www.erdosproblems.com/470) remains open.
