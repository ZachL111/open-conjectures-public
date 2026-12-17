# Almost all values of a ternary quadratic form over primes

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Almost-all representations and a proposed proof of the large-prime-factor conjecture of Fouvry and Shparlinski · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:47:59Z · Original manuscript completed 2026-12-17T17:46:33Z

[Paper (PDF)](ternary-prime-values.pdf) · [Source](main.tex) · [Algebra in Lean](lean/Ternary.lean) · [Lean transcript](lean.txt) · [Python checks](verify.py) · [Python transcript](verify.txt)

[Fouvry and Shparlinski, *Acta Arithmetica* 150 (2011)](https://www.impan.pl/shop/publication/transaction/download/product/82801) pose two questions about $F(p,q,r)=pq+pr+qr$. The preprint proposes the following results.

1. **Largest prime factor.** For primes chosen independently in $(X,2X]$, the fraction with $P^+(F)\le X^\theta$ tends to $\rho(2/\theta)$ for every fixed $\theta>0$, with $\rho$ the Dickman function. In particular for $1<\theta<2$ the fraction with $P^+(F)>X^\theta$ tends to $\log(2/\theta)$. This gives the full threshold $\vartheta_0=2$ conjectured on page 292 immediately after Corollary 1.6. The statement asks for every exponent strictly below two.
2. **Representations.** Among integers $N\le Y$ satisfying $N\equiv3\pmod4$ and $N\equiv0,2\pmod3$, all but $o(Y)$ are represented by three distinct primes, each between $\sqrt N/3$ and $\sqrt N$. The conjecture in their introduction asks for every sufficiently large admissible integer. That stronger assertion remains open here.

## Proof outline

The argument adapts the change of variables in the companion [Prime triples and the arithmetic derivative](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/prime-triples/), which handles prime outputs. The necessary estimates are proved again here for nonnegative weights. Prime outputs have zero density among integers, so the representation result alone would give no assertion about them.

- The symmetry of the form permits three successive replacements of prime weights by positive weights sieved only at primes below a fixed power of $\log X$. The error is small on average over the output. In each replacement a divisor of the sum of the other two variables transforms a coincidence of outputs into a linear equation.
- A different change of variables diagonalizes the quadratic form. Truncating inclusion-exclusion gives sums that separate into three quadratic sums with linear twists. A mean square argument then approximates representation counts by an integral density times a periodic function. Complete quadratic sums control the large denominators even after the truncation.
- Local positivity gives representations for almost all admissible integers. Testing against exclusion of large prime factors gives the Dickman law because the periodic factor has mean one on multiples of each product of large primes.

## Related work and checks

Fouvry and Shparlinski prove an almost-prime result in Corollary 1.3 and the positive-proportion assertion below an exponent about 1.10028 in Corollary 1.6. [Irving, Theorem 1.2](https://arxiv.org/pdf/1301.6372#page=2) gives a threshold about 1.188, improving Baker's estimate. [Zorin-Kranich, Theorems 5.3–5.4](https://arxiv.org/pdf/1403.4085) gives the two classical analytic inputs used here. Searches of the web, arXiv titles and full text, GitHub code and commits for the paper title, polynomial, prime triples, largest prime factors and the named authors located no matching proof. Related GitHub material includes [a restricted Goldbach study](https://github.com/DongYaoZe/goldbach-conjecture-research/blob/33a6e117e445b2d3b8d2045f6c7fdf5398953bd1/outputs/G908/TRACE.md). Coverage is incomplete and no priority claim is made.

With Python 3.10 or later, Lean 4.33.1 with matching Mathlib available, and pdfLaTeX, run in this directory.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=ternary-prime-values main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=ternary-prime-values main.tex
~~~

Lean checks the algebraic transformations, the kernel identity in an arbitrary commutative ring, and the congruence for odd inputs. Python checks finite lattice conditions, translation kernels, local density and lifting examples, and exact inclusion-exclusion with a finite periodic weight. The limiting arguments remain unformalized. OpenAI Codex developed this preprint and its checks.

## Formal scope

Lean checks the two polynomial transformations, inverse map identities, translations and modular identities. No analytic or density assertion is formalized. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
