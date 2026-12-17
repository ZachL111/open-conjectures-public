# Sharp quadratic coefficients for the hypergeometric quantile coupling

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Conditional corollary · Unrefereed preprint · Version 1**  
Published 2026-12-17T11:35:22Z · Original manuscript completed 2026-12-17T10:59:06Z

[Paper (PDF)](hypergeometric-coupling.pdf) · [LaTeX](main.tex) · [Argument and prior work](proof.md) · [Verifier](verify.py) · [Expected output](verify.txt) · [Companion paper](../hypergeometric-intersection/)

## Dependence on the intersection conjecture

This result assumes the strict Gaussian intersection inequality for two-by-two tables. The [companion paper, Theorem 1](../hypergeometric-intersection/hypergeometric-intersection.pdf) proposes a proof of [Harremoës’s Conjecture 3](https://arxiv.org/pdf/1402.0092#page=3). Both papers await independent review.

For a sample of size $n$ from $N$ items with $r$ marked, write $X(y)$ for the quantile of the marked count at standard normal percentile $\Phi(y)$. Use the mean $\mu=nr/N$, variance proxy $\sigma^2=n(N-n)r(N-r)/N^3$ and skewness factor $\kappa=|(N-2n)(N-2r)|/N^2$. Assuming the intersection inequality, the proposed estimates are

$$
\begin{aligned}
|X(y)-\mu|&<1+\sigma|y|+\tfrac16\kappa y^2,\\
|X(y)-\mu-\sigma y|&<1+\tfrac14 y^2.
\end{aligned}
$$

The coefficients $1/6$ and $1/4$ cannot be reduced uniformly over all margins, even allowing any fixed additive constants in place of 1. The first quadratic term vanishes when either margin is balanced.

## What to check

1. **Rounding the inverse.** The signed root of twice the table divergence extends continuously to real counts. Its clipped inverse is within one count of the exact quantile assuming the intersection inequality. Check the endpoints of the support and the convention at a jump.
2. **Curvature and sharpness.** The smooth inverse estimates follow from two bounds on the second derivative of the table divergence. The proof for the smaller direction uses the increasing branch of a quadratic up to $2\sigma$ and monotonicity thereafter. The obstruction to a smaller second coefficient uses only the support.
3. **The endpoint in the literature.** [Castelle and Laurent-Bonvalot, Lemma 2.5](https://www.numdam.org/item/AIHPB_1998__34_4_425_0.pdf#page=7) appears to exclude the coefficient $1/6$ as well as smaller values. [Appendix E](https://www.numdam.org/item/AIHPB_1998__34_4_425_0.pdf#page=55) chooses an intermediate number strictly between the proposed coefficient and $1/6$. That step treats coefficients smaller than $1/6$. The equality case deserves careful review.

## Reproduction

Use Python 3.11 or later with mpmath 1.3.0. Run the following command from this directory.

~~~sh
sh verify.sh
~~~

The program checks both inequalities directly for all **9,785 quantile cells** through $N=20$ without assuming the intersection inequality. On each closed cell it projects $0$ and $\pm 2\sigma$ onto the interval to find the worst case of the first bound and each signed form of the second. The test uses 65 decimal digits of working precision with no certified rounding guarantees. The argument does not depend on the numerical results.

Run the following twice with TeX Live and Latin Modern to rebuild the paper.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=hypergeometric-coupling main.tex
~~~

OpenAI Codex and parallel research agents derived and reviewed the arguments internally. Independent human review, formal verification and confirmation of priority remain outstanding.
