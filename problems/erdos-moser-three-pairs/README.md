# Three prime pairs in the Erdős–Moser equation

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Necessary conditions on simultaneous prime pairs · Unrefereed preprint · Version 1**  
Published 2026-12-17T19:07:04Z · Original manuscript completed 2026-12-17T19:06:55Z

[Paper (PDF)](erdos-moser-three-pairs.pdf) · [LaTeX](main.tex) · [Python checks](verify.py) · [Output](verify.txt) · [Lean proof](lean/ThreePairs.lean) · [Axioms](lean.txt)

Consider three of the shifts $m-1,(m+1)/2,2m-1,2m+1$. If each has a prime pair $p_i<q_i$ of respective orders $m^{2/7}$ and $m^{3/7}$, then at least one pair satisfies
$$
\gcd(p_i-1,q_i-1)\gg m^{1/1365}.
$$
The general version in Theorem 1 also allows the sizes to vary. Its proof builds three integer vectors and uses their determinants to approximate $(\log 2)^2$ by a rational number of controlled height.

Call a prime missing if it divides $(m^2-1)(4m^2-1)$ but does not divide $k$. When nine primes are missing, the counts are $2,2,2,3$ in some order by earlier work. In each shift take the two largest missing primes $p_i<q_i$ and let $P_0$ be the least of the four $p_i$. Corollary 3 gives a tradeoff valid for every such case. If $P_0\ge m^{2/7-1/40000}$ and $m$ is sufficiently large, at least two shifts satisfy exact relations in a finite table. In each of the two shifts the prime predecessors share a divisor $\gg m^{1/3000}$ with another specified quantity $X_j=\gcd(n_j,k)$, possibly in the same shift.

This leaves the nine-prime case open. It supplies no practical threshold for simultaneous matches. Earlier inputs include [Nine missing primes](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/erdos-moser-nine), [Moree's exposition](https://arxiv.org/abs/1011.2940), [Gallot, Moree and Zudilin](https://arxiv.org/abs/0907.1356), and [Marcovecchio's approximation measures](https://doi.org/10.4064/aa139-2-5). Searches of the web, arXiv and GitHub covered recent Erdős–Moser work, predecessor divisors, determinants and approximation to logarithms. Independent review and priority checks remain open.

Use Python 3.9 or later, Lean 4.33.1 with Mathlib on the search path, and TeX Live with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-three-pairs main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-three-pairs main.tex
~~~

The Python program checks local integer examples, the table, the determinant formula and rational exponent arithmetic. The Lean file proves the pair completion, the common-divisor congruence, the shear and three-minor identities, and the polynomial expansion used to separate equal slopes. It assumes explicit local hypotheses where needed. The analytic estimates, application to solutions and counting arguments are outside this formalization. OpenAI Codex prepared the preprint and checks.

## Formal scope

The completion identity, common-divisor congruence, polynomial identity, invariance under shear and a three-minor identity. The number theoretic estimates are written proofs. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
