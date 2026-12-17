# Prime triples and the arithmetic derivative

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed proof of Ufnarovski and Åhlander’s Conjectures 11 and 9 · Unrefereed preprint · Version 2**  
Published 2026-12-17T17:41:42Z · Original manuscript completed 2026-12-17T17:39:47Z

Revised 2026-12-17T17:49:25Z · Uses the journal numbering of Fouvry and Shparlinski’s almost-prime result.

[Paper (PDF)](prime-triples.pdf) · [Source](main.tex) · [Algebra in Lean](lean/PrimeTriples.lean) · [Lean transcript](lean.txt) · [Python checks](verify.py) · [Python transcript](verify.txt)

[Ufnarovski and Åhlander, pp. 9–10](https://cs.uwaterloo.ca/journals/JIS/VOL6/Ufnarovski/ufnarovski.pdf) ask whether infinitely many prime triples have prime $pq+pr+qr$ (Conjecture 11) and whether infinitely many positive integers have second arithmetic derivative one (Conjecture 9). As they observe, the former implies the latter by the product rule applied to $pqr$.

The proposed number of **ordered** prime triples in $(X,2X]^3$ with prime output is asymptotic to

$$
\prod_{\ell>2\ \mathrm{prime}}\left(1+\frac{1}{(\ell-1)^3}\right)
\frac{X^3}{(\log X)^4}.
$$

Theorem 1 gives a mean absolute error estimate for the count of the two primes $r$ and $(p+q)r+pq$, averaged over the first two primes. The last section treats both signs of $t^2\pm(p\pm1)r$ for almost all pairs of primes $p,t$ in specified intervals. Neither the twin-prime conjecture nor binary Goldbach follows.

## How the proof works

1. For most pairs, choose a divisor $a$ of $p+q$ between two large fixed powers of $\log X$. Write $M=(p+q)/a$, $p=iM+u$, $q=jM-u$. The output becomes $Mn-u^2$ with $n=ar+(j-i)u+ijM$.
2. Group representations by $(M,u,n)$. For different slopes $j-i$, a coincidence gives a linear equation in $r,r',u$. This allows a Fourier approximation to the prime weight of $r$ with arbitrary weights in $p,q$. For equal slopes a gcd estimate and fourth moments give the saving.
3. The approximation is a finite sum of Ramanujan sums. Evaluate the output prime by a mean square estimate for primes in arithmetic progressions. Unit square roots modulo $p+q$ control repeated residue classes.
4. An upper-bound sieve handles the exceptional pairs. The divisor window expands only after taking the limit in $X$.

## Related work

- [Fouvry and Shparlinski, Corollary 1.3](https://www.impan.pl/shop/publication/transaction/download/product/82801) studied exactly this ternary form in the same box. They obtained many outputs with at most two prime factors. The question in their introduction about representing every sufficiently large admissible integer goes beyond this paper.
- [Green and Sawhney](https://arxiv.org/abs/2410.04189) and [Achenjang and Woo](https://arxiv.org/abs/2611.16062) study positive definite binary norms with additional prime conditions. The ternary form here has only one positive eigenvalue. A direct restriction to a plane cannot produce a positive definite binary quadratic part.
- [Zorin-Kranich, Theorems 5.3 and 5.4](https://arxiv.org/pdf/1403.4085) gives the classical prime exponential sum and Siegel–Walfisz inputs together. The mean square and sieve estimates used here are derived in the paper.
- [A189759](https://oeis.org/A189759) lists input products and [A087054](https://oeis.org/A087054) lists prime outputs. Searches across web, arXiv and GitHub code and commits covered the arithmetic derivative, both conjecture numbers, the two OEIS entries, the polynomial and Fouvry–Shparlinski. The relevant GitHub matches included [sequence data](https://github.com/africamonkey/OEIS-Spider/blob/7cbc069b47ea504c99a845a429ac9b1bdab96139/prepare/data/data/A189759.txt). No matching proof was located. Coverage is incomplete and priority is unassessed.

## Verification

With Python 3.10 or later, Lean 4.33.1 with matching Mathlib available, and pdfLaTeX, run in this directory.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=prime-triples main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=prime-triples main.tex
~~~

Lean checks the change of variables, collision equation, gcd residue constraint, output congruence, local polynomial identity and implication from unbounded prime triples to unbounded solutions of the derivative equation given the defining derivative rules. Python checks finite examples of the second moment with signed weights, root bounds, Euler factors and Ramanujan sums. Neither verifies the limiting argument. The paper and checks were developed by OpenAI Codex. External review is outstanding.

## Formal scope

Lean checks the change of variables, collision and residue identities, a local identity and the implication from unbounded triples to the derivative statement. The analytic existence proof remains on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
