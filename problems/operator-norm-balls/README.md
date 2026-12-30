# Turán equality for operator norm balls

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](operator-norm-balls.pdf) · [LaTeX](main.tex) · [Theorems](Statement.md) · [Checks](verify.py) · [Transcript](check.txt)

## Results

The sharp Turán constant for twice the operator norm unit ball equals the volume of the unit ball in every rank for complex rectangular matrices, complex Hermitian matrices, real skew-symmetric matrices and quaternionic skew-Hermitian matrices. For example, in the real coordinates of complex $2\times 2$ matrices the constant is $\pi^4/12$. These results also include two sums of Euclidean norms.

The proof establishes a sharp point-evaluation inequality for nonnegative functions bandlimited to a cube, with a squared Vandermonde times a product of powers as weight. A one-variable inequality makes integration minus a positive multiple of evaluation at zero a positive functional. Applying this difference simultaneously in every coordinate leaves only terms with zero or one evaluation. Two evaluations would give equal coordinates and the Vandermonde vanishes there. The remaining terms yield a recursion with a shifted power weight. Two Gram determinants identify the product of constants with the matrix-ball volume bound.

## Context

[Kolountzakis and Révész](https://arxiv.org/abs/math/0204086) give classical equality cases. [Okechukwu, Section 10](https://hexagonmath.org/2612.05361v1) asks which bodies give equality after the universal volume conjecture failed. For both matrix dimensions at least two, complex rectangular operator norm balls are outside the families of ellipsoids, translational tiles and nontrivial linear products. The paper treats specific families of equality bodies. The classification for all symmetric convex bodies remains unresolved.

## Reproduction

Run `sh verify.sh` with Python 3.9 or newer. Only the standard library is used. The script checks 540 coefficients of the Laplace identity, 432 determinant ratios including fractional powers, 105 rectangular volumes and 1,875 real tangent determinants using rational arithmetic. The finite examples are supplementary. The proof is analytic.

Compile `main.tex` with pdfLaTeX three times, or run `tectonic main.tex` to build `main.pdf`. The supplied copy is named `operator-norm-balls.pdf`.

OpenAI Codex generated the mathematical construction and proofs, tested the identities, screened the literature and assisted with manuscript preparation. Independent review of the proofs and priority remains outstanding.
