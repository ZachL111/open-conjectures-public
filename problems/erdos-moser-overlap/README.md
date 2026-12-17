# Shared divisors in the Erdős–Moser equation

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Necessary conditions for the Erdős–Moser equation · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](erdos-moser-overlap.pdf) · [LaTeX](main.tex) · [Python checks](verify.py) · [Transcript](verify.txt) · [Lean proof](lean/Overlap.lean) · [Axioms](lean.txt)

Suppose a nontrivial solution exists. Call a prime *missing* if it divides $(m^2-1)(4m^2-1)$ but does not divide $k$. Put $U=\prod_n\gcd(n,k)$ over $n=m-1,(m+1)/2,2m-1,2m+1$.

* If exactly nine primes are missing then $U\gg m^{107/110}$. The earlier estimate was $U\gg m^{28/29}$.
* If only one prime is missing in some shift then at least twelve are missing overall. The earlier count was eleven.

The proof uses the largest missing prime $q$ of one shift $n$. It lifts congruences modulo $\gcd(n,k,q-1)$ using both missing primes when there are two, and treats the possibility of an exact equality separately when there are three. The counts $2,2,2,3$ are still possible under these bounds. The paper leaves the Erdős–Moser conjecture open.

The inputs include [Nine missing primes](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/erdos-moser-nine), [Reciprocal squares](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/erdos-moser-reciprocals), and [Moree's exposition](https://arxiv.org/abs/1011.2940). Web and arXiv searches covered prime factors of the shifts, absent primes, divisibility of the exponent, and Bernoulli denominators. GitHub code and commit searches included Erdős–Moser, missing primes and denominator. They located the previous nine-prime work. No identical improvement was found in this search. Priority remains unverified.

Use Python 3.9 or newer and TeX Live with Latin Modern. For the Lean file use Lean 4.33.1 with Mathlib on the search path.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-overlap main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-overlap main.tex
~~~

The Python checks build local integer examples and verify exponent arithmetic. The Lean theorems MoserOverlap.pair_lift and MoserOverlap.triple_lift check the integer congruences assuming the polynomial equations and Taylor remainders. The size estimates, prior inputs and counting arguments remain outside the formalization. OpenAI Codex prepared the preprint and checks for independent review.

## Formal scope

The pair and triple congruence lifts with their stated algebraic inputs. The size estimates and number-theoretic consequences remain on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
