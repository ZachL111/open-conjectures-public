# High even exponents in odd perfect numbers coprime to fifteen

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted necessary conditions · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:08:53Z

[Paper (PDF)](odd-perfect-groups.pdf) · [Source](main.tex) · [Finite sieve](sieve.cpp) · [Independent sieve](crosscheck.cpp) · [Tail calculation](verify.py) · [Finite output](weights.txt) · [Final bounds](verify.txt)

For a hypothetical odd perfect number, count the prime divisors whose exponents are even and at least four. The Euler prime is excluded. The proposed lower bounds depend on the smallest prime divisor.

| Every prime divisor is at least | 7 | 11 | 13 | 17 | 19 | 23 |
|---|---:|---:|---:|---:|---:|---:|
| At least this many high even exponents | 10 | 23 | 31 | 36 | 39 | 41 |

The proof bounds the sum of logarithmic weights needed for perfection. For small primes of exponent two, grouping by the largest prime factor of the divisor sum lets one count all primes in a group at once. For the infinite tail, two values with the same squarefree part must be widely separated. The argument gives no conclusion for numbers divisible by 3 or 5. The existence problem remains open.

## Reproduction

Use a 64-bit C++17 compiler with assertions enabled and Python 3.9 or later. The second finite check uses GNU headers. It sieves the odd integers all at once, finds the roots by modular exponentiation and visits the auxiliary primes in reverse order. Both checks include the same rounding formula. The Python stage reads the finite report, bounds the tail and checks the final inequality. Its input must come from a fresh C++ run to verify the complete result.

~~~sh
g++ -std=c++17 -O3 sieve.cpp -o sieve
./sieve > fresh.txt
diff -u weights.txt fresh.txt
g++ -std=c++17 -O3 crosscheck.cpp -o crosscheck
./crosscheck | diff -u fresh.txt -
python3 -I verify.py fresh.txt | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=odd-perfect-groups main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=odd-perfect-groups main.tex
~~~

The two finite outputs agreed exactly for all 270 displayed groups. The algorithm in the paper uses the first implementation. Its 45 reported groups per threshold include every group needed for the inequalities.

## Prior work and limits

- [Ochem and Zelinsky, arXiv:2607.19746v1](https://arxiv.org/abs/2607.19746) analyze the case of exactly one high even exponent. Their Section 2 uses the constraint on primes dividing the divisor sum of an ordinary square and sums over exponent pairs. The [authors’ updates](https://www.lirmm.fr/~ochem/opn/restrained/) credit solutions of their Question 9. The prime found in an exploratory Pell search here was already listed there.
- [Singh’s public project](https://github.com/savirsingh/restrained-odd-perfect-numbers) reports a formal exclusion of the case of at most one high even exponent. [A separate public project](https://github.com/Rob1Ham/odd_perfect_number/tree/0ec0041d82bcecebca8c856e9bd4f34e8ae20c2c/restrained-opn-breakout) treats the case without 3 and at most one such exponent and gives restrictions with two. Neither proof is used here.
- [Nazarov’s Zenodo preprint](https://doi.org/10.5281/zenodo.25257677), dated 15 December, is the closest result located. The [indexed summary](https://aixiv.online/abs/2612.05849) reports a lower bound of seven when the number is coprime to 15. The full supplement and proofs were not independently checked. The comparison concerns the reported lower bound alone.
- [A recent preprint on restricted exponent families](https://hexagonmath.org/2612.00265v2) uses sieve estimates to bound the least prime when every nonspecial exponent plus one has a prime divisor in a prescribed set. The finite group argument here imposes no such condition.

Searches included 2026 work on odd perfect numbers, high even exponents, fourth powers, coprimality to 15, the least prime, smooth cyclotomic values and Pell equations. GitHub code searches also used combinations of these terms with Ochem, Zelinsky, Nazarov and restrained odd perfect numbers. I found no matching table. Recent or unindexed work could overlap. Independent expert review and a full priority check remain outstanding.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
