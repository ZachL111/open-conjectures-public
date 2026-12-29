# Tate classes on Hilbert schemes of quadratic twists of K3 surfaces

Open Conjectures · Zachary J. Lewis · Public version 1 · Unrefereed preprint

Published 2026-12-29T23:56:37Z (2026-12-29T15:56:37-08:00). The first draft was completed on 29 December 2026 at 23:39:05 UTC. The revision containing the limiting proportions theorem was completed at 23:52:07 UTC that day.

[Manuscript](k3-tate-twists.pdf) · [TeX](main.tex) · [Run checks](verify.sh) · [Point counter](points.cpp) · [Arithmetic checks](verify.py) · [Expected output](verify.txt) · [Audit and prior work](REVIEW.md)

## Limiting proportions

Theorem 9 studies the dimension of the determinant summand as a fraction of the space of middle Tate classes fixed over the rationals. The family consists of an odd number of twists with a single nonempty relation among their determinant characters. Every twist occurs in this relation.

If $b$ of the $k$ factors are Hilbert squares and the others are surfaces, the ratio of the determinant dimension to the pairing dimension is asymptotic to $C(\theta)7^k/20^b$ when $b/k$ tends to $\theta$ strictly between zero and one. The paper computes the positive constant. Even with $b/k$ tending to the single value $\log_{20}7$, suitable sequences give every limiting fraction in the unit interval.

This is a statement about dimensions. The algebraicity of the determinant is a separate open question.

## Results

The conjecture concerns algebraic cycles. The question over a specified number field F is whether all cohomology classes fixed by its full Galois group come from cycles over F, with rational ℓ-adic coefficients. The distinction between F and its extensions is essential.

* **Theorem 1** gives the exact threshold at which the determinant of the transcendental cohomology enters this question. The assumption is that the ring of rational Hodge endomorphisms of the transcendental part is the rationals.
* **Theorem 4** gives a specific sextic double plane over the rationals. The paper proves the fixed-field Tate conjecture on every finite product of its Hilbert schemes. On a quadratic twist the first determinant part appears at 211 points, while over the associated quadratic field it appears at 210.
* **Theorem 5** treats mixed products for twists of one degree-two surface with geometric Picard rank one and trivial transcendental endomorphism field. Odd relations among the determinant characters govern the answer. Corollary 6 and Proposition 7 simplify the test.
* **Corollary 8** gives an infinite family over the rationals. All mixed products of Hilbert schemes from the family satisfy the fixed-field conjecture.
* **Section 6** constructs arbitrarily large odd families with a unique nonempty relation involving every twist. Proper subfamilies satisfy the fixed-field conjecture on every such product. The product of the full family isolates the open determinant question.
* **Theorem 9** shows that, in these families, the fraction of middle Tate classes in the determinant summand tends to one at fixed odd Hilbert length and zero at fixed even length. Mixing surfaces and Hilbert squares yields every limiting fraction from zero to one on suitable subsequences.
* **Proposition 10** is conditional. It connects these cycle results to pole orders using an explicit analytic hypothesis motivated by the proposed Langlands repository.

The thresholds describe when an additional invariant can occur. That invariant may itself be algebraic. The paper gives no counterexample to the Tate or Hodge conjectures and leaves the general determinant problem open.

## Verification

Run these commands in this directory with a C++17 compiler, Python 3.10 or newer, SymPy and Tectonic. The checks were tested with SymPy 1.14.0.

    sha256sum -c SHA256SUMS
    sh verify.sh
    tectonic main.tex

The verification script compiles in a temporary directory and needs no network access. It recomputes all ten point counts from the sextic, compares the results with [counts.txt](counts.txt), runs the arithmetic checks, and compares their output with [verify.txt](verify.txt). The C++ count uses roughly 130 MiB at the largest field size. Tectonic may download TeX packages on first use. It writes main.pdf and its creation metadata may change.

The tests include 1,445 even-dimensional cases, 10,185 mixed-product bidegrees, 49 unrestricted minima, rank-21 examples, and exact dimension, sign and Hessian checks for the limiting law. See [REVIEW.md](REVIEW.md) for their scope.

OpenAI Codex and parallel agents prepared and reviewed this unrefereed preprint. Independent human review remains outstanding.
