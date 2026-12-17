# The gcd conjecture of Guo, Jouhet and Zeng for alternating sums of binomial powers

[Paper (PDF)](gjz-gcd-equalities.pdf) · [LaTeX](main.tex) · [Lean disproof](lean/README.md) · [Exact checks](verify.py) · [Transcript](expected.log) · [Second program](second.py) · [Audit](audit.md)

**One of three equalities disproved, one settled, one proved at all primes below 200.** The second equality fails at $n=74$, which is checked in Lean. The third holds; it also follows from a theorem of Cao and Pan (2010). The first is proved at 3, at every prime $p\equiv2\pmod3$ and at every prime below 200.

## Question

V. J. W. Guo, F. Jouhet and J. Zeng, [Factors of alternating sums of products of binomial and q-binomial coefficients](https://arxiv.org/abs/math/0511635), Acta Arith. 127 (2007), 17 to 31. With

$$S_s(n)=\sum_{k=-n}^{n}(-1)^k\binom{2n}{n+k}^{s},$$

[Conjecture 5.4, p. 13](https://arxiv.org/pdf/math/0511635#page=13) states that for every positive integer $n$

$$\gcd_{r\ge1}S_{3r}(n)=\binom{2n}{n}3^{\alpha(n)},\qquad \gcd_{r\ge1}S_{3r+1}(n)=\binom{2n}{n}7^{\beta(n)}13^{\gamma(n)},\qquad \gcd_{r\ge1}S_{3r+2}(n)=\binom{2n}{n}.$$

The statistics are defined on [p. 12](https://arxiv.org/pdf/math/0511635#page=12) from the digits of $n$ written most significant first. $\alpha(n)$ counts the disconnected 2s in base 3. $\beta(n)$ counts the 1s in base 7 that are not immediately followed by 4, 5 or 6. $\gamma(n)$ counts the 1s in base 13 immediately followed by one of 7 to 12, or by a run of 6s and then one of 7 to 12.

## Answer

Write $H_s(n)=S_s(n)/\binom{2n}{n}$, an integer.

**The second equality is false.** At $n=74=[134]_7=[5\,9]_{13}$ one has $\beta(74)=1$ and $\gamma(74)=0$, so the prediction requires $7\binom{148}{74}\mid S_4(74)$. But

$$S_4(74)\equiv5\binom{148}{74}\pmod{7\binom{148}{74}},$$

that is, $H_4(74)\equiv5\pmod7$. The exact 111-digit value of $H_4(74)$ is printed in the paper. Below 400 the failures are exactly $n=74,75,76$.

**No formula supported on 7 and 13 can work.** For every $n\equiv n_0\pmod{73^7}$ with

$$n_0=164157502843=[1,6,13,40,20,35,48]_{73},$$

the prime 73 divides $H_{3r+1}(n)$ for every $r\ge1$. This $n_0$ is the smallest positive integer with this property.

**Corrected divisibility.** Let $\beta^*(n)$ count the base 7 digits 1 that receive no carry when $n$ is doubled. Then $\beta^*\le\beta$, and $\gamma$ already counts the base 13 digits 1 that receive a carry. For every $n$ and $r\ge1$,

$$\binom{2n}{n}7^{\beta^*(n)}13^{\gamma(n)}\ \Big|\ S_{3r+1}(n).$$

Moreover 7 divides the normalized gcd if and only if $\beta^*(n)\ge1$, and 13 divides it if and only if $\gamma(n)\ge1$. The two statistics differ when a 1 is followed by 3s and then 4, 5 or 6, as in $74=[134]_7$. Apart from 7, 13 and 73, no prime below 200 and no prime $p\equiv2\pmod3$ ever divides the normalized gcd.

**The corrected divisor is not the gcd either.** For every $d\ge1$ there are infinitely many $n$ for which $7^{\beta^*(n)+d}$ divides the normalized gcd, and infinitely many for which $13^{\gamma(n)+d}$ does. For every $n<400$ the normalized gcd is exactly $7^{\beta^*(n)}13^{\gamma(n)}$.

**The third equality holds**, for every step size: $\gcd_{r\ge1}S_{hr+2}(n)=\binom{2n}{n}$ for all $h\ge1$. For $h=3$ this follows in a few lines from [Cao and Pan, Theorem 1.1](https://arxiv.org/abs/0903.3767), as the paper explains.

**The first equality holds at 3 and at all primes below 200.** The exact power of 3 in the normalized gcd is $3^{\alpha(n)}$, attained at $s=6$, and no prime $p\equiv2\pmod 3$ or $p<200$ other than 3 divides it. Whether some prime $p\equiv1\pmod3$ above 200 can divide it is open.

## How the proofs work

A formula of Guo, Jouhet and Zeng (their Theorem 1.2 at $q=1$, for $s\ge3$) writes $H_s(n)$ as a sum over decreasing chains $n=z_0\ge z_1\ge\dots\ge z_{s-2}\ge0$ with weights $\binom{z_{i-1}}{z_i}\binom{2n}{n-z_i}$. Lucas's theorem then factors $H_s(n)$ modulo any prime $p$ into one local factor per base $p$ digit of $n$. The local factor depends only on the digit and on the carry it receives when $n$ is doubled, and it is a small binomial sum. Its residue is periodic in $s$ with period dividing $p(p-1)$. This gives the refutation, the third equality and every statement modulo a single prime, each with a short finite certificate. For example, the 73 certificate is 26 binomial sums with rows of length at most 97.

Higher powers of 7, 13 and 3 need more. The chain sum is written in terms of $p$-adic unit parts of factorials. The unit part of $A!$ at each digit is expanded into increments that link consecutive digits and cost one factor of $p$ per link. Grouping by unlinked boundaries decomposes the sum into blocks of consecutive digits, and a block of length $\ell$ carries $p^{\ell-1}$. At 7, runs of consecutive distinguished digits need one more factor, which comes from a cancellation in the top digit. The excess over the corrected divisor comes from joining short words of digits, one of which gains a factor for each class of exponents.

## What is checked by machine

- [lean/](lean/README.md): Lean 4.33.1 with Mathlib checks `GJZ.second_equality_false`, the negation of the second equality stated faithfully over all $n\ge1$ and $r\ge1$. The digit statistics are defined from `Nat.digits`. Axioms: `propext`, `Classical.choice`, `Quot.sound`. The other results are not formalized.
- [verify.py](verify.py) performs every finite computation the proofs use, with exact integers and the standard library: the $n=74$ data, the $s=10$ tables at 7 and 13, the 73 certificate and the minimality search, the ternary block weights, and the exponent table for the primes below 200. It also runs sanity checks for small $n$ that no proof uses. Its output is [expected.log](expected.log).
- [second.py](second.py) is a separately written program sharing no code with the first. It uses Pascal rows, regular expressions for the digit statistics, chain matrices over $\mathbb F_p$ for the local factors, the multinomial form of the chain sum, and a search over all admissible carry paths for the 73 witnesses. It recovers the minimum and the count of 3648 seven-digit witnesses. Its independent gcd check for $1\le n<400$ uses $R=6$ in the first progression and $R=5$ in the second, extended to $R=7$ at $74,75,76$. Its output is [second.log](second.log).

## Reproduction

Run in this directory with Python 3.9 or later. Each program finishes in under half a minute.

~~~sh
./verify.sh
~~~

This runs `python3 -I verify.py` and `python3 -I second.py` and compares their outputs with `expected.log` and `second.log`. For the Lean check see [lean/README.md](lean/README.md).

Build the paper with

~~~sh
tectonic -X compile main.tex
~~~
