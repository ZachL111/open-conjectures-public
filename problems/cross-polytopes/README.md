# Turán equality for the cross-polytopes in dimensions three and four

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](cross-polytopes.pdf) · [LaTeX](main.tex) · [Statement](Statement.md) · [Checks](Checks.md) · [Transcript](check.txt)

## Result

Let $O_d=\{x\in\mathbb R^d:\sum_j|x_j|\le1\}$. Among all continuous positive definite functions supported in $O_d$ with $f(0)=1$, the maximum of $\int f$ is **$1/6$ in dimension three and $1/24$ in dimension four**.

The proof constructs positive quadrature formulas on the frequency side. In dimension three a parity weight eliminates triples whose absolute indices all agree. A contour shift, summed over the remaining parameter with alternating signs, then replaces the repeated pairs. Formula (6) gives the sharp inequality. In dimension four the two diagonals removed in the replacement of a repeated pair meet at the origin. Their intersection leaves a negative term in (14). A quadrature on the square, given by (10) and (11), absorbs exactly the necessary contribution.

Both bodies have simplex facets and cannot tile by translations. Corollary 7 gives further non-tiling polytopes satisfying the volume identity in every dimension at least three by taking products. The individual cross-polytopes for $d\ge5$ and the classification of all equality bodies remain outside the scope of the argument.

## Previous work

[Kolountzakis and Révész](https://arxiv.org/abs/math/0204086) give classical equality cases. [Okechukwu, Section 10, Question 1](https://hexagonmath.org/2612.05361v1) asks for further examples. [Wang, page 3](https://doi.org/10.5281/zenodo.25515619) explicitly leaves open the cross-polytope in dimensions at least three. Triangular two-faces place these bodies outside [Wang’s zonotope theorem](https://doi.org/10.5281/zenodo.25515928). [Eriksson](https://doi.org/10.5281/zenodo.25605894) reports upper bounds of $0.168026$ and $0.045004$ respectively in the unit-ball normalization. The manuscript addresses the continuous Euclidean problem.

## Verification

Run `sh verify.sh` with Python 3.9 or later. The command needs only the standard library and compares all outputs with the saved transcript. [check.py](check.py) and [four.py](four.py) check exact orbit counts and floating-point samples at two cutoffs. [enclosures.py](enclosures.py) uses integer interval arithmetic for 3,135 root brackets and includes omitted terms in the error bounds for a test of each of (3) and (6). The [error estimates](Checks.md) use the node bounds proved in the manuscript.

Compile `main.tex` with pdfLaTeX three times, or run `tectonic main.tex` to build `main.pdf`. The supplied copy is named `cross-polytopes.pdf`.

OpenAI Codex generated the quadrature constructions and proofs, tested the identities, screened the literature and assisted with manuscript preparation. Both proofs are analytic. Independent review of the proofs and priority remains outstanding.
