# Many exponents with no small prime dividing their successor in an odd perfect number

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Asymptotic necessary condition for odd perfect numbers · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:29:56Z · Original manuscript completed 2026-12-17T17:08:03Z

[Paper (PDF)](odd-perfect-exponents.pdf) · [LaTeX](main.tex) · [Small exact checks](verify.py) · [Transcript](verify.txt)

Let $P$ be the least prime factor of an odd perfect number $N$. Let $E_L$ consist of all distinct nonspecial primes $p\mid N$ such that every prime dividing $v_p(N)+1$ exceeds $L$. The proposed lower bound is

$$|E_L|\ge \frac{P^2}{\log P}\exp(-CL),\qquad 3\le L\le c\log P,$$

for absolute positive constants $C,c$ and sufficiently large $P$.

At $L=3$ this gives a lower bound of at least a constant times $P^2/\log P$ for the number of distinct prime factors occurring to even exponents above two. For any fixed $0<\varepsilon<1$, at least $P^{2-\varepsilon}$ primes have exponents whose successor avoids all prime factors up to $c_\varepsilon\log P$. The argument gives no explicit threshold and does not replace the [finite bounds](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/odd-perfect-groups/) at small least primes. The existence question remains open.

## Proof and audit points

1. Each small prime $j\mid v_p(N)+1$ supplies forbidden residue classes for $p$ modulo certain primes outside the support of $N$. We apply the large sieve in the progression $1\bmod m$ as well as over all integers.
2. The Bombieri–Vinogradov theorem limits the total cost of discarding initial intervals of primes in individual progressions. Only the sum of these costs is needed, so there is no uniform zero hypothesis.
3. If there are at most $P^2$ unrestricted exceptions, their reciprocal mass in each progression is bounded using all primes between $P$ and $P^3$, plus a small tail. Applying the sieve up to the first time a progression exceeds its allowance gives a contradiction. This step permits the sieve to run up to arbitrary heights.
4. The contribution from exponents in the prescribed classes is therefore small. The remaining primes must supply most of the reciprocal mass for perfection, yielding the count by Mertens’ estimate.

## Checks

Run from this directory with Python 3.9 or later and TeX Live with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=odd-perfect-exponents main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=odd-perfect-exponents main.tex
~~~

Python checks the finite-field roots, elementary cyclotomic divisibility and random-product identity for representative moduli and cutoffs. The proof uses no numerical certificate. The analytic estimates remain outside any formalization.

## Prior work

- [Fletcher, Nielsen and Ochem](https://mathdept.byu.edu/~pace/OPNSieves_web.pdf) and [Yamada](https://math.colgate.edu/~integers/u91/u91.pdf) develop sieves for restricted families of exponents and bounds allowing fixed numbers of exceptions.
- [Hexagon 2612.00265v2](https://hexagonmath.org/2612.00265v2), especially Sections 3–4, is the closest work found. We use its idea of measuring lost residue classes separately in each progression, and its argument up to the first crossing of a reciprocal-mass threshold. Its family theorem assumes every nonspecial exponent is in the allowed classes and reports an explicit polynomial bound using a recent result on Dirichlet zeros. Here the number of exceptions can grow with $P$ and the distribution estimate is classical.
- [Kumchev's lecture notes](https://tigerweb.towson.edu/akumchev/distributionofprimesnotes.pdf), Theorem 3, state the maximal prime-counting form of Bombieri–Vinogradov used here. [Nazarov's indexed abstract](https://aixiv.online/abs/2612.05849) reports finite lower bounds for high even exponents in several cases.

Searches of the web and arXiv included odd perfect numbers, least prime, high even exponents, restricted exponent families, sieve estimates and prime multiplicities. Direct GitHub code and commit queries used “odd perfect” with “Bombieri” and “exponents”, and with “high even”. I found no matching quantitative result with a growing number of exceptions. Independent expert review and confirmation of priority are outstanding. OpenAI Codex developed this preprint and the tests.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
